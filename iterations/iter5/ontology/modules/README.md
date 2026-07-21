# rupemagna-rti-1_5.2 — Modular decomposition

Two equivalent forms of the same ontology now exist side by side:

| Form | File(s) |
|---|---|
| **Global** (unchanged, single file) | [`../../rupemagna-rti-1_5.2.ttl`](../../rupemagna-rti-1_5.2.ttl) — the original monolithic ontology, untouched |
| **Global, rebuilt from modules** | [`../rupemagna-rti-1_5.2-global.ttl`](../rupemagna-rti-1_5.2-global.ttl) — produced by `build_global.py`; **proven graph-isomorphic** to the original (see Verification below) |
| **Modular** | [`../rupemagna-rti-1_5.2-modular.ttl`](../rupemagna-rti-1_5.2-modular.ttl) (entry point) + the 7 files in this directory |

Two OASIS XML catalogs ([`catalog-v001.xml`](catalog-v001.xml) here, [`../catalog-v001.xml`](../catalog-v001.xml) at the ontology root) map every module's abstract `owl:imports` versionIRI to the local sibling file, so Protégé/OWL2Graffoo (or any OWL-API tool) resolves `owl:imports 00-core.ttl` automatically instead of needing it duplicated by hand — see "Why 7 base modules" below.

## Clustering — v2

The module set was reclustered around how a domain expert actually thinks
about the pipeline, rather than a mechanical 1:1 mapping onto the CQ groups
(the original A–G split). No new classes, properties, or axioms were
introduced anywhere in this pass — it is a pure reorganisation of where the
CHS-ODP / ArCo / CRMdig terms the ontology already profiles are declared.

| Module | Cluster |
|---|---|
| [`01-survey.ttl`](01-survey.ttl) | The CHS-ODP survey pattern itself, kept close to the pattern's own shape |
| [`02-agent-role.ttl`](02-agent-role.ttl) | Agents |
| [`03-equipment-and-raw-capture.ttl`](03-equipment-and-raw-capture.ttl) | Materials (equipment/hardware/software) + the raw capture batch |
| [`04-observation-and-photo-documentation.ttl`](04-observation-and-photo-documentation.ttl) | Observations, their Results, and the measurements taken *on* those results |
| [`05-digitization-process.ttl`](05-digitization-process.ttl) | The digitalization process |
| [`06-dcat-publication.ttl`](06-dcat-publication.ttl) | DCAT publication |

## Why 7 base modules, no 8th "integration" file

The ontology genuinely isn't layerable into independent one-directional
pieces — the acquisition pipeline threads Survey → Materials/Raw Collection →
Observation/Results → Process → Publication together (e.g. `rpm-rti:RTISurvey`
subclasses both `chs:CulturalHeritageSurvey` and
`crmdig:D2_Digitization_Process`; `chs:hasResult`'s range spans both
`chs:Result` and `dcat:Dataset`).

Per project decision, every class or property that spans two or more of the
**6 domain modules** (everything except `00-core.ttl`) is declared **in full,
verbatim**, in *every* module it touches — not imported from one canonical
location, because those 6 modules deliberately don't import each other.
`00-core.ttl` is different: it's a genuine single-owner shared foundation
imported by all 6, so its content is resolved via `owl:imports` + the two
`catalog-v001.xml` files instead of being duplicated (see the next section).

