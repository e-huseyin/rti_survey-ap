# rupemagna-rti-1_5.2 — Modular decomposition

Two equivalent forms of the same ontology now exist side by side:

| Form | File(s) |
|---|---|
| **Global** (unchanged, single file) | [`../../rupemagna-rti-1_5.2.ttl`](../../rupemagna-rti-1_5.2.ttl) — the original monolithic ontology, untouched |
| **Global, rebuilt from modules** | [`../rupemagna-rti-1_5.2-global.ttl`](../rupemagna-rti-1_5.2-global.ttl) — produced by `build_global.py`; **proven graph-isomorphic** to the original (see Verification below) |
| **Modular** | [`../rupemagna-rti-1_5.2-modular.ttl`](../rupemagna-rti-1_5.2-modular.ttl) (entry point) + the 8 files in this directory |

## Why 8 modules, no 9th "integration" file

The ontology genuinely isn't layerable into independent one-directional pieces
— the acquisition pipeline threads Survey → Observation → Process →
Publication together, and Measurement ↔ Technical similarly (e.g.
`rpm-rti:RTISurvey` subclasses both `chs:CulturalHeritageSurvey` and
`crmdig:D2_Digitization_Process`; `chs:hasResult`'s range spans both
`chs:Result` and `dcat:Dataset`).

