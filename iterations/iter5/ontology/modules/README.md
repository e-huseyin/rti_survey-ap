# rupemagna-rti-1_5.2 — Modular decomposition

Two equivalent forms of the same ontology now exist side by side:

| Form | File(s) |
|---|---|
| **Global** (unchanged, single file) | [`../../rupemagna-rti-1_5.2.ttl`](../../rupemagna-rti-1_5.2.ttl) — the original monolithic ontology, untouched |
| **Global, rebuilt from modules** | [`../rupemagna-rti-1_5.2-global.ttl`](../rupemagna-rti-1_5.2-global.ttl) — produced by `build_global.py`; **proven graph-isomorphic** to the original (see Verification below) |
| **Modular** | [`../rupemagna-rti-1_5.2-modular.ttl`](../rupemagna-rti-1_5.2-modular.ttl) (entry point) + the 7 files in this directory |

## Clustering — v2

The module set was reclustered around how a domain expert actually thinks
about the pipeline, rather than a mechanical 1:1 mapping onto the CQ groups
(the original A–G split). No new classes, properties, or axioms were
introduced anywhere in this pass — it is a pure reorganisation of where the
CHS-ODP / ArCo / CRMdig terms the ontology already profiles are declared.

| Module | Cluster |
|---|---|
| [`survey.ttl`](survey.ttl) | The CHS-ODP survey pattern itself, kept close to the pattern's own shape |
| [`agent-role.ttl`](agent-role.ttl) | Agents |
| [`materials-raw-collection.ttl`](materials-raw-collection.ttl) | Materials (equipment/hardware/software) + the raw capture batch |
| [`observation-results-measures.ttl`](observation-results-measures.ttl) | Observations, their Results, and the measurements taken *on* those results |
| [`process.ttl`](process.ttl) | The digitalization process |
| [`publication.ttl`](publication.ttl) | DCAT publication |

## Why 7 base modules, no 8th "integration" file

The ontology genuinely isn't layerable into independent one-directional
pieces — the acquisition pipeline threads Survey → Materials/Raw Collection →
Observation/Results → Process → Publication together (e.g. `rpm-rti:RTISurvey`
subclasses both `chs:CulturalHeritageSurvey` and
`crmdig:D2_Digitization_Process`; `chs:hasResult`'s range spans both
`chs:Result` and `dcat:Dataset`).

