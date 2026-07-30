#!/usr/bin/env python3
"""Generate a WIDOCO/WebVOWL-style documentation site for the latest ontology
iteration under `iterations/iterN/ontology/`.

The ontology is split into 7 modules (`ontology/modules/NN-*.ttl`) plus a merged
`*-global.ttl` (built by `build_global.py`); this script produces one WebVOWL
view per module + one for the global merge, and a single WIDOCO-style landing
page (`docs/ontology/index.html`) with a module switcher, following the same
"generate once, commit the static output" pattern as `generate_dataviz.py`.

The WebVOWL viewer itself (vendored from https://github.com/aschimmenti/opino,
MIT-licensed WebVOWL 1.1.7) is static JS/CSS with no server dependency, as long
as each view loads its own bundled `data/ontology.json` on default startup —
see `scripts/owl_to_webvowl.py`'s module docstring for why runtime hash-based
ontology loading (`#url=...`) does NOT work on static hosting and was avoided.

Usage:
    python scripts/generate_ontology_docs.py
    python scripts/generate_ontology_docs.py --iter-dir iterations/iter10
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import sys
from pathlib import Path

import rdflib
from rdflib import OWL, RDF, RDFS
from rdflib.namespace import DCTERMS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lode_crossref  # noqa: E402
import owl_to_webvowl as o2v  # noqa: E402
import track_iterations as ti  # noqa: E402

REPO_ROOT = ti.REPO_ROOT
SCRIPTS_DIR = Path(__file__).resolve().parent
VENDOR_WEBVOWL = SCRIPTS_DIR / "vendor" / "webvowl"
DOCS_ONTOLOGY_DIR = REPO_ROOT / "docs" / "ontology"
TEMPLATE_PATH = SCRIPTS_DIR / "ontology_docs_template.html"

MODULE_FILE_RE = re.compile(r"^\d+-(.+)\.ttl$")

PRIMARY_NAMESPACE_PREFIXES = {"rpm-rti", "rpm-mod"}


def latest_iter_dir() -> Path:
    iter_dirs = sorted(
        (p for p in ti.ITERATIONS_DIR.iterdir() if p.is_dir() and ti.ITER_NAME_RE.match(p.name)),
        key=ti.iter_sort_key,
    )
    if not iter_dirs:
        print(f"No iteration directories found under {ti.ITERATIONS_DIR}", file=sys.stderr)
        sys.exit(1)
    return iter_dirs[-1]


def find_module_files(iter_dir: Path) -> list[Path]:
    modules_dir = iter_dir / "ontology" / "modules"
    if not modules_dir.is_dir():
        return []
    return sorted(p for p in modules_dir.glob("*.ttl"))


def module_slug(path: Path) -> str:
    m = MODULE_FILE_RE.match(path.name)
    return m.group(1) if m else path.stem


def primary_namespaces(graph: rdflib.Graph) -> set[str]:
    namespaces = set()
    for prefix, ns in graph.namespaces():
        if prefix in PRIMARY_NAMESPACE_PREFIXES:
            namespaces.add(str(ns))
    return namespaces


def ontology_metadata_subject(graph: rdflib.Graph):
    subjects = list(graph.subjects(RDF.type, OWL.Ontology))
    if not subjects:
        return None
    module_scoped = [s for s in subjects if "/modules/" in str(s)]
    return module_scoped[0] if module_scoped else subjects[0]


def extract_header_meta(graph: rdflib.Graph) -> dict:
    subject = ontology_metadata_subject(graph)
    if subject is None:
        return {"title": "", "description": "", "iri": "", "version": "", "authors": [], "other": {}}

    def first(predicate):
        for value in graph.objects(subject, predicate):
            return str(value)
        return None

    creators = [str(c) for c in graph.objects(subject, DCTERMS.creator)]
    return {
        "title": first(RDFS.label) or first(DCTERMS.title) or o2v.local_name(str(subject)),
        "description": first(DCTERMS.description) or "",
        "iri": str(subject),
        "version": first(OWL.versionInfo) or "",
        "authors": creators,
        "license": first(DCTERMS.license),
        "created": first(DCTERMS.created),
        "modified": first(DCTERMS.modified),
        "other": {},
    }


def vendor_webvowl_assets() -> None:
    assets_dir = DOCS_ONTOLOGY_DIR / "webvowl-assets"
    if assets_dir.exists():
        shutil.rmtree(assets_dir)
    assets_dir.mkdir(parents=True)
    shutil.copytree(VENDOR_WEBVOWL / "css", assets_dir / "css")
    shutil.copytree(VENDOR_WEBVOWL / "js", assets_dir / "js")
    shutil.copy2(VENDOR_WEBVOWL / "favicon.ico", assets_dir / "favicon.ico")
    shutil.copy2(VENDOR_WEBVOWL / "license.txt", assets_dir / "license.txt")


def write_view(slug: str, title: str, webvowl_json: dict) -> None:
    view_dir = DOCS_ONTOLOGY_DIR / "views" / slug
    data_dir = view_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "ontology.json").write_text(
        json.dumps(webvowl_json, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    shell = (VENDOR_WEBVOWL / "index.html").read_text(encoding="utf-8")
    shell = shell.replace('href="css/', 'href="../../webvowl-assets/css/')
    shell = shell.replace('src="js/', 'src="../../webvowl-assets/js/')
    shell = shell.replace('href="favicon.ico"', 'href="../../webvowl-assets/favicon.ico"')
    shell = shell.replace('href="license.txt"', 'href="../../webvowl-assets/license.txt"')
    shell = shell.replace("<title>WebVOWL</title>", f"<title>{title} — WebVOWL</title>")
    (view_dir / "index.html").write_text(shell, encoding="utf-8")


def count_kinds(webvowl_json: dict) -> tuple[int, int, int]:
    n_classes = sum(1 for c in webvowl_json["class"] if c["type"] == "owl:Class")
    n_object = sum(1 for p in webvowl_json["property"] if p["type"] == "owl:objectProperty")
    n_datatype = sum(1 for p in webvowl_json["property"] if p["type"] == "owl:datatypeProperty")
    return n_classes, n_object, n_datatype


def build(iter_dir: Path) -> None:
    ontology_dir = iter_dir / "ontology"
    global_candidates = sorted(ontology_dir.glob("*-global.ttl"))
    if not global_candidates:
        print(f"No *-global.ttl found under {ontology_dir}", file=sys.stderr)
        sys.exit(1)
    global_file = global_candidates[0]
    module_files = find_module_files(iter_dir)

    if DOCS_ONTOLOGY_DIR.exists():
        shutil.rmtree(DOCS_ONTOLOGY_DIR / "views", ignore_errors=True)
    vendor_webvowl_assets()

    sources = [("global", "Global (merged)", global_file)] + [
        (module_slug(p), module_slug(p).replace("-", " ").title(), p) for p in module_files
    ]

    views = []
    ontology_meta = None
    for slug, label, path in sources:
        graph = rdflib.Graph()
        graph.parse(path, format="turtle")
        meta = extract_header_meta(graph)
        if slug == "global":
            ontology_meta = meta
        namespaces = primary_namespaces(graph)
        webvowl_json = o2v.graph_to_webvowl(graph, namespaces, meta)
        write_view(slug, meta["title"] or label, webvowl_json)
        n_classes, n_object, n_datatype = count_kinds(webvowl_json)

        lode = lode_crossref.render_view(graph, namespaces, slug)

        views.append({
            "slug": slug,
            "label": f"{label} — {path.name}",
            "title": meta["title"],
            "description": meta["description"],
            "version": meta["version"],
            "classes": n_classes,
            "object_properties": n_object,
            "datatype_properties": n_datatype,
            "overview_html": lode["overview_html"],
            "crossref_html": lode["crossref_html"],
            "lode_counts": lode["counts"],
        })
        print(f"  {slug:40s} {n_classes:4d} classes  {n_object:3d} obj-props  {n_datatype:3d} data-props")

    payload = {
        "iteration": iter_dir.name,
        "source_path": str(global_file.relative_to(REPO_ROOT)),
        "generated_at": datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "default_view": "global",
        "ontology": ontology_meta,
        "views": views,
    }

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</script", "<\\/script")
    html = template.replace("/*__DATA__*/null", payload_json)
    (DOCS_ONTOLOGY_DIR / "index.html").write_text(html, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--iter-dir", type=Path, default=None,
        help="Iteration directory to build from (default: latest iterN under iterations/)",
    )
    args = parser.parse_args()

    iter_dir = args.iter_dir.resolve() if args.iter_dir else latest_iter_dir()
    print(f"Building ontology docs from {iter_dir.relative_to(REPO_ROOT)}")
    build(iter_dir)
    print(f"Wrote {DOCS_ONTOLOGY_DIR.relative_to(REPO_ROOT)}/index.html")


if __name__ == "__main__":
    main()
