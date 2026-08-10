#!/usr/bin/env python3
"""Merge the 7 modules/*.ttl files into a standalone rupemagna-rti-1_6-global.ttl.

Recombination path for the "modular" version of rupemagna-rti-1_6.ttl:
loads every module, drops the per-module owl:Ontology bookkeeping triples
(module IRIs, their owl:imports, versionIRI, title, description — metadata
about the split itself, not part of the original ontology's content), and
keeps everything else, including the single canonical rpm-rti:rti header
(carried in core.ttl). This script always loads core.ttl directly (it doesn't
resolve owl:imports itself), so it's unaffected by whether a module carries
its own core.ttl stubs or relies on catalog-v001.xml to resolve them in
Protégé/OWL2Graffoo (see modules/README.md). Sibling-to-sibling duplicates
(a class/property genuinely declared in full in 2+ non-core modules, since
those modules deliberately don't import each other) are real, deliberate
duplication — since RDF graphs are triple SETS, parsing the same triple from
two files is a no-op, so this merge naturally deduplicates all of that back
down. The result should be triple-set-equivalent to the original monolithic
rupemagna-rti-1_6.ttl.

Usage:
    python build_global.py
"""
import pathlib

import rdflib

HERE = pathlib.Path(__file__).parent.parent
MODULES_DIR = HERE / "modules"
OUTPUT = HERE / "rupemagna-rti-1_6-global.ttl"

MODULE_FILES = [
    "00-core.ttl",
    "01-survey.ttl",
    "02-agent-role.ttl",
    "03-equipment-and-raw-capture.ttl",
    "04-observation-and-photo-documentation.ttl",
    "05-digitization-process.ttl",
    "06-dcat-publication.ttl",
]

MOD_NS = rdflib.Namespace("https://w3id.org/rupemagna-rti/ontology/rti/1.5/modules/")


def dedupe_union_class_restrictions(g: rdflib.Graph) -> int:
    """Collapse structurally-identical [ a owl:Class ; owl:unionOf (...) ]
    blank-node restrictions into one — but ONLY when they're duplicates of the
    SAME (subject, predicate) axiom repeated across module files, e.g.
    dct:spatial's rdfs:domain restriction appearing in both survey.ttl and
    publication.ttl. Deliberately does NOT merge two different axioms that
    happen to restrict to the same class set (e.g. dct:spatial and
    prov:wasGeneratedBy both restrict to unionOf(Dataset, Distribution)) —
    those are two separate blank nodes in the ORIGINAL monolithic file too
    (Turtle's `[...]` always mints a fresh blank node per occurrence), so
    merging them would under-count relative to the original.

    Blank nodes aren't identified by content, so the SAME restriction written
    verbatim in two different module files parses into two DIFFERENT blank
    nodes once merged — harmless for CQ/SHACL (neither consults rdfs:domain/
    range), but it leaves redundant parallel restriction nodes in the merged
    graph. This rewires every triple that pointed at a duplicate onto one
    representative.
    """
    from rdflib.collection import Collection

    groups: dict[tuple, list[rdflib.BNode]] = {}
    for bnode in g.subjects(rdflib.OWL.unionOf, None):
        if (bnode, rdflib.RDF.type, rdflib.OWL.Class) not in g:
            continue
        list_head = g.value(bnode, rdflib.OWL.unionOf)
        member_uris = tuple(Collection(g, list_head))
        # Key by (every (subject, predicate) pair pointing at this bnode,
        # member content) — NOT content alone — so only true cross-file
        # duplicates of the same axiom collapse together.
        owners = tuple(sorted(g.subject_predicates(bnode)))
        key = (owners, member_uris)
        groups.setdefault(key, []).append(bnode)

    removed = 0
    for key, bnodes in groups.items():
        if len(bnodes) < 2:
            continue
        keep, *dupes = bnodes
        for dupe in dupes:
            # Rewire every (S, P, dupe) triple to point at `keep` instead.
            for s, p in list(g.subject_predicates(dupe)):
                g.remove((s, p, dupe))
                g.add((s, p, keep))
            # Remove the now-orphaned restriction node and its RDF list cells.
            list_head = g.value(dupe, rdflib.OWL.unionOf)
            g.remove((dupe, rdflib.RDF.type, rdflib.OWL.Class))
            g.remove((dupe, rdflib.OWL.unionOf, list_head))
            cell = list_head
            while cell and cell != rdflib.RDF.nil:
                next_cell = g.value(cell, rdflib.RDF.rest)
                g.remove((cell, rdflib.RDF.first, None))
                g.remove((cell, rdflib.RDF.rest, None))
                cell = next_cell
            removed += 1
    return removed


def main() -> None:
    g = rdflib.Graph()
    for name in MODULE_FILES:
        path = MODULES_DIR / name
        before = len(g)
        g.parse(str(path), format="turtle")
        print(f"  parsed {name}: +{len(g) - before} triples (total {len(g)})")

    # Strip the per-module owl:Ontology bookkeeping (module IRIs under
    # MOD_NS and every triple that has one as subject) — this is metadata
    # ABOUT the split, not part of the ontology's own content.
    module_ontology_iris = {
        s for s in g.subjects(rdflib.RDF.type, rdflib.OWL.Ontology) if str(s).startswith(str(MOD_NS))
    }
    removed = 0
    for iri in module_ontology_iris:
        for triple in list(g.triples((iri, None, None))):
            g.remove(triple)
            removed += 1
    print(f"  stripped {removed} module-bookkeeping triples ({len(module_ontology_iris)} module IRIs)")

    collapsed = dedupe_union_class_restrictions(g)
    print(f"  collapsed {collapsed} duplicate owl:unionOf restriction blank nodes")
    print(f"  final graph: {len(g)} triples")

    g.serialize(destination=str(OUTPUT), format="turtle")
    print(f"  wrote {OUTPUT}")


if __name__ == "__main__":
    main()