An earlier draft of this split used a 9th `integration.ttl` module to hold
every such cross-layer class/property, imported by everything else. That
produces a **correct but incomplete-per-file** picture: opening `survey.ttl`
alone in Protégé/[OWL2Graffoo](https://github.com/jduchateau/OWL2Graffoo)
wouldn't show `rpm-rti:RTISurvey` at all, since it lived only in
`integration.ttl`, which `survey.ttl` didn't import.

Per project decision, this was replaced with **full duplication** instead:
every class or property that spans two or more modules is declared **in full,
verbatim** in *every* module it touches — not imported from one canonical
location. Each module also carries lightweight stubs (`X a owl:Class ;
rdfs:label "..."@en .`) for any purely-foreign class its own duplicated axioms
reference, so **every module is independently complete** and renders a full
diagram when opened alone. `build_global.py`'s merge step then collapses all
of this back down — RDF triples are a set, so an identical triple parsed from
two files is a no-op on merge (see the one nuance below).

## The 8 modules (imports **core.ttl only**, never each other)

| Module | CQ group | Native content |
|---|---|---|
| [`core.ttl`](core.ttl) | — | Ontology header, Dublin-Core annotation-property declarations, and the ~15 CIDOC-CRM/CRMdig top-level class stubs (`crm:E7_Activity`, `E52_Time-Span`, `E55_Type`, `E39_Actor`; `crmdig:D1/D2/D8/D9/D10/D14`; `acore:Method`, `acore:Location`; `chs:TemporalScope`) reused by 3+ other modules |
| [`survey.ttl`](survey.ttl) | A | `chs:CulturalHeritageProject/Survey`, method (`chs:useMethod`, `crm:P32`), `arco:ArchaeologicalProperty` (the CulturalProperty ⊓ FeatureOfInterest bridge), RockArtSite/Figure, `acd:isSurveyOn`, `crmdig:L1_digitized`, GeoSPARQL geometry |
| [`observation.ttl`](observation.ttl) | B | `chs:ObservationCollection/Observation/Result`, `hasMember`/`inMember` |
| [`agent-role.ttl`](agent-role.ttl) | C | PC14-reified `acore:AgentRole`, `hasAgentRole`/`hasAgent`, `roapit:withRole/Role`, `PhotographerRole`/`AnalystRole`, `foaf:Person`/`acore:Agent` |
| [`technical.ttl`](technical.ttl) | D | `chs:Equipment/Hardware/Software`, `schema:version`, `foaf:page` |
| [`measurement.ttl`](measurement.ttl) | E | `muapit:MeasurementUnit` (6), `add:MeasurementType` (15), `add:MeasurementCollection/Measurement`, `chs:EquipmentConfiguration` |
| [`process.ttl`](process.ttl) | F | D10 execution subclasses (`RAWDevelopment`/`RTIFitting`/`RTIExport`), single-parent D9 outputs (`DevelopedImageSet`/`RTIModel`/`RTIRendering`), the L10/L11 provenance chain, `rpm-rti:derivedFrom`, the E55 `tech-rti` individual |
| [`publication.ttl`](publication.ttl) | G | `dcat:Dataset/DatasetSeries/Distribution`, `prov:wasGeneratedBy`, `tiapit:TimeInterval`, `rpm-rti:isDistributedAs` |

## Duplication map — what's declared in more than one file

| Item | Declared in full in |
|---|---|
| `rpm-rti:RTISurvey` | survey.ttl, process.ttl |
| `rpm-rti:RawCaptureSet` | observation.ttl, process.ttl, publication.ttl |
| `acd:PhotographicDocumentation` (+ `digitalFileName`, `hasCaption`) | observation.ttl, process.ttl, measurement.ttl, publication.ttl |
| `chs:hasFeatureOfInterest` | survey.ttl, observation.ttl |
| `chs:hasResult` | observation.ttl, publication.ttl |
| `chs:usesEquipmentConfiguration` (×2 — see note below), `isEquipmentConfigurationOf` | survey.ttl, measurement.ttl |
| `chs:hasObservationCollection` | survey.ttl, observation.ttl |
| `add:hasMeasurementCollection` | measurement.ttl, technical.ttl, observation.ttl |
| `acore:hasLocation` | survey.ttl, agent-role.ttl |
| `cis:hasSite` | survey.ttl, agent-role.ttl |
| `dct:spatial` | survey.ttl, publication.ttl |
| `schema:width`, `schema:height` | process.ttl, publication.ttl |
| `dct:hasPart` | observation.ttl, process.ttl, publication.ttl |
| `dct:isPartOf` | observation.ttl, process.ttl, publication.ttl |
| `rpm-rti:RTIModel` | process.ttl, publication.ttl |

**`chs:usesEquipmentConfiguration` is declared *twice in a row* within each of
those two files** — an exact pre-existing redundancy already present in the
original monolithic file (the second declaration adds `owl:inverseOf`).
Preserved verbatim per project decision: the split must not change what the
ontology asserts, including its existing quirks.

## The one thing `build_global.py` has to actively deduplicate

Every duplicated axiom above that has a `[ a owl:Class ; owl:unionOf (...) ]`
domain/range restriction creates a **fresh blank node** on each parse —
blank nodes aren't identified by content, so the same restriction written in
two files becomes two separate-but-structurally-identical blank nodes once
merged. Harmless for CQ/SHACL (SPARQL pattern-matches asserted triples; SHACL
in this project validates data against shapes and never even loads the
ontology file — see below), but it would leave redundant parallel restriction
nodes in the merged output. `build_global.py`'s `dedupe_union_class_restrictions()`
collapses these — keyed by *which property's domain/range* the restriction
belongs to, not by content alone, so it only merges true cross-file duplicates
of the *same* axiom and never accidentally merges two different axioms that
happen to restrict to the same class set (e.g. `dct:spatial` and
`prov:wasGeneratedBy` both restrict to `unionOf(Dataset, Distribution)` but
are — correctly — two separate blank nodes, exactly as in the original file).

## Verification

**1. Graph isomorphism (strongest check).** `rupemagna-rti-1_5.2-global.ttl`
(built from the 8 modules) and the original `rupemagna-rti-1_5.2.ttl` were
compared with `rdflib.compare.to_isomorphic()` — the standard way to compare
RDF graphs correctly under blank-node relabeling. Result: **715 triples each,
full isomorphic match.** This is a stronger guarantee than "same query
results" — it means the two files are the same RDF graph, so *any*
graph-based tool (SPARQL, SHACL, a reasoner) is provably unable to tell them
apart.

**2. All 29 competency questions, live.** Every `.rq` file in `../../cq/` was
run against (a) the original ontology + the Rupe Magna KG and (b) the rebuilt
global ontology + the same KG. **0/29 mismatches** — every query returns the
identical row count against both.

**3. SHACL.** This project's validation tooling (`validate_shapes.py` /
`pyshacl`) validates the KG data against the shapes files and never loads the
ontology TBox at all. Since this modularization touched only the ontology
file — not the KG data or the shapes — SHACL results are unaffected by
construction, independent of the isomorphism proof above.

## Build

```bash
python build_global.py   # regenerates rupemagna-rti-1_5.2-global.ttl from modules/*.ttl
```
