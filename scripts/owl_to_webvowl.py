#!/usr/bin/env python3
"""Convert an rdflib Graph holding an OWL ontology into a WebVOWL-compatible JSON
document (the format consumed by `webvowl.app.js`'s default `data/ontology.json`
loading path).

This is a from-scratch, dependency-free (beyond rdflib) reimplementation of what
the official OWL2VOWL/WIDOCO Java tool produces, scoped to what this project's
ontology actually uses:

  - named classes and their rdfs:subClassOf hierarchy
  - object properties (domain/range/sub-property/inverse/functional attributes)
  - datatype properties (domain, rendered against a shared rdfs:Literal node)

NOT covered (see docs/ontology's "v1 scope" note): OWL restrictions
(someValuesFrom/cardinality), owl:disjointWith, owl:equivalentClass/Property.
None of those are load-bearing for this ontology's class/property structure.

Classes/properties whose IRI is outside `primary_namespaces` are flagged
"external" (rendered grey by WebVOWL), matching how WIDOCO treats imported terms.
"""
from __future__ import annotations

import rdflib
from rdflib import OWL, RDF, RDFS
from rdflib.term import URIRef

FUNCTIONAL_TYPES = {
    OWL.FunctionalProperty: "functional",
    OWL.InverseFunctionalProperty: "inverseFunctional",
    OWL.TransitiveProperty: "transitive",
    OWL.SymmetricProperty: "symmetric",
}

LITERAL_NODE_ID = "literal"


def local_name(iri: str) -> str:
    if "#" in iri:
        return iri.rsplit("#", 1)[1]
    return iri.rstrip("/").rsplit("/", 1)[-1]


def base_iri(iri: str) -> str:
    if "#" in iri:
        return iri.rsplit("#", 1)[0]
    return iri.rstrip("/").rsplit("/", 1)[0]


def _label_and_comment(graph: rdflib.Graph, subject: URIRef) -> tuple[dict, dict]:
    label = {"IRI-based": local_name(str(subject))}
    for value in graph.objects(subject, RDFS.label):
        lang = getattr(value, "language", None) or "en"
        label[lang] = str(value)
    comment = {}
    for value in graph.objects(subject, RDFS.comment):
        lang = getattr(value, "language", None) or "en"
        comment[lang] = str(value)
    return label, comment


def discover_entities(graph: rdflib.Graph) -> dict:
    """Find every class/property this graph declares or references.

    Shared between `graph_to_webvowl` (below) and `lode_crossref.py` so both
    generators agree on exactly which entities exist in a given module/graph.
    """
    declared_classes = {s for s in graph.subjects(RDF.type, OWL.Class) if isinstance(s, URIRef)}
    declared_object_props = {s for s in graph.subjects(RDF.type, OWL.ObjectProperty) if isinstance(s, URIRef)}
    declared_datatype_props = {s for s in graph.subjects(RDF.type, OWL.DatatypeProperty) if isinstance(s, URIRef)}
    declared_individuals = {s for s in graph.subjects(RDF.type, OWL.NamedIndividual) if isinstance(s, URIRef)}

    referenced_classes: set[URIRef] = set()
    for prop in declared_object_props | declared_datatype_props:
        for o in graph.objects(prop, RDFS.domain):
            if isinstance(o, URIRef):
                referenced_classes.add(o)
        if prop in declared_object_props:
            for o in graph.objects(prop, RDFS.range):
                if isinstance(o, URIRef):
                    referenced_classes.add(o)
    for c in declared_classes:
        for o in graph.objects(c, RDFS.subClassOf):
            if isinstance(o, URIRef):
                referenced_classes.add(o)

    return {
        "classes": declared_classes | referenced_classes,
        "declared_classes": declared_classes,
        "object_properties": declared_object_props,
        "datatype_properties": declared_datatype_props,
        "individuals": declared_individuals,
    }


class _IdAllocator:
    def __init__(self):
        self._next = 0
        self._ids: dict[str, str] = {}

    def get(self, key: str) -> str:
        if key not in self._ids:
            self._ids[key] = str(self._next)
            self._next += 1
        return self._ids[key]

    def __contains__(self, key: str) -> bool:
        return key in self._ids


