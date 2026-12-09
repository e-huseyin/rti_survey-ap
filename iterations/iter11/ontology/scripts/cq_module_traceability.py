#!/usr/bin/env python3
"""Compute, for each v1.4 competency question (CQ-A1..CQ-G4), which of the 7
modules/*.ttl files carry a SUBSTANTIVE declaration (i.e. more than a bare
rendering stub — see modules/README.md's "Duplication map") of at least one
term the query references.

This replaces the abandoned 1:1 "CQ group letter == module" mapping from the
pre-v2 module split: the v2 recluster groups modules by domain-expert
intuition rather than by CQ group, so a single CQ can now legitimately touch
several modules, and a single module can serve several CQ groups.

A term counts as "substantive" in a module if that module's own axioms say
more about it than {rdf:type, rdfs:label} (i.e. it's not just a lightweight
foreign-class stub kept there for Graffoo rendering — see the
"LIGHTWEIGHT STUBS" / "EXTERNAL VOCABULARY STUBS" sections in each module).

Usage:
    python cq_module_traceability.py            # print the Markdown table
    python cq_module_traceability.py --check    # exit 1 if any CQ matches 0 modules
"""
import pathlib
import re
import sys

import rdflib
from rdflib import OWL, RDF, RDFS

HERE = pathlib.Path(__file__).parent.parent
MODULES_DIR = HERE / "modules"
CQ_DIR = HERE.parent.parent / "iter4" / "cq"

MODULE_FILES = [
    "00-core.ttl",
    "01-survey.ttl",
    "02-agent-role.ttl",
    "03-equipment-and-raw-capture.ttl",
    "04-observation-and-photo-documentation.ttl",
    "05-digitization-process.ttl",
    "06-dcat-publication.ttl",
]

DECLARABLE_TYPES = [OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty]

# CQ-id -> .rq file, in the order they appear in competency-questions-v1.4.md.
# cq1.rq-cq10.rq are the older, pre-v1.4 generic CQ set (superseded, per that
# file's own header note) and are deliberately excluded here.
CQ_FILES = {
    "CQ-A1": "cq11.rq", "CQ-A2": "cq12.rq",
    "CQ-B1": "cq13.rq", "CQ-B2": "cq14.rq",
    "CQ-C1": "cq15.rq", "CQ-C2": "cq16.rq",
    "CQ-D1": "cq17.rq", "CQ-D2": "cq18.rq",
    "CQ-E1": "cq19.rq", "CQ-E2": "cq20.rq",
    "CQ-F1": "cq21.rq", "CQ-F2": "cq22.rq", "CQ-F3": "cq23.rq",
    "CQ-F4": "cq24.rq", "CQ-F5": "cq25.rq",
    "CQ-G1": "cq26.rq", "CQ-G2": "cq27.rq", "CQ-G3": "cq28.rq", "CQ-G4": "cq29.rq",
}

QNAME_RE = re.compile(r"\b([A-Za-z][\w-]*):([A-Za-z][\w.-]*)\b")
PREFIX_RE = re.compile(r"PREFIX\s+([A-Za-z][\w-]*):\s*<([^>]+)>", re.IGNORECASE)


def module_substantive_terms(path: pathlib.Path) -> set:
    """Terms this module says more about than {rdf:type, rdfs:label}."""
    g = rdflib.Graph()
    g.parse(str(path), format="turtle")
    substantive = set()
    for cls in DECLARABLE_TYPES:
        for subj in g.subjects(RDF.type, cls):
            predicates = set(g.predicates(subj, None)) - {RDF.type, RDFS.label}
            if predicates:
                substantive.add(subj)
    return substantive


def cq_referenced_terms(path: pathlib.Path) -> set:
    text = path.read_text(encoding="utf-8")
    prefixes = dict(PREFIX_RE.findall(text))
    uris = set()
    for prefix, local in QNAME_RE.findall(text):
        ns = prefixes.get(prefix)
        if ns is not None:
            uris.add(rdflib.URIRef(ns + local))
    return uris


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    check_mode = "--check" in sys.argv

    module_terms = {name: module_substantive_terms(MODULES_DIR / name) for name in MODULE_FILES}

    rows = []
    unmatched = []
    for cq_id, fname in CQ_FILES.items():
        path = CQ_DIR / fname
        first_line = path.read_text(encoding="utf-8").splitlines()[0].lstrip("#").strip()
        referenced = cq_referenced_terms(path)
        touched = [name[:-4] for name in MODULE_FILES if referenced & module_terms[name]]
        rows.append((fname, first_line, touched))
        if not touched:
            unmatched.append(fname)

    print("| CQ | Modules exercised |")
    print("|---|---|")
    for fname, first_line, touched in rows:
        mods = ", ".join(f"`{m}`" for m in touched) if touched else "*(none matched)*"
        print(f"| [{first_line}](../../iter4/cq/{fname}) | {mods} |")

    if check_mode:
        if unmatched:
            print(f"\nERROR: {len(unmatched)} CQ(s) matched no module: {unmatched}", file=sys.stderr)
            sys.exit(1)
        print("\nOK: every CQ matches at least one module.", file=sys.stderr)


if __name__ == "__main__":
    main()
