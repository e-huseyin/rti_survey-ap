#!/usr/bin/env python3
"""Generate README badges from the latest X-DigCheck reports committed to this repository.

X-DigCheck's portal exports three Markdown reports (the "Export" buttons of the SHACL manager,
the CQs manager and the Ontology manager). By convention they are committed under

    iterations/iterN/validation/shacl_validation_results/shacl-report-YYYY-MM-DD.md
    iterations/iterN/validation/cq_results/competency-questions-report-YYYY-MM-DD.md
    iterations/iterN/validation/ontology_gap_analysis/ontology-analysis-YYYY-MM-DD.md

For each kind, this script picks the newest report across all iterations (highest iteration,
then latest date in the filename, then highest browser "(n)" duplicate suffix), reads its
"Summary" table, and writes:

    badges/shacl.svg            SHACL shapes passing / shapes with data
    badges/cq.svg               competency questions returning results / total
    badges/ontology-used.svg    share of ontology terms actually used in the KG
    badges/undeclared-terms.svg KG classes + properties missing from the ontology

It then rewrites the block between the two README markers

    <!-- xdigcheck-badges:start -->
    <!-- xdigcheck-badges:end -->

(inserting it under the first heading if absent). Each badge links to the report it came from.
A kind with no report gets a grey "no report" badge; a report whose tables cannot be read gets
a grey "unparsed" badge. The badges only restate what the reports say.

Also understood: the standalone analyze_ontology.py report (French labels), the CLI's
`xdigcheck report` (one row per shape with a "Conforms" column), and hand-written tables with
one row per shape / per CQ and a "Status" column.

Usage:
    python scripts/make_badges.py            # (re)generate badges + README block
    python scripts/make_badges.py --check    # exit 1 if they are out of date (for CI)

Standard library only; output is deterministic, so --check is stable.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from html import escape
from pathlib import Path
from urllib.parse import quote

ITER_RE = re.compile(r"^iter(\d+)(?:_(\d+))?$")  # same convention as X-DigCheck's pipeline
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:\s*\((\d+)\))?")
MARK_START = "<!-- xdigcheck-badges:start -->"
MARK_END = "<!-- xdigcheck-badges:end -->"

KIND_DIRS = {
    "shacl": "shacl_validation_results",
    "cq": "cq_results",
    "gap": "ontology_gap_analysis",
}

CANONICAL_PREFIX = {  # the portal's own export filenames, preferred over other files
    "shacl": "shacl-report",
    "cq": "competency-questions-report",
    "gap": "ontology-analysis",
}

# Normalised summary-row label -> metric key. Covers the portal's exports (English) and the
# standalone analyze_ontology.py report (French).
ALIASES = {
    "shacl": {
        "total shapes": "total",
        "passing": "passing",
        "failing": "failing",
        "no data": "no_data",
    },
    "cq": {
        "total cqs": "total",
        "with results": "ok",
        "no results error": "warn",
        "no query": "none",
    },
    "gap": {
        "ontology classes": "onto_classes",
        "ontology properties": "onto_props",
        "unused classes": "unused_classes",
        "unused properties": "unused_props",
        "undeclared kg classes": "extra_classes",
        "undeclared kg properties": "extra_props",
        "ontologie classes definies": "onto_classes",
        "ontologie proprietes definies": "onto_props",
        "classes de l ontologie non utilisees dans le graphe": "unused_classes",
        "proprietes de l ontologie non utilisees dans le graphe": "unused_props",
        "classes du graphe non declarees dans l ontologie": "extra_classes",
        "proprietes du graphe non declarees dans l ontologie": "extra_props",
    },
}

REQUIRED = {
    "shacl": ("passing", "failing"),
    "cq": ("total", "ok"),
    "gap": ("onto_classes", "onto_props", "unused_classes", "unused_props",
            "extra_classes", "extra_props"),
}

GREEN, YELLOW, ORANGE, RED, GREY = "#4c1", "#dfb317", "#fe7d37", "#e05d44", "#9f9f9f"


# ── Report discovery ─────────────────────────────────────────────────────

def iteration_dirs(root: Path) -> list[tuple[tuple[int, int], Path]]:
    base = root / "iterations"
    found = []
    if base.is_dir():
        for d in base.iterdir():
            m = ITER_RE.match(d.name)
            if d.is_dir() and m:
                found.append(((int(m.group(1)), int(m.group(2)) if m.group(2) else -1), d))
    return found


def latest_reports(root: Path, kind: str, iteration: str | None = None) -> list[tuple[Path, str]]:
    """Reports of `kind` from the newest (iteration, date) that has any, best candidate first,
    as (path, iteration name). Several files can share that slot (e.g. a portal export and a
    CLI report from the same day); the portal's own export filename comes first.
    With `iteration`, only that iteration's folder is looked at."""
    candidates = []
    for iter_key, d in iteration_dirs(root):
        if iteration is not None and d.name != iteration:
            continue
        folder = d / "validation" / KIND_DIRS[kind]
        if not folder.is_dir():
            continue
        for f in folder.glob("*.md"):
            if f.name.lower() == "readme.md":
                continue
            m = DATE_RE.search(f.stem)
            date = m.group(1) if m else ""
            dup = int(m.group(2)) if m and m.group(2) else 0
            canonical = f.name.startswith(CANONICAL_PREFIX[kind])
            candidates.append(((iter_key, date, canonical, dup, f.name), f, d.name))
    candidates.sort(key=lambda c: c[0], reverse=True)
    return [(f, name) for key, f, name in candidates if key[:2] == candidates[0][0][:2]]