Each domain module also carries lightweight stubs
(`X a owl:Class ; rdfs:label "..."@en .`) for any purely-foreign class its
own duplicated axioms reference, so **every module is independently
complete** and renders a full diagram when opened alone in
[OWL2Graffoo](https://github.com/jduchateau/OWL2Graffoo). `build_global.py`'s
merge step then collapses all of this back down — RDF triples are a set, so
an identical triple parsed from two files is a no-op on merge (see the one
nuance below). [`check_duplication_consistency.py`](../check_duplication_consistency.py)
auto-discovers every sibling-duplicated term and verifies all copies stay
byte-identical (see "Duplication consistency check" below) — it doesn't rely
on a hand-maintained list, precisely because a hand-maintained list is what
went stale for `acore:hasLocation`/`cis:hasSite` in an earlier pass (that
mismatch is now fixed).

## The 7 base modules (import **00-core.ttl only**, never each other)

| Module | Instantiates (ODP/pattern) | Native content |
|---|---|---|
| [`00-core.ttl`](00-core.ttl) | ARCo/MU-APIT generic Measurement ODP; shared CIDOC-CRM top-level stubs (not a domain notion — shared foundation) | Ontology header, Dublin-Core annotation-property declarations, the ~15 CIDOC-CRM/CRMdig top-level class stubs (`crm:E7_Activity`, `E52_Time-Span`, `E55_Type`, `E39_Actor`; `crmdig:D1/D2/D8/D9/D10/D14`; `acore:Method`, `acore:Location`; `chs:TemporalScope`) reused by 3+ modules, **and** the generic Measurement pattern (`muapit:MeasurementUnit`, `add:MeasurementType/MeasurementCollection/Measurement` + their properties) — promoted here because it's reused identically, with zero variation, by both `03-equipment-and-raw-capture.ttl` and `04-observation-and-photo-documentation.ttl` |
| [`01-survey.ttl`](01-survey.ttl) | Cultural Heritage Survey ODP (CHS-ODP), bridged to ArCo's Archaeological Property pattern | The CHS-ODP pattern itself: `chs:CulturalHeritageProject/Survey`, `CulturalProperty`, `FeatureOfInterest`, `Method`, method/technique properties, plus the RTI profile's instantiation of the ODP's "target": `arco:ArchaeologicalProperty` (the CulturalProperty ⊓ FeatureOfInterest bridge), `RockArtSite/Figure`, geo/GeoSPARQL, `acd:isSurveyOn`, `crmdig:L1_digitized` |
| [`02-agent-role.ttl`](02-agent-role.ttl) | CIDOC-CRM PC14 (Carried Out By) reified n-ary relation pattern | PC14-reified `acore:AgentRole`, `hasAgentRole`/`hasAgent`, `roapit:withRole/Role`, `PhotographerRole`/`AnalystRole`, `foaf:Person`/`acore:Agent` |
| [`03-equipment-and-raw-capture.ttl`](03-equipment-and-raw-capture.ttl) | CHS Equipment/EquipmentConfiguration pattern + the Measurement ODP applied to exposure parameters | `chs:Equipment/Hardware/Software`, `chs:EquipmentConfiguration`, the session-level exposure + hardware-physical measurement vocabulary (4 units, 5 types), and `chs:ObservationCollection` / `rpm-rti:RawCaptureSet` — the raw, unprocessed 48-exposure multi-light batch |
| [`04-observation-and-photo-documentation.ttl`](04-observation-and-photo-documentation.ttl) | CHS Observation/Result pattern + the Measurement ODP applied to output parameters | `chs:Observation`, `chs:Result`, `acd:PhotographicDocumentation`, and the per-image + PTM/RTI-processing measurement vocabulary (2 units, 11 types) — everything that characterises an observation's *output*, as opposed to the equipment that captured it |
| [`05-digitization-process.ttl`](05-digitization-process.ttl) | CRMdig/CHAD-AP digital-provenance pattern (D2 acquisition → D10 executions via L10/L11 over D9 objects) | D10 execution subclasses (`RAWDevelopment`/`RTIFitting`/`RTIExport`), single-parent D9 outputs (`DevelopedImageSet`/`RTIModel`/`RTIRendering`), the L10/L11 provenance chain, `rpm-rti:derivedFrom`, the E55 `tech-rti` individual |
| [`06-dcat-publication.ttl`](06-dcat-publication.ttl) | DCAT dataset-publication pattern | `dcat:Dataset/DatasetSeries/Distribution`, `prov:wasGeneratedBy`, `tiapit:TimeInterval`, `rpm-rti:isDistributedAs` |

### Where the measurement vocabulary's 6 units / 15 types live

The generic pattern (classes + properties) is in `00-core.ttl`; the 21
individuals are split by what they characterise:

| Individuals | Module |
|---|---|
| `unit-iso-sensitivity`, `unit-f-stop`, `unit-second`, `unit-millimetre`; `mtype-iso`, `mtype-f-number`, `mtype-exposure-time`, `mtype-focal-length`, `mtype-physical-diameter` | `03-equipment-and-raw-capture.ttl` (session exposure params + hardware physical dims) |
| `unit-megabyte`, `unit-pixel`; `mtype-file-size`, `mtype-image-width`, `mtype-image-height`, `mtype-ptm-crop-origin`, `mtype-ptm-nplanes`, `mtype-ptm-open`, `mtype-jpeg-quality`, `mtype-rti-basis-type`, `mtype-rti-web-layout`, `mtype-rti-color-profile-mode`, `mtype-rti-openlime` | `04-observation-and-photo-documentation.ttl` (per-image EXIF + PTM/RTI output params) |

## Duplication consistency check

Rather than hand-maintain a "what's declared in more than one file" table
(the previous version of this README did — it went stale: it claimed
`acore:hasLocation`/`cis:hasSite` were duplicated into `02-agent-role.ttl`, but
that module never actually carried those triples, only the claim in its own
header comment), [`check_duplication_consistency.py`](../check_duplication_consistency.py)
**auto-discovers** every term substantively declared in 2+ of the 6 domain
modules and verifies every copy is byte-identical:

```bash
python check_duplication_consistency.py --check   # exit 1 on any drift
```

Current output (regenerate any time a module changes — this table is a
snapshot, the script is the source of truth):

| Term | Modules | Status |
|---|---|---|
| `dct:hasPart` | `03-equipment-and-raw-capture`, `05-digitization-process`, `06-dcat-publication` | OK |
| `dct:isPartOf` | `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` | OK |
| `dct:spatial` | `01-survey`, `06-dcat-publication` | OK |
| `chs:CulturalHeritageSurvey` | `01-survey`, `02-agent-role` | OK |
| `chs:hasFeatureOfInterest` | `01-survey`, `04-observation-and-photo-documentation` | OK |
| `chs:hasMember` | `04-observation-and-photo-documentation`, `06-dcat-publication` | OK |
| `chs:hasObservationCollection` | `01-survey`, `03-equipment-and-raw-capture` | OK |
| `chs:hasResult` | `04-observation-and-photo-documentation`, `06-dcat-publication` | OK |
| `chs:inMember` | `04-observation-and-photo-documentation`, `06-dcat-publication` | OK |
| `chs:isEquipmentConfigurationOf` | `01-survey`, `03-equipment-and-raw-capture` | OK |
| `chs:usesEquipmentConfiguration` (×2 — see note below) | `01-survey`, `03-equipment-and-raw-capture` | OK |
| `schema:height` | `05-digitization-process`, `06-dcat-publication` | OK |
| `schema:width` | `05-digitization-process`, `06-dcat-publication` | OK |
| `acd:PhotographicDocumentation` | `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` | OK |
| `add:digitalFileName` | `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` | OK |
| `add:hasCaption` | `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` | OK |
| `add:hasMeasurementCollection` | `03-equipment-and-raw-capture`, `04-observation-and-photo-documentation` | OK |
| `rpm-rti:RTIModel` | `05-digitization-process`, `06-dcat-publication` | OK |
| `rpm-rti:RTISurvey` | `01-survey`, `02-agent-role`, `05-digitization-process` | OK |
| `rpm-rti:RawCaptureSet` | `03-equipment-and-raw-capture`, `05-digitization-process`, `06-dcat-publication` | OK |

20 terms shared, 0 mismatches. `03-equipment-and-raw-capture.ttl` also carries a
**stub-only** (not substantive, so not listed above) reference to
`acd:PhotographicDocumentation`.

`chs:CulturalHeritageSurvey` and `rpm-rti:RTISurvey` were added to
`02-agent-role.ttl` specifically so that module answers "what can actually carry
an agent role?" on its own: `acore:hasAgentRole`'s domain is the generic
`crm:E7_Activity` (00-core.ttl); its two core-declared subclasses
(`D2_Digitization_Process` / "Digitization Process" and
`D10_Software_Execution` / "Software Execution") were already visible via the
00-core.ttl import, but `CulturalHeritageSurvey` ("Survey") previously appeared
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

### 1. Modules silently losing their OWN `00-core.ttl` dependencies

Every module's `owl:imports` points at an abstract versionIRI
(e.g. `https://w3id.org/rupemagna-rti/ontology/rti/1.5/modules/core/1.5`) that
is not a fetchable URL, and no Protégé catalog maps it to the local
`00-core.ttl`. Opening any module file **on its own** therefore fails to resolve
that import, so every `00-core.ttl` stub the module's own axioms terminate in
(`crm:E7_Activity`, `E52_Time-Span`, `E55_Type`, `E39_Actor`;
`crmdig:D1/D2/D8/D9/D10/D14`; `acore:Method`/`Location`; `chs:TemporalScope`;
the Measurement-pattern classes) renders as a dangling, untyped reference —
invisible in the diagram, including the domain of `acore:hasAgentRole` itself
(`crm:E7_Activity`) and its two concrete activity subclasses
(`D2_Digitization_Process` "Digitization Process",
`D10_Software_Execution` "Software Execution").

**First fix (superseded)**: each of the 6 domain modules briefly carried a
"CORE STUBS, DUPLICATED LOCALLY" section duplicating — verbatim, identical
labels and subClassOf edges — exactly the `00-core.ttl` terms *that module's own
axioms reference*. This worked (byte-identical duplicates of `00-core.ttl`
content add zero triples to the merged `global.ttl`, since RDF graph union
collapses exact duplicates for free) but treated the symptom, not the cause:
it left 7 more little lists to keep in sync by hand every time `00-core.ttl`
changed.

**Actual fix**: [`catalog-v001.xml`](catalog-v001.xml) (this directory) and
[`../catalog-v001.xml`](../catalog-v001.xml) (ontology root) are OASIS XML
catalogs that map every module's abstract `owl:imports` versionIRI to the
local sibling `.ttl` file. Protégé, OWL2Graffoo, and any other OWL-API-based
tool read a `catalog-v001.xml` in the directory of the file being opened
automatically — no configuration needed beyond the file being present. With
it in place, `owl:imports 00-core.ttl` genuinely resolves when any module is
opened standalone, so the "CORE STUBS, DUPLICATED LOCALLY" sections have been
**removed from all 6 domain modules** — `00-core.ttl`'s content is imported, not
copied. This only covers `00-core.ttl` (the one module every other module
imports); it does not and cannot cover the sibling-to-sibling duplicates
below, since those modules deliberately don't import each other — see
"Duplication consistency check" above for how those stay in sync instead.

**A missing link found by the same audit**: `03-equipment-and-raw-capture.ttl`
and `04-observation-and-photo-documentation.ttl` each declared `add:MeasurementType` /
`muapit:MeasurementUnit` (the vocabulary classes) with their individuals, but
never duplicated `add:Measurement` itself or the 3 properties that actually
connect a `MeasurementCollection` to those individuals
(`add:hasMeasurement`, `add:measurementType`, `muapit:hasMeasurementUnit`,
`muapit:value`) — so every `MeasurementType`/`MeasurementUnit` individual in
both modules was an orphan, with nothing showing how it's actually used.
Fixed at the time by duplicating the full chain (`add:Measurement` class +
all 4 properties) into both modules, matching `00-core.ttl` verbatim; that
duplication has since been removed along with the rest of "CORE STUBS,
DUPLICATED LOCALLY" (see above) — `catalog-v001.xml` now resolves the whole
chain from `00-core.ttl` directly. (Also confirmed:
**there is no direct property between `add:MeasurementCollection` and
`chs:ObservationCollection`** — the real path is
`ObservationCollection --hasMember--> Observation --hasResult-->
PhotographicDocumentation --hasMeasurementCollection--> MeasurementCollection`,
a multi-hop chain, not a shortcut. That's a genuine feature of the source
ontology, not a gap in the split.)

### 2. Terms never typed *anywhere in the whole ontology*, not even the original

`02-agent-role.ttl`'s `crm:PC14_carried_out_by` (the direct superclass of
`acore:AgentRole` itself) and 3 CRM properties used as `rdfs:subPropertyOf`
targets (`P01i_is_domain_of`, `P02_has_range`, `P14.1_in_the_role_of`) were
never typed anywhere — not in `00-core.ttl`, and not in the original monolithic
file either. This can't be fixed by "duplicate what 00-core.ttl already has,"
since 00-core.ttl doesn't have it either. Fixed by adding minimal stub triples
(`X a owl:Class`/`owl:ObjectProperty` + a label) directly in
`02-agent-role.ttl`'s "EXTERNAL VOCABULARY STUBS" section.