def graph_to_webvowl(
    graph: rdflib.Graph,
    primary_namespaces: set[str],
    header_meta: dict,
) -> dict:
    """Build a WebVOWL JSON document from `graph`.

    `primary_namespaces` is the set of namespace strings (IRI prefixes, including
    trailing `#`/`/`) considered native to this ontology/module; any class or
    property outside them is marked "external".

    `header_meta` is passed through into the `header` block: expected keys
    `title`, `description`, `iri`, `version`, `authors` (list[str]), `other`
    (dict[str, str], free-form key/value pairs rendered in the metadata table).
    """
    ids = _IdAllocator()

    def is_native(iri: str) -> bool:
        return any(iri.startswith(ns) for ns in primary_namespaces)

    entities = discover_entities(graph)
    declared_object_props = entities["object_properties"]
    declared_datatype_props = entities["datatype_properties"]
    all_classes = sorted(entities["classes"], key=str)

    class_list = []
    class_attr_list = []
    for c in all_classes:
        cid = ids.get(str(c))
        class_list.append({"id": cid, "type": "owl:Class"})
        label, comment = _label_and_comment(graph, c)
        super_ids = [
            ids.get(str(s))
            for s in graph.objects(c, RDFS.subClassOf)
            if isinstance(s, URIRef) and s in all_classes
        ]
        attrs = []
        if not is_native(str(c)):
            attrs.append("external")
        entry = {
            "iri": str(c),
            "baseIri": base_iri(str(c)),
            "instances": 0,
            "label": label,
            "id": cid,
        }
        if comment:
            entry["comment"] = comment
        if super_ids:
            entry["superClasses"] = super_ids
        if attrs:
            entry["attributes"] = attrs
        class_attr_list.append(entry)

    # A single shared "literal" pseudo-class that datatype-property ranges point to,
    # matching WebVOWL's convention of one rdfs:Literal node per diagram.
    needs_literal_node = bool(declared_datatype_props)
    if needs_literal_node:
        lit_id = ids.get(LITERAL_NODE_ID)
        class_list.append({"id": lit_id, "type": "rdfs:Literal"})
        class_attr_list.append({
            "iri": "http://www.w3.org/2000/01/rdf-schema#Literal",
            "baseIri": "http://www.w3.org/2000/01/rdf-schema",
            "instances": 0,
            "label": {"IRI-based": "Literal", "en": "Literal"},
            "id": lit_id,
        })

    property_list = []
    property_attr_list = []

    def add_property(p: URIRef, kind: str):
        pid = ids.get(str(p))
        wire_type = "owl:objectProperty" if kind == "object" else "owl:datatypeProperty"
        property_list.append({"id": pid, "type": wire_type})
        label, comment = _label_and_comment(graph, p)

        domains = [o for o in graph.objects(p, RDFS.domain) if isinstance(o, URIRef) and str(o) in ids]
        ranges = [o for o in graph.objects(p, RDFS.range) if isinstance(o, URIRef) and str(o) in ids]

        entry = {
            "iri": str(p),
            "baseIri": base_iri(str(p)),
            "label": label,
            "id": pid,
        }
        if comment:
            entry["comment"] = comment
        if domains:
            entry["domain"] = ids.get(str(sorted(domains, key=str)[0]))
        if kind == "object" and ranges:
            entry["range"] = ids.get(str(sorted(ranges, key=str)[0]))
        elif kind == "datatype" and needs_literal_node:
            entry["range"] = ids.get(LITERAL_NODE_ID)

        supers = [
            ids.get(str(s))
            for s in graph.objects(p, RDFS.subPropertyOf)
            if isinstance(s, URIRef) and (str(s) in ids or s in declared_object_props | declared_datatype_props)
        ]
        if supers:
            entry["superproperty"] = supers

        inverses = list(graph.objects(p, OWL.inverseOf)) + list(graph.subjects(OWL.inverseOf, p))
        for inv in inverses:
            if isinstance(inv, URIRef):
                entry["inverse"] = ids.get(str(inv))
                break

        attrs = [kind]
        if not is_native(str(p)):
            attrs.append("external")
        for type_iri, attr_name in FUNCTIONAL_TYPES.items():
            if (p, RDF.type, type_iri) in graph:
                attrs.append(attr_name)
        entry["attributes"] = attrs

        property_attr_list.append(entry)

    for p in sorted(declared_object_props, key=str):
        add_property(p, "object")
    for p in sorted(declared_datatype_props, key=str):
        add_property(p, "datatype")

    # Second pass: fill in `subproperty` (reverse of `superproperty`) now that all
    # property ids are known.
    subproperty_of: dict[str, list[str]] = {}
    for entry in property_attr_list:
        for super_id in entry.get("superproperty", []):
            subproperty_of.setdefault(super_id, []).append(entry["id"])
    for entry in property_attr_list:
        subs = subproperty_of.get(entry["id"])
        if subs:
            entry["subproperty"] = subs

    header = {
        "languages": ["en", "undefined"],
        "baseIris": sorted({base_iri(str(c)) for c in all_classes} | {base_iri(str(p)) for p in declared_object_props | declared_datatype_props}),
        "title": {"en": header_meta.get("title", "")},
        "iri": header_meta.get("iri", ""),
        "version": header_meta.get("version", ""),
        "author": header_meta.get("authors", []),
        "description": {"en": header_meta.get("description", "")},
        "labels": {"en": header_meta.get("title", "")},
    }
    other = header_meta.get("other") or {}
    if other:
        header["other"] = {
            key: [{"identifier": key, "language": "undefined", "value": value, "type": "label"}]
            for key, value in other.items()
        }

    return {
        "_comment": "Generated by scripts/owl_to_webvowl.py — not official OWL2VOWL output.",
        "header": header,
        "namespace": [],
        "class": class_list,
        "classAttribute": class_attr_list,
        "property": property_list,
        "propertyAttribute": property_attr_list,
    }
