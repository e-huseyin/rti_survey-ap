# Ontology Annotation Resolutions

[← Plan 1](README.md)

Every inline annotation left in
[`src/ontology/rupemagna-rti-ontology.owl`](../../src/ontology/rupemagna-rti-ontology.owl)
(`TOCHECK`, `TO CHECK`, `REPLACE BY`, `ADDED`, `not sure`, `Strange`, `seems ok`,
`TO MOVE IN SHACL`, `TO THE DATA?`, …), with a concrete resolution and a link to the
relevant [backlog](correction-backlog.md) item, [iteration](README.md#the-iteration-roadmap),
and [vocabulary mapping](vocabulary-mapping.md).

Line numbers refer to the file as read on 2026-06-10.

## ⛔ First: two blocking structural bugs (the file does not parse)

These were surfaced while reading the annotations and **must be fixed before anything
else** — currently the ontology is not well-formed XML, so no reasoner, validator, or
`owl:imports` consumer can load it.

| # | Bug | Evidence | Resolution |
|---|---|---|---|
| **S1** | `skos:` prefix used but **never declared** in the root element. | `xml.dom` fails: *unbound prefix, line 148*; `skos:exactMatch/closeMatch/notation` used at lines 103–105, 120–122, 148, 154, … but no `xmlns:skos` in lines 2–21. | Add `xmlns:skos="http://www.w3.org/2004/02/skos/core#"` to `<rdf:RDF …>`. |
| **S2** | **6 `owl:ObjectProperty` elements opened but never closed.** | 27 `<owl:ObjectProperty rdf:about>` opens − 3 self-closed = 24 needing a close, but only **18** `</owl:ObjectProperty>`. The 6 stubs are `hasSurvey` (247), `isSurveyOn` (251), `usesEquipmentConfiguration` (255), `usesEquipment` (260), `hasObservationCollection` (264), `hasMember` (269). | Close each one. These are exactly the "specialize it" stubs (§5 below) — closing them is done **as part of** the specialization fix: either self-close (`/>`) if only referenced, or give each a body + `</owl:ObjectProperty>`. |

→ New backlog items **S1, S2** (P0). Until they are fixed every "model test" in
[methodology](methodology.md#the-three-tests-the-gate-for-every-milestone) fails at
parse time.

---

## Resolution map (by theme)

### 1 · Imports — *"WE may keep it" / "We may delete it"* (lines 60, 63)

| Annotation | On | Resolution | Ref |
|---|---|---|---|
| `TOCHECK: WE may keep it` | `owl:imports` CHS-ODP (`culturalheritagesurvey.owl`) | **Keep.** It is the backbone ODP and the CQ vocabulary. | [vocab map](vocabulary-mapping.md) |
| `TOCHECK: We may delete it` | `owl:imports` ArCo root (`…/arco/`) | **Slim it.** Do **not** import the whole ArCo network closure (heavy, pulls thousands of axioms and risks OWL-Full). Import **only** the modules actually profiled — `context-description`, `denotative-description`, `core` (already imported on lines 65–67) — and **drop the `arco/` root import**. For an application profile, prefer referencing terms over importing full ontologies. | A7, [Refactor §1](../../docs/wiki/Ontology-Refactor-Checklist.md) |

> Resolves the wiki's open question *"Do we have to declare all the imports?"*
> ([Meeting](../../docs/wiki/Meeting-2026-06-08.md)). Rule of thumb: import the ODP +
> the minimal module set; keep CRM/alignment in the separate alignment file.

### 2 · Authorship — *"WE HAVE TO ADD ALL THE MEMBERS WHO HELPS US"* (line 80)

Two `dct:creator` ORCIDs are present (`…0918`, `…9037`). **Resolution:** list every
contributor. Model each as a `foaf:Person` / `core:Agent` individual with its ORCID via
`schema:identifier`, and assert `dct:creator` (principal authors) vs `dct:contributor`
(helpers) at the **ontology-header / instance level** — not as a class restriction.
Ref: **A5**, and resolves [Gap Analysis](../../docs/wiki/Gap-Analysis.md) "add all members".

### 3 · OWL 2 DL punning — *"seems ok" / "ADDED" / "not sure" / "Strange" / "TOCHECK"* (lines 114, 119, 123, 125, 399)

These annotations cluster on Dublin Core / schema.org properties that are declared
**twice** — as an `owl:AnnotationProperty` *and* as an object/datatype property. In OWL 2
DL an IRI **must not** be both an annotation property and an object/data property, so
each of these is a **DL violation**, not "ok".

| IRI | AnnotationProperty | Also typed | Verdict | Resolution |
|---|---|---|---|---|
| `dct:creator` | line 115 | ObjectProperty (336) + `rdfs:range foaf:Person` (337) | ❌ punned + patched | keep **one** type; for IRI values use ObjectProperty, **drop** the AnnotationProperty decl and the added `rdfs:range`. |
| `dct:created` | 117 | DatatypeProperty (439) | ❌ punned | keep DatatypeProperty; drop AnnotationProperty. Fix the header `xsd:date` vs range `xsd:dateTime` clash (**A3**). |
| `dct:identifier` | 118 | DatatypeProperty (452) | ❌ punned | keep DatatypeProperty; drop AnnotationProperty. |
| `dct:format` *("not sure")* | 124 | DatatypeProperty (457) | ❌ punned | MIME literal → keep DatatypeProperty; drop AnnotationProperty. |
| `dct:issued` *("Strange")* | 126 | DatatypeProperty (446) | ❌ punned | keep DatatypeProperty (`xsd:date`); drop AnnotationProperty. |
| `dct:license` | 116 | ObjectProperty (343) | ❌ punned | IRI value → keep ObjectProperty; drop AnnotationProperty. |
| `schema:identifier` *("TOCHECK", 399)* | 131 | ObjectProperty (401) | ❌ punned | ORCID IRI → keep ObjectProperty; drop AnnotationProperty. |
| `dct:title`, `dct:description` | 112, 113 | — | ✅ ok | annotation-only is correct. |

**"ADDED" (line 119–122):** the three SKOS properties (`exactMatch`, `closeMatch`,
`notation`) are declared **twice** — lines 103–105 **and** 120–122. Keep **one** block;
delete the duplicate. (They are correctly annotation properties.) Also blocked by **S1**
(prefix must be declared). Ref: **A2** ([Refactor §2](../../docs/wiki/Ontology-Refactor-Checklist.md)).

> **General rule (A2):** stop re-typing imported DC/schema properties and stop adding
> `rdfs:domain`/`rdfs:range` to them. After fixing, **run a DL reasoner** (A4) to confirm
> OWL 2 DL.

### 4 · Property specialization — *"TOCHECK: specialize it"* (lines 248, 252, 257, 261, 265, 270)

On the six core CHS object properties `hasSurvey`, `isSurveyOn`,
`usesEquipmentConfiguration`, `usesEquipment`, `hasObservationCollection`, `hasMember`
(these are also the **S2** unclosed stubs).

**Resolution:** instead of re-declaring (and silently patching) the imported `chs:`
properties, **mint local sub-properties** in `rm:` and specialise them with the local
domain/range, per SAMOD/XD specialization and [A1](correction-backlog.md):

```xml
<owl:ObjectProperty rdf:about="https://w3id.org/rupemagna/ontology/usesEquipmentConfiguration">
    <rdfs:subPropertyOf rdf:resource="http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#usesEquipmentConfiguration"/>
    <rdfs:domain rdf:resource="https://w3id.org/rupemagna/ontology/RTISession"/>
    <rdfs:range  rdf:resource="http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration"/>
</owl:ObjectProperty>
```

Special case **`isSurveyOn`** (line 251): the correct CHS property is **`isSurveyOf`**
([Fix A](../../docs/wiki/Validation.md#fix-a--issurveyof-property-name)) — specialise
`rm:isSurveyOf ⊑ chs:isSurveyOf`, **not** `isSurveyOn`. Ref: **B5**, iteration
[1](iteration-1-rti-survey.md).

### 5 · "REPLACE BY" — measurement object properties (lines 312, 320, 328)

| Line | On | Note says | Resolution |
|---|---|---|---|
| 312 | `a-dd:hasMeasurement` | replace by the `a-dd` IRI | Already the official `a-dd:hasMeasurement` IRI ✅ — but **drop the added `rdfs:domain`/`rdfs:range`** (patches imported property, A2) or move to a local sub-property. |
| 320 | `a-dd:measurementType` | replace by the `a-dd` IRI | Already official ✅ — same A2 treatment; this also resolves the [Gap Analysis](../../docs/wiki/Gap-Analysis.md) "`hasMeasurementType` missing" / UpperCase question: the property is `measurementType` (lower-case, verb-style), keep it. Ref **B2**. |
| 328 | `muapit:hasMeasurementUnit` | "REPLACE BY …/**measurementType**" | ⚠️ **copy-paste error in the comment** — the suggested target is the wrong IRI. `hasMeasurementUnit` is correctly the `muapit` property; **do not** replace it with `measurementType`. Keep as-is (minus domain/range patching). |

Ref: **B2**, iteration [2](remaining-iterations.md#iteration-2--equipment--acquisition-parameters--m2).

### 6 · Measurement vocab mappings — *"maybe we can find better one" / "not sure of it"* (lines 173, 193, 201)

| Line | Item | Annotation | Resolution |
|---|---|---|---|
| 173 | `file-size` `skos:exactMatch` Getty AAT `300265863` | "maybe better one" | AAT 300265863 is coarse for "file size". **Downgrade to `skos:closeMatch`** and prefer a precise size term — `schema:contentSize` (already noted) or QUDT byte units; keep AAT only as a broad subject match. |
| 193 | `unit:iso-sensitivity` `closeMatch` `qudt:UNITLESS` | "not sure" | ISO is dimensionless; `closeMatch qudt:UNITLESS` is defensible. **Decision (B7/E4):** either keep as a dimensionless unit, or drop the unit and treat ISO as a typed value with no unit. Recommend **keep with `closeMatch`** (not `exactMatch`). |
| 201 | `unit:f-stop` `closeMatch` `qudt:UNITLESS` | "not sure" | Same as ISO — f-stop is a dimensionless ratio. Keep `closeMatch`, or drop the unit (B7). |

These resolve the *"delete it?"* questions on [Measurements](../../docs/wiki/Measurements.md).
Decision **E4** (keep `muapit` units vs move to CRM `E58` + AAT) is taken in iteration 2.
Ref: **B7**.

### 7 · "TO MOVE IN SHACL" — OWL cardinality restrictions (lines 512, 519, 528, 537, 546, 561, 570, 591, 606, 615, 650, 677, 727, 736)

Every `owl:qualifiedCardinality` / `owl:minQualifiedCardinality` / `owl:minCardinality`
restriction tagged "TO MOVE IN SHACL" is **backlog A6**: remove from OWL, express as
SHACL. Mapping to the shape that replaces each:

| OWL restriction (class) | Cardinality | → SHACL shape | Iteration |
|---|---|---|---|
| `CulturalHeritageSurvey` · `usesEquipmentConfiguration` (514–522) | exactly 1 | `RTISessionShape` | [1](iteration-1-rti-survey.md) |
| `CulturalHeritageSurvey` · `hasObservationCollection` (524–532) | exactly 1 | `RTISessionShape` | 1 |
| `CulturalHeritageSurvey` · `isSurveyOn` (533–541) | min 2 | `RTISessionShape` (as `isSurveyOf`) | 1 |
| `CulturalHeritageSurvey` · `hasAgentRole` (542–550) | exactly 1 | `RTISessionShape` | 1 |
| `EquipmentConfiguration` · `usesEquipment` (557–565) | exactly 2 | `EquipmentConfigurationShape` (Fix G → maxCount 2) | 2 |
| `EquipmentConfiguration` · `hasMeasurementCollection` (566–574) | exactly 1 | `EquipmentConfigurationShape` | 2 |
| `ObservationCollection` · `hasMember` (587–595) | exactly 48 | `ObservationCollectionShape` | 3 |
| `Observation` · `hasFeatureOfInterest` (602–610) | exactly 1 | `ObservationShape` | 3 |
| `Observation` · `hasResult` (611–619) | exactly 2 | `ObservationShape` | 3 |
| `PhotographicDocumentation` · `isPartOf` (646–654) | exactly 1 | `PhotoShape` | 3 |
| `Dataset` · `distribution` (673–680) | min 2 | `DatasetShape` | 6 |
| `Measurement` · `measurementType` (723–731) | exactly 1 | `MeasurementShape` | 2 |
| `Measurement` · `hasMeasurementUnit` (732–740) | exactly 1 | `MeasurementShape` | 2 |

After moving, **delete the OWL restrictions** so the TBox carries only inference-relevant
axioms ([Refactor §4](../../docs/wiki/Ontology-Refactor-Checklist.md)).

### 8 · "TO THE DATA?" + hard-coded `owl:hasValue` (lines 631, 636–644, 663–671, 699–704)

`a-cd:PhotographicDocumentation` (631 *"TO THE DATA?"*) and friends carry `owl:hasValue`
restrictions hard-coding **data** into the schema:

| Class | Restriction | Resolution |
|---|---|---|
| `PhotographicDocumentation` (636–644) | `dct:creator` = `huseyin-erdogan`; `dct:rights` = CC-BY | move to **instance level** / assert via SHACL `sh:hasValue`. |
| `Dataset` (663–671) | `dct:creator` = `huseyin-erdogan`; `dct:license` = CC-BY | same. |
| `AgentRole` (699–704) | `roapit:isRoleOf` = `huseyin-erdogan` | same — and note the [RTI-24 data defect](../../docs/wiki/Validation.md#agentrole--1-37-triples) (**D4**) violates this fixed value. |

**Resolution:** yes — *"to the data"*. Remove the `owl:hasValue` restrictions; assert
creator/licence/role-holder on the individuals (or enforce with SHACL `sh:hasValue`).
Ref: **A5** ([Refactor §5](../../docs/wiki/Ontology-Refactor-Checklist.md)), iterations 1 & 6.

---

## Summary — annotation → action

| Annotation(s) | Action | Backlog | Iteration |
|---|---|---|---|
| *(structural)* unbound `skos:` | declare `xmlns:skos` | **S1** | 0 (pre-flight) |
| *(structural)* 6 unclosed properties | close / specialise | **S2** | 0 / 1 |
| imports "keep / delete" | keep CHS, drop ArCo root, slim modules | A7 | every |
| "add all members" | all contributors at header/instance level | A5 | 1 |
| "seems ok / ADDED / not sure / Strange / TOCHECK" (punning) | one type per IRI; stop re-typing DC/schema; dedupe SKOS | A2, A3 | every |
| "specialize it" ×6 | local `rm:` sub-properties; `isSurveyOf` not `isSurveyOn` | A1, B5 | 1 |
| "REPLACE BY" ×3 | official IRIs (done); drop patched domain/range; fix muapit copy-paste | A2, B2 | 2 |
| "better one / not sure of it" (units) | `closeMatch` not `exactMatch`; decide unit retention | B7, E4 | 2 |
| "TO MOVE IN SHACL" ×13 | move cardinalities to SHACL, delete OWL restrictions | A6 | 1,2,3,6 |
| "TO THE DATA?" + `owl:hasValue` | move hard-coded data to instances/SHACL | A5 | 1,6 |

> These rows are folded into [correction-backlog.md](correction-backlog.md) as items
> **S1, S2** (new, P0) plus the existing A/B references. The structural fixes **S1–S2**
> are a pre-flight step (iteration 0) gating every model test.