# ── Report parsing ───────────────────────────────────────────────────────

def norm(label: str) -> str:
    text = unicodedata.normalize("NFKD", label)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text).split())


def read_tables(path: Path) -> list[list[list[str]]]:
    """Every Markdown table of the file, as rows of stripped cells (separator rows dropped)."""
    tables, current = [], []
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        line = line.strip()
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                current.append(cells)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def parse_per_row(tables: list, kind: str) -> dict[str, int] | None:
    """Fallback for reports with one row per shape / per CQ instead of a count table: the
    CLI's `xdigcheck report` (a "Conforms" yes/no column) and hand-written "Status" tables."""
    for table in tables:
        cols = {norm(h): i for i, h in enumerate(table[0])}
        rows = [r for r in table[1:] if len(r) == len(table[0])]
        if kind == "shacl":
            col = cols.get("conforms", cols.get("status"))
            if col is None or not rows:
                continue
            sampled = cols.get("triples sampled")
            m = {"passing": 0, "failing": 0, "no_data": 0}
            for r in rows:
                word = norm(r[col]).split(" ")[0]
                if sampled is not None and r[sampled] == "0":
                    m["no_data"] += 1
                elif r[col].startswith("✅") or word in ("yes", "ok", "pass", "passing", "conforms"):
                    m["passing"] += 1
                elif r[col].startswith("❌") or word in ("no", "fail", "failing", "violate",
                                                          "violates", "violation", "violations"):
                    m["failing"] += 1
                else:
                    m["no_data"] += 1
            return m
        if kind == "cq":
            col = cols.get("status")
            if col is None or "cq" not in cols or not rows:
                continue
            ok = sum(r[col].startswith("✅") or norm(r[col]) in ("ok", "pass") for r in rows)
            return {"total": len(rows), "ok": ok}
    return None


def parse_report(path: Path, kind: str) -> dict[str, int] | None:
    """Metrics from the report's `| label | count |` summary rows (the portal's exports), else
    from a per-row table; None if neither is found."""
    tables = read_tables(path)
    metrics: dict[str, int] = {}
    for table in tables:
        for cells in table:
            if len(cells) < 2:
                continue
            key = ALIASES[kind].get(norm(cells[0]))
            value = re.match(r"\d+", cells[1])
            if key and value and key not in metrics:
                metrics[key] = int(value.group())
    if all(k in metrics for k in REQUIRED[kind]):
        return metrics
    return parse_per_row(tables, kind)