Per project decision, every class or property that spans two or more modules
is declared **in full, verbatim**, in *every* module it touches — not
imported from one canonical location. Each module also carries lightweight
stubs (`X a owl:Class ; rdfs:label "..."@en .`) for any purely-foreign class
its own duplicated axioms reference, so **every module is independently
complete** and renders a full diagram when opened alone in
[OWL2Graffoo](https://github.com/jduchateau/OWL2Graffoo). `build_global.py`'s
merge step then collapses all of this back down — RDF triples are a set, so
an identical triple parsed from two files is a no-op on merge (see the one
nuance below).

## The 7 base modules (import **core.ttl only**, never each other)

| Module | Native content |
|---|---|
| [`core.ttl`](core.ttl) | Ontology header, Dublin-Core annotation-property declarations, the ~15 CIDOC-CRM/CRMdig top-level class stubs (`crm:E7_Activity`, `E52_Time-Span`, `E55_Type`, `E39_Actor`; `crmdig:D1/D2/D8/D9/D10/D14`; `acore:Method`, `acore:Location`; `chs:TemporalScope`) reused by 3+ modules, **and** the generic Measurement pattern (`muapit:MeasurementUnit`, `add:MeasurementType/MeasurementCollection/Measurement` + their properties) — promoted here because it's reused identically, with zero variation, by both `materials-raw-collection.ttl` and `observation-results-measures.ttl` |
| [`survey.ttl`](survey.ttl) | The CHS-ODP pattern itself: `chs:CulturalHeritageProject/Survey`, `CulturalProperty`, `FeatureOfInterest`, `Method`, method/technique properties, plus the RTI profile's instantiation of the ODP's "target": `arco:ArchaeologicalProperty` (the CulturalProperty ⊓ FeatureOfInterest bridge), `RockArtSite/Figure`, geo/GeoSPARQL, `acd:isSurveyOn`, `crmdig:L1_digitized` |
| [`agent-role.ttl`](agent-role.ttl) | PC14-reified `acore:AgentRole`, `hasAgentRole`/`hasAgent`, `roapit:withRole/Role`, `PhotographerRole`/`AnalystRole`, `foaf:Person`/`acore:Agent` |
| [`materials-raw-collection.ttl`](materials-raw-collection.ttl) | `chs:Equipment/Hardware/Software`, `chs:EquipmentConfiguration`, the session-level exposure + hardware-physical measurement vocabulary (4 units, 5 types), and `chs:ObservationCollection` / `rpm-rti:RawCaptureSet` — the raw, unprocessed 48-exposure multi-light batch |
| [`observation-results-measures.ttl`](observation-results-measures.ttl) | `chs:Observation`, `chs:Result`, `acd:PhotographicDocumentation`, and the per-image + PTM/RTI-processing measurement vocabulary (2 units, 11 types) — everything that characterises an observation's *output*, as opposed to the equipment that captured it |
| [`process.ttl`](process.ttl) | D10 execution subclasses (`RAWDevelopment`/`RTIFitting`/`RTIExport`), single-parent D9 outputs (`DevelopedImageSet`/`RTIModel`/`RTIRendering`), the L10/L11 provenance chain, `rpm-rti:derivedFrom`, the E55 `tech-rti` individual |
| [`publication.ttl`](publication.ttl) | `dcat:Dataset/DatasetSeries/Distribution`, `prov:wasGeneratedBy`, `tiapit:TimeInterval`, `rpm-rti:isDistributedAs` |

### Where the measurement vocabulary's 6 units / 15 types live

The generic pattern (classes + properties) is in `core.ttl`; the 21
individuals are split by what they characterise:

| Individuals | Module |
|---|---|
| `unit-iso-sensitivity`, `unit-f-stop`, `unit-second`, `unit-millimetre`; `mtype-iso`, `mtype-f-number`, `mtype-exposure-time`, `mtype-focal-length`, `mtype-physical-diameter` | `materials-raw-collection.ttl` (session exposure params + hardware physical dims) |
| `unit-megabyte`, `unit-pixel`; `mtype-file-size`, `mtype-image-width`, `mtype-image-height`, `mtype-ptm-crop-origin`, `mtype-ptm-nplanes`, `mtype-ptm-open`, `mtype-jpeg-quality`, `mtype-rti-basis-type`, `mtype-rti-web-layout`, `mtype-rti-color-profile-mode`, `mtype-rti-openlime` | `observation-results-measures.ttl` (per-image EXIF + PTM/RTI output params) |

## Duplication map — what's declared in more than one file

| Item | Declared in full in |
|---|---|
| `rpm-rti:RTISurvey` | survey.ttl, process.ttl |
| `rpm-rti:RawCaptureSet` | materials-raw-collection.ttl, process.ttl, publication.ttl |
| `acd:PhotographicDocumentation` (+ `digitalFileName`, `hasCaption`) | observation-results-measures.ttl, process.ttl, publication.ttl (**stub only** in materials-raw-collection.ttl) |
| `chs:hasFeatureOfInterest` | survey.ttl, observation-results-measures.ttl |
| `chs:hasResult` | observation-results-measures.ttl, publication.ttl |
| `chs:usesEquipmentConfiguration` (×2 — see note below), `isEquipmentConfigurationOf` | survey.ttl, materials-raw-collection.ttl |
| `chs:hasObservationCollection` | survey.ttl, materials-raw-collection.ttl |
| `add:hasMeasurementCollection` | materials-raw-collection.ttl, observation-results-measures.ttl |
| `acore:hasLocation` | survey.ttl, agent-role.ttl |
| `cis:hasSite` | survey.ttl, agent-role.ttl |
| `dct:spatial` | survey.ttl, publication.ttl |
| `schema:width`, `schema:height` | process.ttl, publication.ttl |
| `dct:hasPart` | materials-raw-collection.ttl, process.ttl, publication.ttl |
| `dct:isPartOf` | observation-results-measures.ttl, process.ttl, publication.ttl |
| `rpm-rti:RTIModel` | process.ttl, publication.ttl |
| `chs:CulturalHeritageSurvey` | survey.ttl, agent-role.ttl |
| `rpm-rti:RTISurvey` | survey.ttl, process.ttl, agent-role.ttl |

`chs:CulturalHeritageSurvey` and `rpm-rti:RTISurvey` were added to
`agent-role.ttl` specifically so that module answers "what can actually carry
an agent role?" on its own: `acore:hasAgentRole`'s domain is the generic
`crm:E7_Activity` (core.ttl); its two core-declared subclasses
(`D2_Digitization_Process` / "Digitization Process" and
`D10_Software_Execution` / "Software Execution") were already visible via the
core.ttl import, but `CulturalHeritageSurvey` ("Survey") previously appeared
only as a bare, edge-less stub — invisible in a Graffoo diagram as a source of
agent roles. `RTISurvey` (⊑ both) is the concrete class that actually carries
the role in the real KG data.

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

## Two distinct typing gaps that broke Graffoo rendering

Opening a single module in Protégé/OWL2Graffoo revealed two different classes
of "missing declaration," fixed differently:

### 1. Modules silently losing their OWN `core.ttl` dependencies

Every module's `owl:imports` points at an abstract versionIRI
(e.g. `https://w3id.org/rupemagna-rti/ontology/rti/1.5/modules/core/1.5`) that
is not a fetchable URL, and no Protégé catalog maps it to the local
`core.ttl`. Opening any module file **on its own** therefore fails to resolve
that import, so every `core.ttl` stub the module's own axioms terminate in
(`crm:E7_Activity`, `E52_Time-Span`, `E55_Type`, `E39_Actor`;
`crmdig:D1/D2/D8/D9/D10/D14`; `acore:Method`/`Location`; `chs:TemporalScope`;
the Measurement-pattern classes) renders as a dangling, untyped reference —
invisible in the diagram, including the domain of `acore:hasAgentRole` itself
(`crm:E7_Activity`) and its two concrete activity subclasses
(`D2_Digitization_Process` "Digitization Process",
`D10_Software_Execution` "Software Execution").

**Fixed in all 7 modules**: each one now carries a "CORE STUBS, DUPLICATED
LOCALLY" section duplicating — verbatim, identical labels and subClassOf
edges — exactly the `core.ttl` terms *that module's own axioms reference*.
Because these are byte-identical duplicates of triples already in `core.ttl`,
they add **zero** triples to the merged `global.ttl` (RDF graph union
collapses exact duplicates for free) — confirmed by re-running the full
verification after each module's fix.

**A missing link found by the same audit**: `materials-raw-collection.ttl`
and `observation-results-measures.ttl` each declared `add:MeasurementType` /
`muapit:MeasurementUnit` (the vocabulary classes) with their individuals, but
never duplicated `add:Measurement` itself or the 3 properties that actually
connect a `MeasurementCollection` to those individuals
(`add:hasMeasurement`, `add:measurementType`, `muapit:hasMeasurementUnit`,
`muapit:value`) — so every `MeasurementType`/`MeasurementUnit` individual in
both modules was an orphan, with nothing showing how it's actually used.
Fixed by duplicating the full chain (`add:Measurement` class + all 4
properties) into both modules, matching `core.ttl` verbatim. (Also confirmed:
**there is no direct property between `add:MeasurementCollection` and
`chs:ObservationCollection`** — the real path is
`ObservationCollection --hasMember--> Observation --hasResult-->
PhotographicDocumentation --hasMeasurementCollection--> MeasurementCollection`,
a multi-hop chain, not a shortcut. That's a genuine feature of the source
ontology, not a gap in the split.)

### 2. Terms never typed *anywhere in the whole ontology*, not even the original

`agent-role.ttl`'s `crm:PC14_carried_out_by` (the direct superclass of
`acore:AgentRole` itself) and 3 CRM properties used as `rdfs:subPropertyOf`
targets (`P01i_is_domain_of`, `P02_has_range`, `P14.1_in_the_role_of`) were
never typed anywhere — not in `core.ttl`, and not in the original monolithic
file either. This can't be fixed by "duplicate what core.ttl already has,"
since core.ttl doesn't have it either. Fixed by adding minimal stub triples
(`X a owl:Class`/`owl:ObjectProperty` + a label) directly in
`agent-role.ttl`'s "EXTERNAL VOCABULARY STUBS" section.