`05-digitization-process.ttl` had two more instances of the same category:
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
  (the property is already documented, in `02-agent-role.ttl`'s own comment, as
  "the un-reified shortcut" to that same E7_Activity→Actor link — this domain
  makes that existing documentation actually hold as an axiom).

`00-core.ttl` itself had the same category-2 gap, hiding until the Measurement
pattern's *connecting* properties were actually duplicated into the two
modules that use it (see below): `crm:E54_Dimension` (superclass of
`add:Measurement`), `crm:E58_Measurement_Unit` (superclass of
`muapit:MeasurementUnit`), and `crm:P43_has_dimension` / `P91_has_unit` /
`P90_has_value` (the `subPropertyOf` targets of `hasMeasurement` /
`hasMeasurementUnit` / `value`) were never typed anywhere, not even in
`00-core.ttl`. Fixed with the same minimal-stub treatment, directly in
`00-core.ttl` (at the time, also duplicated into `03-equipment-and-raw-capture.ttl`
/ `04-observation-and-photo-documentation.ttl` alongside the properties that need
them — see "A missing link" above; that per-module copy has since been
removed, now resolved via `catalog-v001.xml` instead).

These are the **only** triples anywhere in this modular decomposition with no
counterpart in the original file — deliberate, minimal additions (mostly pure
typing of already-referenced external terms, plus the one authorized domain
addition), verified to change neither CQ nor SHACL results (see Verification
below). **If you want `crm:P14_carried_out_by`'s domain fix to be permanent
rather than specific to this modular split, it should also be added to the
canonical `../../rupemagna-rti-1_5.2.ttl` — not yet done, since that's a
decision about the source of truth, not the reorganization.**