# ── Badge content ────────────────────────────────────────────────────────

def ratio_colour(pct: float, good: float, fair: float, low: str) -> str:
    return GREEN if pct >= good else YELLOW if pct >= fair else low


def build_badges(root: Path) -> list[dict]:
    """One dict per badge: file, label, message, colour, report (Path | None)."""
    badges = []

    def add(file: str, title: str, found, message: str, colour: str) -> None:
        label = f"XDC: {title} · {found[1]}" if found else f"XDC: {title}"
        badges.append({"file": file, "label": label, "message": message, "colour": colour,
                       "report": found[0] if found else None, "title": title,
                       "iteration": found[1] if found else None})

    def state(kind: str):
        candidates = latest_reports(root, kind)
        if not candidates:
            return None, None, "no report"
        for found in candidates:
            metrics = parse_report(found[0], kind)
            if metrics:
                return found, metrics, None
        return candidates[0], None, "unparsed"

    found, m, problem = state("shacl")
    if problem:
        add("shacl.svg", "SHACL", found, problem, GREY)
    else:
        checked = m["passing"] + m["failing"]
        if checked == 0:
            add("shacl.svg", "SHACL", found, "no data", GREY)
        else:
            add("shacl.svg", "SHACL", found, f"{m['passing']}/{checked} passing",
                RED if m["failing"] else GREEN)

    found, m, problem = state("cq")
    if problem:
        add("cq.svg", "CQs", found, problem, GREY)
    elif m["total"] == 0:
        add("cq.svg", "CQs", found, "none defined", GREY)
    else:
        pct = 100 * m["ok"] / m["total"]
        add("cq.svg", "CQs", found, f"{m['ok']}/{m['total']} answered",
            ratio_colour(pct, 100, 50, RED))

    found, m, problem = state("gap")
    if problem:
        add("ontology-used.svg", "ontology used", found, problem, GREY)
        add("undeclared-terms.svg", "undeclared terms", found, problem, GREY)
    else:
        terms = m["onto_classes"] + m["onto_props"]
        if terms == 0:
            add("ontology-used.svg", "ontology used", found, "empty ontology", GREY)
        else:
            pct = 100 * (terms - m["unused_classes"] - m["unused_props"]) / terms
            add("ontology-used.svg", "ontology used", found, f"{round(pct)}%",
                ratio_colour(pct, 75, 40, ORANGE))
        extra = m["extra_classes"] + m["extra_props"]
        add("undeclared-terms.svg", "undeclared terms", found, str(extra),
            RED if extra else GREEN)

    return badges


# ── SVG rendering (flat-square) ──────────────────────────────────────────

def text_width(text: str) -> int:
    """Rough Verdana 11px width; `textLength` in the SVG makes the renderer fit to it."""
    width = 0.0
    for c in text:
        if c in "ijl.,:;|!'· ":
            width += 3.6
        elif c in "ftrI/()-":
            width += 4.6
        elif c in "mwMW%":
            width += 10.2
        elif c.isupper():
            width += 7.8
        elif c.isdigit():
            width += 7.0
        else:
            width += 6.6
    return round(width)


def render_svg(label: str, message: str, colour: str) -> str:
    lt, mt = text_width(label), text_width(message)
    lw, mw = lt + 12, mt + 12
    title = escape(f"{label}: {message}")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{lw + mw}" height="20" role="img" '
        f'aria-label="{title}">\n'
        f"  <title>{title}</title>\n"
        f'  <g shape-rendering="crispEdges">\n'
        f'    <rect width="{lw}" height="20" fill="#555"/>\n'
        f'    <rect x="{lw}" width="{mw}" height="20" fill="{colour}"/>\n'
        f"  </g>\n"
        f'  <g fill="#fff" text-anchor="middle" font-size="11" '
        f'font-family="Verdana,Geneva,DejaVu Sans,sans-serif">\n'
        f'    <text x="{lw / 2:g}" y="14" textLength="{lt}">{escape(label)}</text>\n'
        f'    <text x="{lw + mw / 2:g}" y="14" textLength="{mt}">{escape(message)}</text>\n'
        f"  </g>\n"
        f"</svg>\n"
    )


