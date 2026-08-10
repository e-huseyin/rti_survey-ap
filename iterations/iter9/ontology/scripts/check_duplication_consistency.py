#!/usr/bin/env python3
"""Verify that sibling-to-sibling duplicated terms are byte-for-byte identical
across every module that declares them.

Per project decision (see modules/README.md), any class/property genuinely
shared by 2+ of the 6 domain modules (survey, agent-role,
materials-raw-collection, observation-results-measures, process, publication)
is declared IN FULL in every module it touches, rather than imported from one
owner — those modules deliberately don't import each other (the pipeline
isn't layerable one-directionally). core.ttl is excluded here: as of
catalog-v001.xml, core.ttl content is resolved via owl:imports instead of
duplicated, so it's a different problem with a different fix (see
build_global.py's docstring).

This script doesn't rely on a hand-maintained list of "which terms are
duplicated where" (that list is exactly the kind of thing that goes stale —
see the SUMMARY.md / all_modules.md staleness incident this was written to
prevent). Instead it AUTO-DISCOVERS every substantively-declared subject in
each module and flags any subject declared in 2+ modules whose triples don't
match exactly.

A subject counts as "substantively declared" in a module if that module says
more about it than {rdf:type, rdfs:label} — i.e. it's not just a lightweight
foreign-class stub kept for Graffoo rendering (matches the heuristic in
cq_module_traceability.py).

Usage:
    python check_duplication_consistency.py            # print the report
    python check_duplication_consistency.py --check    # exit 1 on any mismatch
"""
import itertools
import pathlib
import sys

import rdflib
from rdflib import RDF, RDFS

HERE = pathlib.Path(__file__).parent.parent
MODULES_DIR = HERE / "modules"

# core.ttl deliberately excluded — see module docstring above.
SIBLING_MODULES = [
    "01-survey.ttl",
    "02-agent-role.ttl",
    "03-equipment-and-raw-capture.ttl",
    "04-observation-and-photo-documentation.ttl",
    "05-digitization-process.ttl",
    "06-dcat-publication.ttl",
]


def normalize(g: rdflib.Graph, node, seen=frozenset()):
    """Recursively canonicalize a node so blank-node identity (which differs
    across independently-parsed files even for structurally-identical
    restrictions) doesn't cause false mismatches."""
    if not isinstance(node, rdflib.BNode):
        return node
    if node in seen:
        return ("CYCLE",)
    seen = seen | {node}
    props = tuple(sorted(
        (str(p), normalize(g, o, seen)) for p, o in g.predicate_objects(node)
    ))
    return ("BNODE", props)


def subject_signature(g: rdflib.Graph, subject) -> frozenset:
    return frozenset(
        (str(p), normalize(g, o)) for p, o in g.predicate_objects(subject)
    )


def substantive_subjects(g: rdflib.Graph) -> set:
    declarable = {RDF.type}  # placeholder, unused directly
    subjects = set()
    for cls in (rdflib.OWL.Class, rdflib.OWL.ObjectProperty, rdflib.OWL.DatatypeProperty, rdflib.OWL.AnnotationProperty):
        for subj in g.subjects(RDF.type, cls):
            predicates = set(g.predicates(subj, None)) - {RDF.type, RDFS.label}
            if predicates:
                subjects.add(subj)
    return subjects


def main() -> None:
    check_mode = "--check" in sys.argv

    graphs = {}
    for name in SIBLING_MODULES:
        g = rdflib.Graph()
        g.parse(str(MODULES_DIR / name), format="turtle")
        graphs[name] = g

    # subject -> {module_name: signature}
    by_subject: dict = {}
    for name, g in graphs.items():
        for subj in substantive_subjects(g):
            by_subject.setdefault(subj, {})[name] = subject_signature(g, subj)

    shared = {s: mods for s, mods in by_subject.items() if len(mods) >= 2}

    mismatches = []
    print("| Term | Modules | Status |")
    print("|---|---|---|")
    for subj in sorted(shared, key=str):
        mods = shared[subj]
        sigs = list(mods.values())
        ok = all(sig == sigs[0] for sig in sigs)
        mod_list = ", ".join(f"`{m[:-4]}`" for m in sorted(mods))
        status = "OK (identical)" if ok else "**MISMATCH**"
        print(f"| `{subj}` | {mod_list} | {status} |")
        if not ok:
            mismatches.append((subj, mods))

    print(f"\n{len(shared)} term(s) shared across 2+ sibling modules; {len(mismatches)} mismatch(es).")

    if mismatches:
        print("\n--- Mismatch detail ---", file=sys.stderr)
        for subj, mods in mismatches:
            print(f"\n{subj}:", file=sys.stderr)
            mod_names = sorted(mods)
            base_name, base_sig = mod_names[0], mods[mod_names[0]]
            for other_name in mod_names[1:]:
                other_sig = mods[other_name]
                only_base = base_sig - other_sig
                only_other = other_sig - base_sig
                if only_base or only_other:
                    print(f"  {base_name} vs {other_name}:", file=sys.stderr)
                    for p, o in only_base:
                        print(f"    only in {base_name}: {p} {o}", file=sys.stderr)
                    for p, o in only_other:
                        print(f"    only in {other_name}: {p} {o}", file=sys.stderr)

    if check_mode:
        if mismatches:
            print(f"\nERROR: {len(mismatches)} duplicated term(s) have drifted out of sync.", file=sys.stderr)
            sys.exit(1)
        print("\nOK: every sibling-duplicated term is byte-identical across modules.", file=sys.stderr)


if __name__ == "__main__":
    main()