`process.ttl` had two more instances of the same category:
- `rpm-rti:RTIProcessing`'s only axiom is `rdfs:subClassOf
  crmdig:D3_Formal_Derivation`, and that CRMdig term was never typed anywhere
  either — leaving `RTIProcessing` a fully disconnected orphan (0 KG
  instances, no other property references it). Fixed the same way: a minimal
  `crmdig:D3_Formal_Derivation a owl:Class` stub.
- `crm:P14_carried_out_by` had **no `rdfs:domain` at all** in the original
  ontology (only `rdfs:range crm:E39_Actor`), leaving `E39_Actor` with no
  visible source edge. Unlike the pure typing-stub cases above, this one is a
  genuine **content addition**, explicitly authorized: added
  `rdfs:domain crm:E7_Activity`, mirroring `acore:hasAgentRole`'s own domain
  (the property is already documented, in `agent-role.ttl`'s own comment, as
  "the un-reified shortcut" to that same E7_Activity→Actor link — this domain
  makes that existing documentation actually hold as an axiom).

`core.ttl` itself had the same category-2 gap, hiding until the Measurement
pattern's *connecting* properties were actually duplicated into the two
modules that use it (see below): `crm:E54_Dimension` (superclass of
`add:Measurement`), `crm:E58_Measurement_Unit` (superclass of
`muapit:MeasurementUnit`), and `crm:P43_has_dimension` / `P91_has_unit` /
`P90_has_value` (the `subPropertyOf` targets of `hasMeasurement` /
`hasMeasurementUnit` / `value`) were never typed anywhere, not even in
`core.ttl`. Fixed with the same minimal-stub treatment, directly in `core.ttl`
(and duplicated into `materials-raw-collection.ttl` /
`observation-results-measures.ttl` alongside the properties that need them —
see "A missing link" above).

These are the **only** triples anywhere in this modular decomposition with no
counterpart in the original file — deliberate, minimal additions (mostly pure
typing of already-referenced external terms, plus the one authorized domain
addition), verified to change neither CQ nor SHACL results (see Verification
below). **If you want `crm:P14_carried_out_by`'s domain fix to be permanent
rather than specific to this modular split, it should also be added to the
canonical `../../rupemagna-rti-1_5.2.ttl` — not yet done, since that's a
decision about the source of truth, not the reorganization.**

The same category-2 pattern (an untyped-everywhere external CRM/DUL term)
may still recur in the remaining modules (e.g. `survey.ttl`'s
`arco:Survey`/`dul:Description`, `observation-results-measures.ttl`'s
`dul:Situation`/`crmsci:S4_Observation`/`crm:E36_Visual_Item`,
`materials-raw-collection.ttl`'s `crm:E22_Human-Made_Object`). Category 1
(a module losing its own `core.ttl` dependencies) is now fixed everywhere;
category 2 has only been audited for `agent-role.ttl` and `process.ttl` so
far.

## Verification

**1. Graph isomorphism vs. the original.** `rupemagna-rti-1_5.2-global.ttl`
(built from the 7 modules) was compared against the original
`rupemagna-rti-1_5.2.ttl` with `rdflib.compare.to_isomorphic()` — the standard
way to compare RDF graphs correctly under blank-node relabeling. Result:
**715 → 737 triples, exactly the 22 Graffoo-fix triples above and nothing
else** (`graph_diff` shows 0 triples only-in-original, 22 only-in-merged, all
22 accounted for by the category-2 fixes across `agent-role.ttl`,
`process.ttl`, and `core.ttl`). Before any category-2 fix the match was a
clean, full isomorphism (715 = 715). Re-verified after every round of fixes — the
category-1 "core stubs duplicated locally" fix across all 7 modules added
**zero** net triples (byte-identical duplicates of `core.ttl` content collapse
for free on merge); only category-2 fixes (typing stubs + the one authorized
`P14_carried_out_by` domain addition) grow the count, each time confirmed to
be exactly the intended addition and nothing else.

**2. All 29 competency questions, live.** Every `.rq` file in `../../cq/` was
run against (a) the original ontology + the Rupe Magna KG and (b) the rebuilt
global ontology + the same KG. **0/29 mismatches** — every query returns the
identical row count against both.

**3. Every module parses standalone.** Each of the 7 files in this directory
was independently `rdflib.Graph().parse()`-checked with no errors — a proxy
for "this file is well-formed enough to open directly in Protégé/OWL2Graffoo."

**4. SHACL.** This project's validation tooling (`validate_shapes.py` /
`pyshacl`) validates the KG data against the shapes files and never loads the
ontology TBox at all. Since this modularization touched only the ontology
file — not the KG data or the shapes — SHACL results are unaffected by
construction, independent of the isomorphism proof above.

## Build

```bash
python build_global.py   # regenerates rupemagna-rti-1_5.2-global.ttl from modules/*.ttl
```
