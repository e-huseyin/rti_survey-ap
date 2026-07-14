# Vocabulary Mapping

[← Plan 1](README.md)

Each domain concept mapped to candidate vocabularies, prioritising the **CIDOC CRM
family** and the entries in the
[infinity-survey-inventory](https://aschimmenti.codeberg.page/infinity-survey-inventory/).
Per **XD**, each row is a Local Use Case (the CQ / concept) matched to the Generic Use
Case of a Content ODP or vocabulary; per **SAMOD**, reuse is preferred over re-minting.

> **Reuse strategy.** Keep the **CHS-ODP + ArCo backbone** (already in the ontology and
> the [CQs](../../tests/competency-questions/)). **Bridge** it to CIDOC CRM via a separate,
> clearly-labelled alignment module ([Refactor §3](../../docs/wiki/Ontology-Refactor-Checklist.md)),
> and **reuse targeted external vocabularies** for the gaps in
> [Gap Analysis](../../docs/wiki/Gap-Analysis.md). CRM property codes below are
> **candidates — verify against each extension's current spec** before committing.

## Candidate vocabularies from the inventory (shortlist)

| Cluster | Reuse here | Prefix | Namespace |
|---|---|---|---|
| CIDOC CRM | core event/object model & bridge | `crm` | `http://www.cidoc-crm.org/cidoc-crm/` |
| CIDOC CRM | scientific observation & measurement | `crmsci` | `…/extensions/crmsci/` |
| CIDOC CRM | digital provenance (imaging) | `crmdig` | `…/extensions/crmdig/` |
| CIDOC CRM | spatiotemporal / geometry | `crmgeo` | `…/extensions/crmgeo/` |
| CIDOC CRM | archaeology (figures, site) | `crmarchaeo` | `…/extensions/crmarchaeo/` |
| CIDOC CRM | argumentation / belief (quality, interpretation) | `crminf` | `…/extensions/crminf/` |
| Cultural heritage | the chosen application backbone | `arco`, `a-cd`, `a-dd` | `https://w3id.org/arco/ontology/…` |
| Multimedia | photography modelling | `f-entry` | `https://github.com/vedph/f-entry` |
| Multimedia | controlled terms (EXIF, technique, material) | `aat` | `http://vocab.getty.edu/ontology#` |
| Multimedia | iconography subjects | `iconclass` | `http://iconclass.org/` |
| CH (iconology) | visual interpretation | `vir`, `icon` | `http://w3id.org/vir#`, `https://w3id.org/icon/ontology/` |
| Space/time | geometry | `gsp` (GeoSPARQL) | `http://www.opengis.net/ont/geosparql` |
| Space/time | time | `time` (OWL-Time), `ti` (Time-interval ODP) | `http://www.w3.org/2006/time` |
| Provenance | acquisition/processing provenance | `prov`, `pav`, `p-plan` | `http://www.w3.org/ns/prov#`, `http://purl.org/pav/` |
| Metadata | dataset catalogue & identifiers | `dcat`, `dcite`, `dcterms` | `…/ns/dcat`, `http://purl.org/spar/datacite` |
| Rights | PTM / image licence | `cc` (CC-REL), `odrl` | `http://creativecommons.org/ns`, `http://www.w3.org/ns/odrl/2/` |
| Opinions/uncertainty | quality certainty / attribution | `hico`, `orca`, `munc` | `https://marilenadaquino.github.io/hico/`, `http://vocab.deri.ie/orca`, `http://ns.inria.fr/munc/` |
| Upper/ODP | participation, time-indexed situation, isCharacterisedBy | `dul`, `tis`, `icb` | `…/ont/dul/DUL.owl`, `…/timeindexedsituation.owl`, `https://w3id.org/isCharacterisedBy` |

## Concept → vocabulary map

### 1 · Survey activity ([CulturalHeritageSurvey](../../docs/wiki/CulturalHeritageSurvey.md))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| RTI acquisition session | `chs:CulturalHeritageSurvey` | `crm:E7 Activity` / `crmsci:S4 Observation` | bridge `rm:RTISession ⊑ chs:CulturalHeritageSurvey`, align ≈ `crmsci:S4` |
| uses method (RTI) | `chs:usesMethod rm-method:rti` | `crm:P32 used general technique` → `E55 Type` | term in **AAT** (RTI / reflectance transformation imaging) |
| photographer participation | `core:hasAgentRole` → `core:AgentRole` | `crm:P14 carried out by` + `P14.1 in the role of` | keep `core:AgentRole`; bridge to `crm:P14.1`; roles via `pro`/`scoro` |
| start / end time | `tiapit:startTime/endTime` (⚠ not in ontology) | `crm:P4 has time-span` → `E52 Time-Span` | reuse **OWL-Time** `time:hasBeginning/hasEnd` or Time-interval ODP `ti` |
| target figure + site | `chs:isSurveyOf` (was `isSurveyOn`, [Fix A](../../docs/wiki/Validation.md#fix-a--issurveyof-property-name)) | `crmsci:O8 observed` → `crmsci:S15 Observable Entity` | figure & site are `arco:ArchaeologicalProperty` |

### 2 · Equipment & acquisition parameters ([EquipmentConfiguration](../../docs/wiki/EquipmentConfiguration.md), [Measurements](../../docs/wiki/Measurements.md))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| equipment configuration | `chs:EquipmentConfiguration` | `crm:E7`/`crmdig:D7 Digital Machine Event` setup | bridge `rm:EquipmentConfiguration` |
| dome / camera (hardware) | `chs:Hardware` (`rti-dome`, `fujifilm-xs20`) | `crm:P16 used specific object` → `crmdig:D8 Digital Device` | exactly 2 ([Fix G](../../docs/wiki/Validation.md#fix-g--usesequipment-maxcount-should-be-2)) |
| RelightLab (software) | `a-dd:Software` (unused) | `crmdig:D14 Software` | activate via `crmdig:L23 used software or firmware` *(verify code)* |
| EXIF parameter | `a-dd:Measurement` | `crmsci:S21 Measurement` / `crm:E16 Measurement` | `crm:P40 observed dimension` → `crm:E54 Dimension` |
| value + unit | `muapit:value`, `muapit:hasMeasurementUnit` | `crm:P90 has value`, `crm:P91 has unit` → `crm:E58 Measurement Unit` | reconsider `iso-sensitivity`/`f-stop` units ([Measurements](../../docs/wiki/Measurements.md)) |
| parameter type | `a-dd:measurementType` (⚠ `hasMeasurementType` missing in ontology) | `crm:P2 has type` → `crm:E55 Type` | type terms in **AAT** (focal length 300022676, exposure time 300191218) |

### 3 · Observation & photographic outputs ([Observation](../../docs/wiki/Observation.md), [PhotographicDocumentation](../../docs/wiki/PhotographicDocumentation.md))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| LED-position observation | `chs:Observation` (48 per session) | `crmsci:S4 Observation` / `crmdig:D11 Digital Measurement Event` | |
| photograph file | `a-cd:PhotographicDocumentation` | `crmdig:D9 Data Object` / `crmdig:D1 Digital Object` | reuse **f-entry** for photographic detail |
| JPEG ↔ RAF derivation | (two results) | `crmdig:D2 Digitization Process` + `L1 digitized` *(verify)* | RAF→JPEG as `crmdig:L21/L17 derivation` *(verify)* |
| file name / caption / format | `a-cd:digitalFileName`, `a-cd:hasCaption`, `dct:format` | `crm:P1 is identified by`, `crm:P3 has note` | MIME via `dct:format` `sh:in`; preservation via **PREMIS** |
| EXIF CreateDate | `dct:created` (`xsd:dateTime`) | `crm:P4 has time-span` | |

### 4 · Quality evaluation & selection — the refutation use case ([Competency Questions](../../docs/wiki/Competency-Questions.md))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| quality analysis act | *(none — to model)* | **`crmsci:S6 Data Evaluation`** | the headline gap; see [iteration 4](iteration-4-quality-evaluation.md) |
| quality tier (Gold/Silver/Usable/Rejected) | *(free text only)* | `crm:P2 has type` → `crm:E55 Type` (SKOS scheme) | mint `rm-quality:` SKOS concepts |
| "why refuted" justification | *(free text)* | `crminf:I2 Belief` + `crminf:I4 Proposition Set` | attribution via **HiCO** / certainty via **ORCA** / uncertainty via **MUNC** |
| who analysed | photographer only | `crm:P14 carried out by` (analyst role) | add an **analyst** `core:AgentRole` distinct from photographer |
| selected vs refuted dataset | *(implicit)* | `crmsci:O16 assigned` *(verify)* | drives the [Dataset Catalogue](../../docs/wiki/Dataset-Catalogue.md) tiers |

### 5 · Figure, site & geometry ([ArchaeologicalProperty](../../docs/wiki/ArchaeologicalProperty.md))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| engraved figure | `arco:ArchaeologicalProperty` (`F01`–`F11`) | `crm:E25 Human-Made Feature` / `crmsci:S20 Physical Feature` | rock-art petroglyph |
| site | `arco:ArchaeologicalProperty` (`rupe-magna`) | `crm:E27 Site` | also consider `cis:ArchaeologicalPark` (open Q) |
| figure ⊑ site partonomy | `arco:isPartOf` (exactly 1) | `crm:P89 falls within` / `crm:P46 forms part of` | |
| geometry (WKT) | `geosparql:hasGeometry`/`asWKT` (⚠ `Geometry` missing in ontology) | `crmgeo:SP5 Geometric Place Expression` | **add GeoSPARQL** to ontology ([Gap Analysis](../../docs/wiki/Gap-Analysis.md)) |
| lat/long/alt | `geo:lat/long/alt` (`xsd:decimal`) | `crmgeo` `Q9 expressed in terms of` *(verify)* | |

### 6 · Dataset publication & rights ([Dataset](../../docs/wiki/Dataset.md), [Distribution](../../docs/wiki/Distribution.md), [DatasetSeries](../../docs/wiki/DatasetSeries.md))

| Concept | Current | Reuse | Notes |
|---|---|---|---|
| dataset (per session) | `dcat:Dataset` | **DCAT** (keep) | ≥2 distributions |
| dataset series (per figure) | `dcat:DatasetSeries` (`F01`–`F11`) | **DCAT** | [validator CBD issue](../../docs/wiki/Validation.md#shape-issue--datasetseries-seriesmember) |
| distribution (JPG/RAW/PTM) | `dcat:Distribution` | **DCAT** + `dcat:mediaType` (⚠ add to ontology) | `schema:width/height`, `prov:wasGeneratedBy` (⚠ add) |
| identifier (`RTI-09`, `F01`) | `dct:identifier` | **DataCite** `dcite:` | keep `sh:pattern` |
| creator / licence | `dct:creator`, `dct:license` (hard-coded) | **CC-REL** / **ODRL**; PROV for creator | move out of `owl:hasValue` ([Refactor §5](../../docs/wiki/Ontology-Refactor-Checklist.md)) |
| PTM output provenance | *(none)* | **PROV-O** `prov:wasGeneratedBy` + **PAV** | links PTM distribution to its digitisation process |

### 7 · Interpretation & iconography (pending — [hasInterpretation](../../docs/wiki/Validation.md#pending--hasinterpretation))

| Concept | Current | CIDOC CRM | Other / notes |
|---|---|---|---|
| interpretation of a figure | `chs:Interpretation` (no data yet) | `crmsci:S5 Inference Making` → `crminf:I4 Proposition Set` | manual authoring required |
| iconographic subject | *(none)* | `crm:P138 represents` | **ICONCLASS** notation; **VIR** / **ICON** for iconology |
| claim / belief | `chs:Claim` | `crminf:I2 Belief` / `crm:I1 Argument` | attribution via **HiCO** |
| "documents" link | *(none)* | `crm:P70 documents` / `crm:P67 refers to` | from arXiv 2505.13276 notes ([CQ page](../../docs/wiki/Competency-Questions.md)) |

## Alignment module (kept separate)

Per [Refactor §3](../../docs/wiki/Ontology-Refactor-Checklist.md), all CRM/external
bridges live in a dedicated `rupemagna-rti-alignment.ttl`, **not** in the core
ontology. Examples:

```turtle
rm:RTISession            rdfs:subClassOf chs:CulturalHeritageSurvey ;
                         owl:equivalentClass crmsci:S4_Observation .   # verify direction
rm:PhotographFile        rdfs:subClassOf a-cd:PhotographicDocumentation , crmdig:D9_Data_Object .
arco:ArchaeologicalProperty rdfs:subClassOf chs:CulturalProperty , chs:FeatureOfInterest .
```

> The validator must **load this alignment module** so subclass chains are visible —
> the current `ClassConstraint` false positives ([Fix A/G](../../docs/wiki/Validation.md)) and
> the [DatasetSeries CBD issue](../../docs/wiki/Validation.md#shape-issue--datasetseries-seriesmember)
> stem from validating without it.

## Open mapping questions (decide with the DE)

- `crmsci:S4 Observation` vs `crm:E7 Activity` for the survey — equivalence or
  sub-class? Affects CQ direction.
- Is the PTM processing a **digitisation** (`crmdig:D2`) or an **interpretation**
  (`crmsci:S5`)? (See [Meeting](../../docs/wiki/Meeting-2026-06-08.md).)
- Should `rupe-magna` be `crm:E27 Site` **and** `cis:ArchaeologicalPark`?
- Keep `muapit` units or move measurement units to CRM `E58` + AAT?
