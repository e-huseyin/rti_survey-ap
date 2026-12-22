# Changelog — iter11 → iter12 (P5: the field register)

Comparing `iterations/iter11` (ontology 1.7, KG 22/07/2026) with `iterations/iter12`
(ontology 1.8, KG 21/12/2026). Validation numbers below use one method for both: the
full validation described in `ITERATION.md`, with iter11's shapes and iter12's shapes run
on the iter12 KG.

## 1. Ontology (1.7 → 1.8, additive)

- `chs:Claim` and the CHS-ODP interpretation links `chs:hasInterpretation` /
  `chs:isInterpretationOf`, `chs:basedOn` / `chs:isBasisFor`, `chs:supports` /
  `chs:isSupportedBy` — the original pattern terms, same IRIs.
- `crm:P127_has_broader_term` and its inverse.
- Three `crm:E55_Type` vocabularies, each value under its group by P127, with
  definitions: `focus-mode` (MF, AF-S, AF-C), `interpretation-type`
  (`quality-assessment`), `quality-tier` (Gold, Silver, Usable, Rejected). Moved here
  from semRTI's `shared.ttl`, where they were declared temporarily.
- `chs:Interpretation` added to the profiled domain of `dct:description`.
- Modules: `01-survey.ttl` (interpretation layer, and the missing stub
  `crmsci:S6_Data_Evaluation`, superclass of `chs:Interpretation`), `00-core.ttl`
  (P127, the types, the 1.8 header); global file rebuilt with `build_global.py`.

## 2. Shapes

- Manual:
  - `CulturalHeritageSurveyShape`: at most one observation collection, and exactly one
    unless the survey's claim is Rejected; exactly one quality assessment.
  - `CulturalHeritageProjectShape`: `sh:maxCount 24` removed ("TODO 24 surveys").
  - `EquipmentConfigurationShape`: exactly one focus mode (a type, not a fifth
    measurement — still four measurements).
  - New `InterpretationShape` and `ClaimShape`.
- Automatic: regenerated as `shapes-export-2026-12-22.ttl` — 47 node shapes (42 in
  iter11): `chs:Claim`, `chs:Interpretation`, `crm:E55_Type`, and copies of the two new
  manual shapes.

## 3. Competency questions (28 → 33)

- `cq-chsodp6`: rewritten, covered since 1.8; it counts each interpretation's
  observations through its collection.
- New Group H with the expected answer in each header: H1 quality tier per survey, H2
  rejected surveys and their parameters, H3 tier × focus mode, H4 Gold/Silver surveys
  per figure, H5 observations behind each assessment.

## 4. Knowledge graph (22/07/2026 → 21/12/2026)

- 146,566 → 151,200 triples. Includes semRTI P1 (per-frame IRIs with the session:
  1,137 → 1,149 observations), P4 (real acquisition dates, publication data) and P5
  (40 surveys instead of 24; 40 interpretations and 40 claims; the focus mode). Details
  in semRTI's CHANGELOG.

## 5. Validation (iter11 shapes → iter12 shapes, same KG, same method)

- SHACL 35/54 → 44/61. `CulturalHeritageSurveyShape` 56 → 40 violations (the 16 of P5
  gone; the 40 left are P2); `CulturalHeritageProjectShape` 1 → 0; the 7 new shapes
  pass. The 17 failing shapes all come from other problems: P2, P3, P4, P9, P10, P12,
  P17 (see the SHACL report). The new rules were checked to fire: removing a Gold
  survey's collection, its focus mode and its claim's tier gives one violation each.
- CQs 27/28 → 32/33; chsodp6 now answers (40 rows); H1–H5 match their expected answers.
- Ontology analysis: 75 → 77 classes, 92 → 100 properties; 0 undeclared classes; 4
  undeclared properties, all from P4.
- `validation/xdigcheck_dashboard.json` (new): the status of every CQ and every shape from
  this full validation, keyed by CQ id and shape IRI, so the ap-viewer shows a status per
  question and per shape. The SHACL report lists the shapes one by one in the portal's format.

## 6. Still open

- P4: declare `dcat:landingPage`, `dcat:downloadURL`, `dcat:accessURL`,
  `dct:isReferencedBy` in the profile; `DatasetShape` (4 distributions) and
  `DistributionShape` (the zips).
- semRTI: reason with ontology 1.8 and drop section 5 of `shared.ttl`, now declared here.
- The other problems of the report (P2, P3, P9, P10, P12, P17).