The same category-2 pattern (an untyped-everywhere external CRM/DUL term)
may still recur in the remaining modules (e.g. `01-survey.ttl`'s
`arco:Survey`/`dul:Description`, `04-observation-and-photo-documentation.ttl`'s
`dul:Situation`/`crmsci:S4_Observation`/`crm:E36_Visual_Item`,
`03-equipment-and-raw-capture.ttl`'s `crm:E22_Human-Made_Object`). Category 1
(a module losing its own `00-core.ttl` dependencies) is now fixed everywhere;
category 2 has only been audited for `02-agent-role.ttl` and `05-digitization-process.ttl` so
far.

## CQ ↔ module traceability

The v1 module split mapped 1:1 onto the CQ group letters (A–G); the v2
recluster deliberately broke that mapping (see "Clustering — v2" above), so
individual module headers' "Corresponds to CQ group X" comments are now only
approximately true — a CQ can legitimately touch several modules once they're
grouped by domain-expert intuition instead of by CQ group.
[`cq_module_traceability.py`](../cq_module_traceability.py) regenerates the
real mapping by parsing each of the 19 v1.4 CQ queries
(`../../iter4/cq/cq11.rq`–`cq29.rq`, i.e. CQ-A1..G4 — the older `cq1`–`cq10`
generic set predates the CRM alignment and isn't mapped here) and checking
which modules substantively declare the terms it references:

```bash
python cq_module_traceability.py --check   # exit 1 if any CQ matches 0 modules
```

| CQ | Modules exercised |
|---|---|
| [CQ-A1 — Which rock-art figure did a given RTI survey document? ⚙](../../iter4/cq/cq11.rq) | `00-core`, `01-survey`, `02-agent-role`, `05-digitization-process` |
| [CQ-A2 — Which procedure (E29) and which technique (E55) characterise an](../../iter4/cq/cq12.rq) | `01-survey`, `02-agent-role` |
| [CQ-B1 — Which observations belong to a session, and what single RAF result](../../iter4/cq/cq13.rq) | `01-survey`, `02-agent-role`, `03-equipment-and-raw-capture`, `04-observation-and-photo-documentation`, `06-dcat-publication` |
| [CQ-B2 — Confirm the JPEG is a derivative, not a sibling result of the](../../iter4/cq/cq14.rq) | `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-C1 — Which agent carried out each activity, in which typed role?](../../iter4/cq/cq15.rq) | `02-agent-role` |
| [CQ-C2 — Does role assignment reach the processing stages, not just](../../iter4/cq/cq16.rq) | `00-core`, `02-agent-role` |
| [CQ-D1 — Which hardware and which software were used across a session's](../../iter4/cq/cq17.rq) | `03-equipment-and-raw-capture`, `05-digitization-process` |
| [CQ-D2 — Which exposure parameters (ISO, aperture, shutter, focal length)](../../iter4/cq/cq18.rq) | `00-core`, `03-equipment-and-raw-capture`, `04-observation-and-photo-documentation` |
| [CQ-E1 — Which per-image measurements (file size, width, height) does a given](../../iter4/cq/cq19.rq) | `00-core`, `03-equipment-and-raw-capture`, `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-E2 — Which PTM/RTI header parameters (crop origin, n-planes, open flag)](../../iter4/cq/cq20.rq) | `00-core`, `03-equipment-and-raw-capture`, `04-observation-and-photo-documentation`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-F1 — What is the processing chain of a session: which execution produced](../../iter4/cq/cq21.rq) | `00-core`, `05-digitization-process` |
| [CQ-F2 — From which raw capture set is a given RTI model derived](../../iter4/cq/cq22.rq) | `03-equipment-and-raw-capture`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-F3 — Full lineage of an RTI model back to the physical figure, with](../../iter4/cq/cq23.rq) | `00-core`, `01-survey`, `02-agent-role`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-F4 — Can every activity of one acquisition session be enumerated](../../iter4/cq/cq24.rq) | `00-core`, `01-survey`, `02-agent-role`, `05-digitization-process` |
| [CQ-F5 — When did each pipeline activity run (time-spans)?](../../iter4/cq/cq25.rq) | `01-survey`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-G1 — How is each data object published — which distribution, format, and](../../iter4/cq/cq26.rq) | `00-core`, `03-equipment-and-raw-capture`, `05-digitization-process`, `06-dcat-publication` |
| [CQ-G2 — Which acquisition datasets make up a figure's series, and how many](../../iter4/cq/cq27.rq) | `06-dcat-publication` |
| [CQ-G3 — Where is a rock-art figure located, and which site is it part of?](../../iter4/cq/cq28.rq) | `01-survey` |
| [CQ-G4 — Which renderings were produced from a given RTI model? ⚠](../../iter4/cq/cq29.rq) | `05-digitization-process`, `06-dcat-publication` |

All 19 CQs match at least one module. `00-core` shows up often because most
CQs traverse `crm:E7_Activity`/CRMdig top-level classes that live there.

## Verification

**1. Graph isomorphism vs. the original.** `rupemagna-rti-1_5.2-global.ttl`
(built from the 7 modules) was compared against the original
`rupemagna-rti-1_5.2.ttl` with `rdflib.compare.to_isomorphic()` — the standard
way to compare RDF graphs correctly under blank-node relabeling. Result:
**715 → 737 triples, exactly the 22 Graffoo-fix triples above and nothing
else** (`graph_diff` shows 0 triples only-in-original, 22 only-in-merged, all
22 accounted for by the category-2 fixes across `02-agent-role.ttl`,
`05-digitization-process.ttl`, and `00-core.ttl`). Before any category-2 fix the match was a
clean, full isomorphism (715 = 715). Re-verified after every round of fixes — the
category-1 "core stubs duplicated locally" fix across all 7 modules added
**zero** net triples (byte-identical duplicates of `00-core.ttl` content collapse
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

**5. Catalog-based `00-core.ttl` fix + duplication removal, re-verified.** After
adding `catalog-v001.xml` and removing the "CORE STUBS, DUPLICATED LOCALLY"
sections from all 6 domain modules, `build_global.py` was re-run and its
output re-compared triple-for-triple (not just isomorphism-checked) against
the pre-change `global.ttl`: **identical**, as expected — `build_global.py`
always parses `00-core.ttl` directly regardless of whether a module also
duplicates it, so removing the duplication changes nothing about the merged
result. All 29 CQ queries were re-run against the rebuilt global + KG: **0
errors**; the same 4 queries return 0 rows as before (`cq6`, `cq14`, `cq16`,
`cq29` — pre-existing KG-data gaps documented in each query's own header
comment, not a regression from this change).

## Build

```bash
python build_global.py                  # regenerates rupemagna-rti-1_5.2-global.ttl from modules/*.ttl
python build_graffoo_modules.py         # regenerates graffoo/<module>_core.ttl (00-core.ttl merged into each domain module, for standalone Graffoo diagramming — no catalog needed)
python check_duplication_consistency.py --check   # verifies sibling-to-sibling duplicates haven't drifted
python cq_module_traceability.py --check           # verifies every CQ still matches at least one module
```

### Graffoo diagrams

[OWL2Graffoo](https://github.com/jduchateau/OWL2Graffoo) diagrams a single
opened file's own axioms — it won't traverse `owl:imports` even with
`catalog-v001.xml` present. Open `graffoo/<module>_core.ttl` (not the plain
`modules/<module>.ttl`) to get a complete diagram including `00-core.ttl`'s
shared classes. Existing exports: [`graffoo/01-survey_module.png`](graffoo/01-survey_module.png),
[`graffoo/02-agent-role_module.png`](graffoo/02-agent-role_module.png). The other 4
(`03-equipment-and-raw-capture`, `04-observation-and-photo-documentation`,
`05-digitization-process`, `06-dcat-publication`) plus a composed
whole-ontology diagram are not yet exported — manual Protégé/OWL2Graffoo
work, not scriptable.