# ── README block ─────────────────────────────────────────────────────────

def rel_url(path: Path, start: Path) -> str:
    rel = os.path.relpath(path.resolve(), start.resolve())
    return quote(Path(rel).as_posix(), safe="/")


def readme_block(badges: list[dict], out_dir: Path, readme_dir: Path) -> str:
    lines = [MARK_START]
    for b in badges:
        alt = f"{b['label']}: {b['message']}"
        img = f"![{alt}]({rel_url(out_dir / b['file'], readme_dir)})"
        lines.append(f"[{img}]({rel_url(b['report'], readme_dir)})" if b["report"] else img)
    lines.append(MARK_END)
    return "\n".join(lines)


def update_readme(text: str, block: str) -> str:
    eol = "\r\n" if "\r\n" in text else "\n"
    block = block.replace("\n", eol)
    if MARK_START in text and MARK_END in text:
        head, rest = text.split(MARK_START, 1)
        tail = rest.split(MARK_END, 1)[1]
        return head + block + tail
    lines = text.split(eol)
    at = next((i + 1 for i, line in enumerate(lines) if line.startswith("# ")), 0)
    lines[at:at] = ["", *block.split(eol)]
    return eol.join(lines)


# ── Main ─────────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    default_root = Path(__file__).resolve().parent.parent
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--root", type=Path, default=default_root,
                   help="repository root holding iterations/ (default: this script's repo)")
    p.add_argument("--out", type=Path, help="badge output folder (default: <root>/badges)")
    p.add_argument("--readme", type=Path, help="README to update (default: <root>/README.md)")
    p.add_argument("--no-readme", action="store_true", help="only write the SVG files")
    p.add_argument("--check", action="store_true",
                   help="write nothing; exit 1 if badges or README block are out of date")
    args = p.parse_args(argv)

    root = args.root.resolve()
    out_dir = (args.out or root / "badges").resolve()
    readme = (args.readme or root / "README.md").resolve()

    badges = build_badges(root)
    wanted: dict[Path, str] = {out_dir / b["file"]: render_svg(b["label"], b["message"], b["colour"])
                               for b in badges}
    if not args.no_readme:
        if not readme.is_file():
            print(f"error: no README at {readme} (use --no-readme)", file=sys.stderr)
            return 2
        with readme.open(encoding="utf-8", newline="") as fh:
            current = fh.read()
        wanted[readme] = update_readme(current, readme_block(badges, out_dir, readme.parent))

    for b in badges:
        source = b["report"].relative_to(root).as_posix() if b["report"] else "-"
        print(f"  {b['label'].replace(' · ', ' @ '):<34} {b['message']:<16} {source}")

    stale = []
    for path, content in wanted.items():
        on_disk = None
        if path.is_file():
            with path.open(encoding="utf-8", newline="") as fh:
                on_disk = fh.read()
        if path.suffix == ".svg" and on_disk is not None:
            on_disk = on_disk.replace("\r\n", "\n")
        if on_disk != content:
            stale.append(path)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("w", encoding="utf-8", newline="") as fh:
                    fh.write(content)

    if args.check:
        for path in stale:
            print(f"out of date: {path}", file=sys.stderr)
        if stale:
            print("run `python scripts/make_badges.py` and commit the result", file=sys.stderr)
            return 1
        print("badges are up to date")
        return 0
    print(f"{len(stale)} file(s) updated" if stale else "nothing to update")
    return 0


if __name__ == "__main__":
    sys.exit(main())
