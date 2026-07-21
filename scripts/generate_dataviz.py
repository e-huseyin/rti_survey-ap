#!/usr/bin/env python3
"""Extract iteration metrics from `iterations/iterN/validation/*.md` reports and
render them as a self-contained HTML dashboard.

This builds on `track_iterations.py` (same iteration discovery, same summary-table
parsing) and adds three time-series views the summary table alone can't show:

  - per-SHACL-shape pass/fail/no-data status across iterations (a heatmap)
  - per-competency-question status across iterations (a heatmap)
  - per-class instance counts in the KG across iterations (a heatmap)

Usage:
    python scripts/generate_dataviz.py
    python scripts/generate_dataviz.py --out docs/dataviz/dashboard.html --json docs/dataviz/data.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import track_iterations as ti  # noqa: E402

REPO_ROOT = ti.REPO_ROOT
DEFAULT_OUT_HTML = REPO_ROOT / "docs" / "dataviz" / "dashboard.html"
DEFAULT_OUT_JSON = REPO_ROOT / "docs" / "dataviz" / "data.json"

SECTION_RE = re.compile(r"^## (.+?)[ \t]*\n(.*?)(?=^## |\Z)", re.M | re.S)
STATUS_LINE_RE = re.compile(r"^[-\s]*\*\*Status:\*\*\s*(.+)$", re.M)
SHAPE_FILE_RE = re.compile(r"\*\*Shape file:\*\*.*?\((Manual|Auto-generated)\)")
VIOLATIONS_RE = re.compile(r"(\d+)\s+violations?")
CQ_COUNT_RE = re.compile(r"^(\d+)\s+results?", re.I)
CLASS_ROW_RE = re.compile(r"^\|\s*([\w.:_-]+)\s*\|\s*`([^`]+)`\s*\|\s*([\d,]+)\s*\|\s*$")
RUN_AT_RE = re.compile(r"\*\*(?:Run at|Generated):\*\*\s*([0-9/: ]+)")


def parse_shacl_shapes(md_path: Path | None) -> list[dict]:
    if md_path is None or not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8", errors="replace")
    shapes = []
    for name, body in SECTION_RE.findall(text):
        name = name.strip()
        if name in ("Summary",):
            continue
        kind_m = SHAPE_FILE_RE.search(body)
        kind = kind_m.group(1) if kind_m else None
        status_m = STATUS_LINE_RE.search(body)
        if not status_m:
            continue
        status_text = status_m.group(1).strip()
        if status_text.startswith("✅"):
            status, violations = "pass", 0
        elif status_text.startswith("❌"):
            v_m = VIOLATIONS_RE.search(status_text)
            status, violations = "fail", int(v_m.group(1)) if v_m else None
        else:
            status, violations = "no_data", None
        shapes.append({"name": name, "kind": kind, "status": status, "violations": violations})
    return shapes


def parse_cq_status(md_path: Path | None) -> list[dict]:
    if md_path is None or not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8", errors="replace")
    cqs = []
    for header, body in SECTION_RE.findall(text):
        header = header.strip()
        m = re.match(r"(CQ\d+)\s*—\s*(.+)", header)
        if not m:
            continue
        cq_id, question = m.group(1), m.group(2).strip()
        status_m = STATUS_LINE_RE.search(body)
        if not status_m:
            continue
        status_text = status_m.group(1).strip()
        status_text = re.sub(r"\s*\(run at.*\)\s*$", "", status_text).strip()
        count_m = CQ_COUNT_RE.match(status_text)
        if count_m:
            status, count = "ok", int(count_m.group(1))
        elif status_text.lower().startswith("no results"):
            status, count = "no_results", 0
        elif status_text.lower().startswith("no query"):
            status, count = "no_query", None
        else:
            status, count = "error", None
        cqs.append({"id": cq_id, "question": question, "status": status, "count": count})
    return cqs


def parse_class_usage(md_path: Path | None) -> list[dict]:
    if md_path is None or not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^## Class Usage in KG\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        row_m = CLASS_ROW_RE.match(line.strip())
        if not row_m or row_m.group(1) in ("Term", "---"):
            continue
        term, uri, count = row_m.groups()
        rows.append({"term": term, "uri": uri, "instances": int(count.replace(",", ""))})
    return rows


def parse_run_at(*paths: Path | None) -> str | None:
    for p in paths:
        if p is None or not p.exists():
            continue
        m = RUN_AT_RE.search(p.read_text(encoding="utf-8", errors="replace"))
        if m:
            return m.group(1).strip()
    return None


def build_dataset(verbose: bool = False) -> dict:
    iter_dirs = sorted(
        (p for p in ti.ITERATIONS_DIR.iterdir() if p.is_dir() and ti.ITER_NAME_RE.match(p.name)),
        key=ti.iter_sort_key,
    )

    iterations = []
    shapes_by_iter: dict[str, list[dict]] = {}
    cqs_by_iter: dict[str, list[dict]] = {}
    classes_by_iter: dict[str, list[dict]] = {}

    for d in iter_dirs:
        cq_report = ti.find_report(d, "competency-questions-report")
        shacl_report = ti.find_report(d, "shacl-report")
        onto_report = ti.find_report(d, "ontology-analysis")

        if cq_report is None and shacl_report is None and onto_report is None:
            if verbose:
                print(f"[{d.name}] no validation reports found, skipping", file=sys.stderr)
            continue

        metrics = ti.collect_metrics(d, verbose=verbose)
        metrics["run_at"] = parse_run_at(shacl_report, cq_report, onto_report)
        iterations.append(metrics)

        shapes_by_iter[d.name] = parse_shacl_shapes(shacl_report)
        cqs_by_iter[d.name] = parse_cq_status(cq_report)
        classes_by_iter[d.name] = parse_class_usage(onto_report)

    iter_names = [row["iteration"] for row in iterations]

    def shape_key(s: dict) -> str:
        return f"{s['name']} ({s['kind']})" if s.get("kind") else s["name"]

    shape_keys = []
    seen = set()
    for name in iter_names:
        for s in shapes_by_iter[name]:
            k = shape_key(s)
            if k not in seen:
                seen.add(k)
                shape_keys.append(k)

    shapes_matrix = []
    for k in shape_keys:
        row = {"key": k}
        for name in iter_names:
            match = next((s for s in shapes_by_iter[name] if shape_key(s) == k), None)
            row[name] = match if match else None
        shapes_matrix.append(row)

    cq_keys = []
    cq_labels = {}
    seen = set()
    for name in iter_names:
        for c in cqs_by_iter[name]:
            if c["id"] not in seen:
                seen.add(c["id"])
                cq_keys.append(c["id"])
                cq_labels[c["id"]] = c["question"]
    cq_keys.sort(key=lambda cid: int(cid[2:]))

    cqs_matrix = []
    for k in cq_keys:
        row = {"key": k, "question": cq_labels[k]}
        for name in iter_names:
            match = next((c for c in cqs_by_iter[name] if c["id"] == k), None)
            row[name] = {"status": match["status"], "count": match["count"]} if match else None
        cqs_matrix.append(row)

    # Key classes by URI, not by prefixed term: the same class is reported under
    # different prefix abbreviations in different iterations (e.g. a-dd: vs add:),
    # and the URI is the only stable identifier across the whole run.
    max_by_uri: dict[str, int] = {}
    label_by_uri: dict[str, str] = {}
    for name in iter_names:
        for c in classes_by_iter[name]:
            max_by_uri[c["uri"]] = max(max_by_uri.get(c["uri"], 0), c["instances"])
            label_by_uri[c["uri"]] = c["term"]  # last iteration wins, i.e. most current prefix
    top_uris = sorted(max_by_uri, key=lambda u: -max_by_uri[u])[:20]

    classes_matrix = []
    for uri in top_uris:
        row = {"key": label_by_uri[uri], "uri": uri}
        for name in iter_names:
            match = next((c for c in classes_by_iter[name] if c["uri"] == uri), None)
            row[name] = match["instances"] if match else None
        classes_matrix.append(row)
    classes_matrix.sort(key=lambda r: -max((v for k, v in r.items() if k not in ("key", "uri") and isinstance(v, int)), default=0))

    return {
        "iterations": iterations,
        "shapes": shapes_matrix,
        "cqs": cqs_matrix,
        "classes": classes_matrix,
    }


def render_html(dataset: dict, template_path: Path) -> str:
    template = template_path.read_text(encoding="utf-8")
    payload = json.dumps(dataset, ensure_ascii=False)
    return template.replace("/*__DATA__*/null", payload)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT_HTML, help="Output HTML dashboard path")
    parser.add_argument("--json", type=Path, default=DEFAULT_OUT_JSON, help="Output raw-data JSON path")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    dataset = build_dataset(verbose=args.verbose)

    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(dataset, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {args.json}", file=sys.stderr)

    template_path = Path(__file__).resolve().parent / "dataviz_template.html"
    html = render_html(dataset, template_path)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    print(f"Wrote {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
