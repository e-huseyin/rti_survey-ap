#!/usr/bin/env python3
"""Track ontology/KG/CQ/SHACL metrics across the `iterations/iterN` snapshots.

Reads each iterations/iterN* directory and reports, per iteration:
  - triples in the knowledge graph and in the ontology (parsed directly with rdflib)
  - number of competency questions and how many currently return results
  - number of SHACL shapes and how many currently pass
  - ontology/KG class & property counts and TBox/ABox drift (from the
    X-DigCheck ontology-analysis report, when present)

It does not re-run any SPARQL/SHACL validation itself -- the CQ and shape
pass/fail counts are read from the `validation/*-report-*.md` files that
X-DigCheck already produces for each iteration. Triple counts are computed
fresh by parsing the RDF files, since the reports don't record those.

Usage:
    python scripts/track_iterations.py                  # print a table
    python scripts/track_iterations.py --csv out.csv     # also write CSV
    python scripts/track_iterations.py --verbose          # show which files were picked
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

import rdflib

REPO_ROOT = Path(__file__).resolve().parent.parent
ITERATIONS_DIR = REPO_ROOT / "iterations"

ITER_NAME_RE = re.compile(r"^iter(\d+)(?:_(\d+))?$")


def iter_sort_key(path: Path):
    m = ITER_NAME_RE.match(path.name)
    if not m:
        return (10_000, 0, path.name)
    major = int(m.group(1))
    minor = int(m.group(2)) if m.group(2) else -1
    return (major, minor, "")


def find_kg_file(iter_dir: Path) -> Path | None:
    # rdf_data/ is the current (post-template-retrofit) location; the flat
    # top-level glob is kept as a fallback for any iteration not yet migrated.
    candidates = sorted((iter_dir / "rdf_data").glob("rupe-magna-knowledge-graph*.ttl"))
    candidates += sorted(iter_dir.glob("rupe-magna-knowledge-graph*.ttl"))
    if not candidates:
        return None
    non_annotated = [p for p in candidates if "annotated" not in p.name]
    return non_annotated[0] if non_annotated else candidates[0]


def find_ontology_file(iter_dir: Path) -> Path | None:
    # Later iterations (iter5+) split the ontology into modules under
    # ontology/ and build a merged "-global.ttl"; that's the canonical
    # full ontology (the "-modular.ttl" file, now under ontology/modules/,
    # is just an owl:imports shell).
    global_candidates = sorted((iter_dir / "ontology").glob("*-global.ttl"))
    if global_candidates:
        return global_candidates[0]

    # Post-retrofit: earlier iterations keep their one canonical ontology
    # file directly under ontology/ (not loose at the iteration root).
    onto_dir_candidates = [
        p
        for p in list((iter_dir / "ontology").glob("*.ttl")) + list((iter_dir / "ontology").glob("*.owl"))
        if "-modular" not in p.name
    ]
    if onto_dir_candidates:
        return sorted(onto_dir_candidates)[0]

    # Fallback for any iteration not yet migrated to the ontology/ folder.
    top_level = [
        p
        for p in list(iter_dir.glob("rupemagna-rti*.ttl")) + list(iter_dir.glob("rupemagna-rti*.owl"))
        if "-modular" not in p.name
    ]
    if top_level:
        return sorted(top_level)[0]

    onto_glob = sorted(iter_dir.glob("*ontology*.owl"))
    if onto_glob:
        return onto_glob[0]

    return None


def find_report(iter_dir: Path, stem: str) -> Path | None:
    # Reports now live under typed subfolders (validation/ontology_gap_analysis/,
    # validation/cq_results/, validation/shacl_validation_results/) rather than
    # flat in validation/ -- rglob covers both the new and the old layout.
    candidates = sorted((iter_dir / "validation").rglob(f"{stem}*.md"))
    return candidates[0] if candidates else None


def count_triples(path: Path | None) -> int | str | None:
    if path is None:
        return None
    g = rdflib.Graph()
    try:
        g.parse(str(path), format=rdflib.util.guess_format(str(path)) or "turtle")
    except Exception as exc:  # noqa: BLE001 - surfaced to the report, not raised
        return f"ERROR: {exc.__class__.__name__}"
    return len(g)


_LEADING_SYMBOLS_RE = re.compile(r"^[^\w(]*")
_LEADING_INT_RE = re.compile(r"-?\d+")


def parse_summary_table(md_path: Path | None) -> dict[str, str]:
    """Parse the '| label | Count |' summary table at the top of a report."""
    if md_path is None or not md_path.exists():
        return {}
    result: dict[str, str] = {}
    for line in md_path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line.startswith("|") or not line.endswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 2:
            continue
        key, val = cells
        if not key or set(key) <= {"-"} or not val or set(val) <= {"-"}:
            continue
        key = _LEADING_SYMBOLS_RE.sub("", key).strip()
        if key in ("", "Count"):
            continue
        result[key] = val
    return result


def as_int(val: str | None) -> int | None:
    if val is None:
        return None
    m = _LEADING_INT_RE.search(val)
    return int(m.group()) if m else None


def count_cq_files(iter_dir: Path) -> int:
    cq_dir = iter_dir / "cq"
    if not cq_dir.exists():
        return 0
    return len([p for p in cq_dir.glob("*.rq")])


def collect_metrics(iter_dir: Path, verbose: bool = False) -> dict:
    name = iter_dir.name
    kg_file = find_kg_file(iter_dir)
    onto_file = find_ontology_file(iter_dir)
    cq_report = find_report(iter_dir, "competency-questions-report")
    shacl_report = find_report(iter_dir, "shacl-report")
    onto_report = find_report(iter_dir, "ontology-analysis")

    if verbose:
        print(
            f"[{name}] kg={kg_file.name if kg_file else '-'} "
            f"onto={onto_file.name if onto_file else '-'} "
            f"cq_report={cq_report.name if cq_report else '-'} "
            f"shacl_report={shacl_report.name if shacl_report else '-'} "
            f"onto_report={onto_report.name if onto_report else '-'}",
            file=sys.stderr,
        )

    cq_summary = parse_summary_table(cq_report)
    shacl_summary = parse_summary_table(shacl_report)
    onto_summary = parse_summary_table(onto_report)

    total_cq = as_int(cq_summary.get("Total CQs")) or count_cq_files(iter_dir)
    valid_cq = as_int(cq_summary.get("With results"))

    total_shapes = as_int(shacl_summary.get("Total shapes"))
    passing_shapes = as_int(shacl_summary.get("Passing"))
    no_data_shapes = as_int(shacl_summary.get("No data"))

    row = {
        "iteration": name,
        "kg_triples": count_triples(kg_file),
        "onto_triples": count_triples(onto_file),
        "nb_cq": total_cq,
        "nb_valid_cq": valid_cq,
        "cq_pass_rate_pct": round(100 * valid_cq / total_cq, 1) if total_cq and valid_cq is not None else None,
        "nb_shapes": total_shapes,
        "nb_validated_shapes": passing_shapes,
        "shape_pass_rate_pct": round(100 * passing_shapes / total_shapes, 1)
        if total_shapes and passing_shapes is not None
        else None,
        "nb_shapes_no_data": no_data_shapes,
        "onto_classes": as_int(onto_summary.get("Ontology classes")),
        "onto_properties": as_int(onto_summary.get("Ontology properties")),
        "kg_classes": as_int(onto_summary.get("KG classes")),
        "kg_properties": as_int(onto_summary.get("KG properties")),
        "unused_classes_pct": _extract_pct(onto_summary.get("Unused classes")),
        "unused_properties_pct": _extract_pct(onto_summary.get("Unused properties")),
        "undeclared_kg_classes": as_int(onto_summary.get("Undeclared KG classes")),
        "undeclared_kg_properties": as_int(onto_summary.get("Undeclared KG properties")),
    }
    return row


_PCT_RE = re.compile(r"\((\d+)%\)")


def _extract_pct(val: str | None) -> int | None:
    if val is None:
        return None
    m = _PCT_RE.search(val)
    return int(m.group(1)) if m else None


COLUMNS = [
    ("iteration", "Iter"),
    ("kg_triples", "KG triples"),
    ("onto_triples", "Onto triples"),
    ("nb_cq", "NB CQ"),
    ("nb_valid_cq", "NB valid CQ"),
    ("cq_pass_rate_pct", "CQ pass %"),
    ("nb_shapes", "NB Shapes"),
    ("nb_validated_shapes", "NB validated shapes"),
    ("shape_pass_rate_pct", "Shape pass %"),
    ("nb_shapes_no_data", "Shapes no-data"),
    ("onto_classes", "Onto classes"),
    ("onto_properties", "Onto props"),
    ("kg_classes", "KG classes"),
    ("kg_properties", "KG props"),
    ("unused_classes_pct", "Unused classes %"),
    ("unused_properties_pct", "Unused props %"),
    ("undeclared_kg_classes", "Undeclared KG classes"),
    ("undeclared_kg_properties", "Undeclared KG props"),
]


def print_table(rows: list[dict]) -> None:
    headers = [h for _, h in COLUMNS]
    keys = [k for k, _ in COLUMNS]
    str_rows = [[("" if r.get(k) is None else str(r.get(k))) for k in keys] for r in rows]
    widths = [max(len(h), *(len(r[i]) for r in str_rows)) if str_rows else len(h) for i, h in enumerate(headers)]

    def fmt_row(cells):
        return " | ".join(c.ljust(w) for c, w in zip(cells, widths))

    print(fmt_row(headers))
    print("-+-".join("-" * w for w in widths))
    for r in str_rows:
        print(fmt_row(r))


def write_csv(rows: list[dict], path: Path) -> None:
    keys = [k for k, _ in COLUMNS]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=None, help="Write the metrics table to this CSV file too")
    parser.add_argument("--verbose", action="store_true", help="Print which source file was picked per iteration")
    args = parser.parse_args()

    iter_dirs = sorted(
        (p for p in ITERATIONS_DIR.iterdir() if p.is_dir() and ITER_NAME_RE.match(p.name)),
        key=iter_sort_key,
    )
    if not iter_dirs:
        print(f"No iteration directories found under {ITERATIONS_DIR}", file=sys.stderr)
        sys.exit(1)

    rows = [collect_metrics(d, verbose=args.verbose) for d in iter_dirs]
    print_table(rows)

    if args.csv:
        write_csv(rows, args.csv)
        print(f"\nWrote {args.csv}", file=sys.stderr)


if __name__ == "__main__":
    main()
