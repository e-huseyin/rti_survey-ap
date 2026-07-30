#!/usr/bin/env python3
"""Render a LODE-style ("Live OWL Documentation Environment", essepuntato.it/lode)
human-readable cross-reference for an ontology graph: one entity card per native
class/object-property/datatype-property/named-individual, in the same spirit as
WIDOCO's generated `sections/crossref-en.html` (see e.g.
https://aschimmenti.github.io/opino/ for a real example of that output).

Unlike `owl_to_webvowl.py` (which renders a *diagram*), this module renders
*prose*: definitions, super/sub-class and super/sub-property chains, "is in
domain of"/"is in range of" back-references, and inverse-of pairs. It does not
attempt to render OWL restrictions/equivalentClass/disjointWith as logical
expressions (LODE's "is equivalent to X and (p some Y)" style) — this
ontology's constraints live in its companion SHACL profile, not in OWL
restrictions, so there are none to render (verified: zero
owl:Restriction/equivalentClass/disjointWith triples across every module).

Only entities native to `primary_namespaces` get their own card; everything
else (CIDOC-CRM, ArCo, DCAT, ...) is linked out to its real IRI, matching how
LODE/WIDOCO treat imported terms.
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

import rdflib
from rdflib import OWL, RDF, RDFS
from rdflib.term import URIRef

sys.path.insert(0, str(Path(__file__).resolve().parent))
import owl_to_webvowl as o2v  # noqa: E402

TYPE_BADGE = {
    "class": ("c", "class"),
    "object": ("op", "object property"),
    "datatype": ("dp", "datatype property"),
    "individual": ("ni", "named individual"),
}


def _best_label(graph: rdflib.Graph, subject: URIRef) -> str:
    candidates = list(graph.objects(subject, RDFS.label))
    for value in candidates:
        lang = getattr(value, "language", None)
        if lang and lang.startswith("en"):
            return str(value)
    if candidates:
        return str(candidates[0])
    return o2v.local_name(str(subject))


def _best_comment(graph: rdflib.Graph, subject: URIRef) -> str | None:
    candidates = list(graph.objects(subject, RDFS.comment))
    for value in candidates:
        lang = getattr(value, "language", None)
        if lang and lang.startswith("en"):
            return str(value)
    return str(candidates[0]) if candidates else None


class _Renderer:
    def __init__(self, graph: rdflib.Graph, primary_namespaces: set[str], slug: str):
        self.graph = graph
        self.slug = slug
        self.primary_namespaces = primary_namespaces
        entities = o2v.discover_entities(graph)
        self.classes = sorted(entities["classes"], key=str)
        self.object_props = sorted(entities["object_properties"], key=str)
        self.datatype_props = sorted(entities["datatype_properties"], key=str)
        self.individuals = sorted(entities["individuals"], key=str)

        self.kind_of: dict[str, str] = {}
        for c in self.classes:
            self.kind_of[str(c)] = "class"
        for p in self.object_props:
            self.kind_of[str(p)] = "object"
        for p in self.datatype_props:
            self.kind_of[str(p)] = "datatype"
        for i in self.individuals:
            self.kind_of[str(i)] = "individual"

        self.native_cards = {
            str(e) for e in self.classes + self.object_props + self.datatype_props + self.individuals
            if self.is_native(str(e))
        }

    def is_native(self, iri: str) -> bool:
        return any(iri.startswith(ns) for ns in self.primary_namespaces)

    def label(self, subject) -> str:
        return _best_label(self.graph, subject)

    def anchor_id(self, iri: str) -> str:
        return f"{self.slug}-{o2v.local_name(iri)}"

    def link(self, subject) -> str:
        iri = str(subject)
        label = html.escape(self.label(subject))
        kind = self.kind_of.get(iri)
        badge = ""
        if kind:
            code, title = TYPE_BADGE[kind]
            badge = f' <sup class="type-{code}" title="{title}">{code}</sup>'
        if iri in self.native_cards:
            return f'<a href="#{self.anchor_id(iri)}" title="{html.escape(iri)}">{label}</a>{badge}'
        return f'<a href="{html.escape(iri)}" target="_blank" rel="noopener" title="{html.escape(iri)}">{label}</a>{badge}'

    def datatype_link(self, iri: str) -> str:
        label = html.escape(o2v.local_name(iri))
        return f'<a href="{html.escape(iri)}" target="_blank" rel="noopener" title="{html.escape(iri)}"><em>{label}</em></a>'

    def dl_row(self, term: str, values: list[str]) -> str:
        if not values:
            return ""
        return f"<dt>{html.escape(term)}</dt><dd>{', '.join(values)}</dd>"

    def entity_card(self, subject: URIRef, kind: str) -> str:
        iri = str(subject)
        code, title = TYPE_BADGE[kind]
        label = html.escape(self.label(subject))
        comment = _best_comment(self.graph, subject)
        rows = []

        if kind == "class":
            supers = [self.link(s) for s in self.graph.objects(subject, RDFS.subClassOf) if isinstance(s, URIRef)]
            subs = [
                self.link(s) for s in self.graph.subjects(RDFS.subClassOf, subject)
                if isinstance(s, URIRef) and s in self.classes
            ]
            in_domain_of = [
                self.link(p) for p in self.object_props + self.datatype_props
                if (p, RDFS.domain, subject) in self.graph
            ]
            in_range_of = [
                self.link(p) for p in self.object_props
                if (p, RDFS.range, subject) in self.graph
            ]
            has_members = [
                self.link(i) for i in self.individuals
                if (i, RDF.type, subject) in self.graph
            ]
            rows.append(self.dl_row("has super-classes", supers))
            rows.append(self.dl_row("has sub-classes", subs))
            rows.append(self.dl_row("is in domain of", in_domain_of))
            rows.append(self.dl_row("is in range of", in_range_of))
            rows.append(self.dl_row("has members", has_members))

        elif kind in ("object", "datatype"):
            supers = [self.link(s) for s in self.graph.objects(subject, RDFS.subPropertyOf) if isinstance(s, URIRef)]
            subs = [
                self.link(s) for s in self.graph.subjects(RDFS.subPropertyOf, subject)
                if isinstance(s, URIRef)
            ]
            domains = [self.link(d) for d in self.graph.objects(subject, RDFS.domain) if isinstance(d, URIRef)]
            if kind == "object":
                ranges = [self.link(r) for r in self.graph.objects(subject, RDFS.range) if isinstance(r, URIRef)]
            else:
                ranges = [
                    self.datatype_link(str(r)) for r in self.graph.objects(subject, RDFS.range)
                    if isinstance(r, URIRef)
                ]
            inverses = [
                self.link(i) for i in list(self.graph.objects(subject, OWL.inverseOf))
                + list(self.graph.subjects(OWL.inverseOf, subject))
                if isinstance(i, URIRef)
            ]
            rows.append(self.dl_row("has super-properties", supers))
            rows.append(self.dl_row("has sub-properties", subs))
            rows.append(self.dl_row("has domain", domains))
            rows.append(self.dl_row("has range", ranges))
            rows.append(self.dl_row("is inverse of", inverses))

        elif kind == "individual":
            types = [
                self.link(t) for t in self.graph.objects(subject, RDF.type)
                if isinstance(t, URIRef) and t != OWL.NamedIndividual
            ]
            rows.append(self.dl_row("has type", types))

        rows = [r for r in rows if r]
        description_block = f'<dl class="description">{"".join(rows)}</dl>' if rows else ""
        comment_block = (
            f'<div class="comment"><span>{html.escape(comment)}</span></div>' if comment else ""
        )

        return (
            f'<div class="entity" id="{self.anchor_id(iri)}">'
            f'<h4>{label} <sup class="type-{code}" title="{title}">{code}</sup>'
            f' <span class="backlink"><a href="#crossref">&uarr; top</a></span></h4>'
            f'<p class="iri"><strong>IRI:</strong> {html.escape(iri)}</p>'
            f"{comment_block}{description_block}"
            f"</div>"
        )

    def section(self, title: str, kind: str, entities: list) -> str:
        native = [e for e in entities if str(e) in self.native_cards]
        if not native:
            return ""
        toc = "".join(f'<li>{self.link(e)}</li>' for e in native)
        cards = "".join(self.entity_card(e, kind) for e in native)
        anchor = f"{self.slug}-section-{kind}"
        return (
            f'<div class="crossref-section" id="{anchor}">'
            f"<h3>{html.escape(title)} ({len(native)})</h3>"
            f'<ul class="hlist">{toc}</ul>'
            f"{cards}"
            f"</div>"
        )

    def overview_list(self, entities: list) -> str:
        native = [e for e in entities if str(e) in self.native_cards]
        if not native:
            return "<p><em>None in this module.</em></p>"
        return '<ul class="hlist">' + "".join(f"<li>{self.link(e)}</li>" for e in native) + "</ul>"

    def render_crossref(self) -> str:
        sections = [
            self.section("Classes", "class", self.classes),
            self.section("Object properties", "object", self.object_props),
            self.section("Datatype properties", "datatype", self.datatype_props),
            self.section("Named individuals", "individual", self.individuals),
        ]
        return "".join(s for s in sections if s)

    def render_overview(self) -> str:
        return (
            "<h4>Classes</h4>" + self.overview_list(self.classes) +
            "<h4>Object properties</h4>" + self.overview_list(self.object_props) +
            "<h4>Datatype properties</h4>" + self.overview_list(self.datatype_props) +
            "<h4>Named individuals</h4>" + self.overview_list(self.individuals)
        )

    def counts(self) -> dict:
        return {
            "classes": sum(1 for c in self.classes if str(c) in self.native_cards),
            "object_properties": sum(1 for p in self.object_props if str(p) in self.native_cards),
            "datatype_properties": sum(1 for p in self.datatype_props if str(p) in self.native_cards),
            "individuals": sum(1 for i in self.individuals if str(i) in self.native_cards),
        }


def render_view(graph: rdflib.Graph, primary_namespaces: set[str], slug: str) -> dict:
    """Return {"overview_html", "crossref_html", "counts"} for one module/global graph."""
    renderer = _Renderer(graph, primary_namespaces, slug)
    return {
        "overview_html": renderer.render_overview(),
        "crossref_html": renderer.render_crossref(),
        "counts": renderer.counts(),
    }
