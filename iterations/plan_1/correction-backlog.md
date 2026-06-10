# Correction Backlog

[← Plan 1](README.md)

Every defect from the wiki, turned into a backlog item, prioritised and assigned to a
SAMOD iteration. Sources: [Gap Analysis](../../docs/wiki/Gap-Analysis.md),
[Validation](../../docs/wiki/Validation.md),
[Ontology Refactor Checklist](../../docs/wiki/Ontology-Refactor-Checklist.md).

Severity: **P0** blocks OWL 2 DL / validation · **P1** correctness gap · **P2** modelling
improvement.

> Items **S1–S2** below come from
> [ontology-annotations-resolutions.md](ontology-annotations-resolutions.md) and are a
> **pre-flight iteration 0** — the file does not currently parse, so they gate every
> model test.

## S · Structural / well-formedness (iteration 0 — do first)

| # | Item | Sev | Source | Iteration |
|---|---|---|---|---|
| S1 | Declare `xmlns:skos` in the root element — `skos:*` is used but undeclared (unbound prefix, parse fails at line 148). | P0 | annotations §S1 | 0 |
| S2 | Close the 6 opened-but-unclosed `owl:ObjectProperty` stubs (`hasSurvey`, `isSurveyOn`, `usesEquipmentConfiguration`, `usesEquipment`, `hasObservationCollection`, `hasMember`) — fold into the §4 "specialize it" fix. | P0 | annotations §S2 | 0 / 1 |

## A · Cross-cutting (do as the XD *refactor* step of each merge)

| # | Item | Sev | Source | Iteration |
|---|---|---|---|---|
| A1 | Mint local `rm:` classes; subclass the external classes; move all restrictions onto them; stop patching `dcat:Dataset`, `foaf:Person`, CRM `E*`. | P0 | Refactor §1 | every (refactor step) |
| A2 | Remove `rdfs:domain`/`rdfs:range` added to `dct:creator/created/isPartOf/spatial`; give each DC IRI **one** type (not annotation **and** object/data). | P0 | Refactor §2 | every |
| A3 | Fix the `dct:created` `xsd:date` (header) vs `xsd:dateTime` (range) conflict. | P0 | Refactor §2 | 1, 3 |
| A4 | Run a DL reasoner after each merge; confirm **OWL 2 DL**. | P0 | Refactor §2, §6 | every (model test) |
| A5 | Move `owl:hasValue` hard-coded `huseyin-erdogan` + CC-BY licence to **instance level** / header metadata. | P0 | Refactor §5 | 1, 6 |
| A6 | Move completeness/cardinality rules (48 obs, 2 results, ≥2 dist.) **OWL → SHACL**. | P1 | Refactor §4 | 3, 6 |
| A7 | Isolate CRM/alignment axioms in `rupemagna-rti-alignment.ttl`; load it in the validator. | P1 | Refactor §3, [vocab map](vocabulary-mapping.md#alignment-module-kept-separate) | every |

## B · Missing classes / properties (add to ontology)

| # | Item | Sev | Source | Iteration |
|---|---|---|---|---|
| B1 | Add `geosparql:Geometry` + `geosparql:asWKT`/`hasGeometry`. | P1 | Gap Analysis | 5 |
| B2 | Declare `a-dd:hasMeasurementType` on `a-dd:Measurement`; decide UpperCase typing. | P1 | Gap Analysis | 2 |
| B3 | Add `dcat:mediaType`, `prov:wasGeneratedBy`, `schema:width`/`schema:height` to distributions. | P1 | Gap Analysis | 6 |
| B4 | Define `tiapit:startTime`/`endTime` (or OWL-Time equivalents) in the ontology. | P1 | Gap Analysis | 1 |
| B5 | Declare `chs:isSurveyOf` (correct property; `isSurveyOn` was wrong). | P1 | Fix A | 1 |
| B6 | Provide `chs:Method` individual `rm-method:rti` + `chs:Interpretation` scaffolding. | P2 | Fix B / pending | 1, 7 |
| B7 | Reconsider/delete `rm-unit:iso-sensitivity` and `rm-unit:f-stop`; clarify ISO ↔ EXIF `SpectralSensitivity`. | P2 | [Measurements](../../docs/wiki/Measurements.md) | 2 |

## C · SHACL shape fixes

| # | Item | Sev | Source | Iteration |
|---|---|---|---|---|
| C1 | `usesEquipment` `sh:maxCount` 1 → **2** (KG is correct). | P1 | Fix G | 2 |
| C2 | Validate against the **full KG**, not CBD-only, so `rdf:type` of referenced nodes resolves (fixes 7 `DatasetSeries` false positives). | P1 | DatasetSeries issue | 6 |
| C3 | Add inverse assertions that were patched in the pipeline to the **model**: `isEquipmentConfigurationOf` (Fix C), `isMemberOf` (Fix E), `usesMethod` on obs (Fix F). | P2 | Fixes C/E/F | 2, 3 |

## D · Data gaps (data entry, not modelling — track but don't block milestones)

| # | Item | Sev | Source | Iteration |
|---|---|---|---|---|
| D1 | `RTI-07` / `DSCF6443` missing 2nd typed `PhotographicDocumentation` result + 2nd distribution. | P1 | pending | 3, 6 |
| D2 | `RTI-40` `ObservationCollection` has < 48 members (incomplete session). | P1 | pending | 3 |
| D3 | `RTI-38-aperture` measurement missing `measurementType` + unit. | P1 | Measurement viol. | 2 |
| D4 | `RTI-24-photographer` `isRoleOf` ≠ `huseyin-erdogan`. | P1 | AgentRole viol. | 1 |
| D5 | No `hasInterpretation` data for any of the 24 surveys (manual authoring). | P2 | pending | 7 |

## E · Open definitional questions (resolve with DE before the relevant iteration)

| # | Question | Iteration |
|---|---|---|
| E1 | Precise definition of a **Survey** (`crmsci:S4` vs `crm:E7`?). | 1 |
| E2 | Is PTM processing a **digitisation** or an **interpretation**? | 3 / 7 |
| E3 | Should `rupe-magna` be a `cis:ArchaeologicalPark`? | 5 |
| E4 | Keep `muapit` units or move to CRM `E58` + AAT? | 2 |
| E5 | A distinct **analyst** role for the quality-evaluation use case? | 4 |

## Coverage check (backlog → iterations)

| Iteration | Backlog items addressed |
|---|---|
| 0 — Structural pre-flight | S1, S2 (make the file parse + close stubs) |
| 1 — RTI Survey | A1–A5, A7, B4, B5, B6, D4, E1 |
| 2 — Equipment & Parameters | A1, A7, B2, B7, C1, C3, D3, E4 |
| 3 — Observation & Outputs | A3, A6, C3, D1, D2, E2 |
| 4 — Quality Evaluation | A1, A7, E5 (new modelet — `crmsci:S6`/`crminf`) |
| 5 — Figure, Site & Geometry | B1, E3 |
| 6 — Dataset & Rights | A5, A6, B3, C2, D1 |
| 7 — Interpretation | B6, D5, E2 |

Every wiki defect maps to at least one iteration. Items A1–A7 recur as the **refactor
step** of each merge (SAMOD step 3).
