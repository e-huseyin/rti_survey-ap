# SHACL Validation Report

**Run at:** 22/12/2026  
**Method:** full validation — pyshacl 0.40.2 (rdflib 7.6.0); data graph = the KG + the 1.8 global ontology; every shape, no sampling; the manual shapes and the automatic export validated as two sets, like the X-DigCheck portal lists them. This is not the portal's sampled run (50 triples per class, see P8): compare with iter11's shapes validated the same way on the same KG (35/54).

## Summary

| | Count |
|---|---|
| Total shapes | 61 |
| ✅ Passing | 44 |
| ❌ Failing | 17 |
| — of the passing, no data | 0 |
| iter11 shapes, same KG, same method | 35/54 |

## What iter12 changed (P5)

- `CulturalHeritageSurveyShape` (manual + its copy): the 16 surveys without photos no longer fail; a survey needs a collection unless its claim is Rejected (56 → 40 violations, the 40 left are P2).
- `CulturalHeritageProjectShape` (manual + its copy): `sh:maxCount 24` removed — 1 → 0 violations, now passing.
- `EquipmentConfigurationShape`: exactly one focus mode (a crm:E55_Type) — passing for all 40.
- New: `InterpretationShape`, `ClaimShape` (manual, + copies) and the automatic `chs:Claim`, `chs:Interpretation`, `crm:E55_Type` shapes — all passing.
- Checked that the new rules catch errors: removing the collection of a Gold survey, its focus mode and its claim's tier gives one violation each.

## Failing shapes — all from other problems of the 3DARCHEO report

| Shape | Set | Violations | Focus nodes | Main constraints | Cause |
|---|---|---|---|---|---|
| PhotographicDocumentation | automatic | 4116 | 2058 | digitalFileName · ClassConstraintComponent (2058); hasCaption · ClassConstraintComponent (2058) | P9 (acd:digitalFileName / acd:hasCaption declared as object properties) |
| Observation | manual | 240 | 240 | hasResult · QualifiedMinCountConstraintComponent (240) | P3 (5 JPEG-only sessions: no RAF result) |
| Observation | automatic (copy of manual) | 240 | 240 | hasResult · QualifiedMinCountConstraintComponent (240) | P3 (5 JPEG-only sessions: no RAF result) |
| Distribution | manual | 96 | 48 | node · OrConstraintComponent (48); numberOfItems · MinCountConstraintComponent (48) | P10 + P4 (no schema:numberOfItems on PTM and zip) |
| Distribution | automatic (copy of manual) | 96 | 48 | numberOfItems · MinCountConstraintComponent (48); node · OrConstraintComponent (48) | P10 + P4 (no schema:numberOfItems on PTM and zip) |
| Distribution | automatic | 72 | 72 | mediaType · ClassConstraintComponent (48); spatial · ClassConstraintComponent (24) | P9 (dcat:mediaType range) · P2 (dct:spatial) |
| Dataset | manual | 43 | 24 | spatial · ClassConstraintComponent (24); distribution · MaxCountConstraintComponent (19) | P2 (dct:spatial) + P4 (4 distributions, max 3) |
| Dataset | automatic (copy of manual) | 43 | 24 | spatial · ClassConstraintComponent (24); distribution · MaxCountConstraintComponent (19) | P2 (dct:spatial) + P4 (4 distributions, max 3) |
| CulturalHeritageSurvey | manual | 40 | 40 | isSurveyOn · ClassConstraintComponent (40) | P2 (owl:sameAs to a Wikidata page: isSurveyOn) |
| CulturalHeritageSurvey | automatic | 40 | 40 | isSurveyOn · ClassConstraintComponent (40) | P2 (owl:sameAs to a Wikidata page: isSurveyOn) |
| CulturalHeritageSurvey | automatic (copy of manual) | 40 | 40 | isSurveyOn · ClassConstraintComponent (40) | P2 (owl:sameAs to a Wikidata page: isSurveyOn) |
| Dataset | automatic | 24 | 24 | spatial · ClassConstraintComponent (24) | P2 (dct:spatial) |
| ArchaeologicalProperty | automatic | 11 | 11 | isPartOf · ClassConstraintComponent (11) | P2 (owl:sameAs to a Wikidata page) |
| ObservationCollection | manual | 3 | 3 | hasMember · QualifiedMinCountConstraintComponent (3) | P12 (RTI-18, RTI-26, RTI-40 have 47 frames) |
| ObservationCollection | automatic (copy of manual) | 3 | 3 | hasMember · QualifiedMinCountConstraintComponent (3) | P12 (RTI-18, RTI-26, RTI-40 have 47 frames) |
| Measurement | manual | 1 | 1 | value · MaxCountConstraintComponent (1) | P17 (RTI-26 has two focal lengths) |
| Measurement | automatic (copy of manual) | 1 | 1 | value · MaxCountConstraintComponent (1) | P17 (RTI-26 has two focal lengths) |

## Passing shapes

| Shape | Set | Target instances |
|---|---|---|
| AgentRole | automatic | 80 |
| AgentRole | automatic (copy of manual) | 80 |
| ArchaeologicalPark | automatic | 1 |
| Claim | automatic | 40 |
| Claim | automatic (copy of manual) | 40 |
| CulturalHeritageProject | automatic | 1 |
| CulturalHeritageProject | automatic (copy of manual) | 1 |
| D10_Software_Execution | automatic | 48 |
| D2_Digitization_Process | automatic | 40 |
| D9_Data_Object | automatic | 2154 |
| DatasetSeries | automatic (copy of manual) | 11 |
| DatasetSeries | automatic | 11 |
| E55_Type | automatic | 13 |
| E7_Activity | automatic | 1277 |
| Equipment | automatic | 4 |
| EquipmentConfiguration | automatic | 40 |
| EquipmentConfiguration | automatic (copy of manual) | 40 |
| Geometry | automatic | 1 |
| Hardware | automatic | 2 |
| Interpretation | automatic (copy of manual) | 40 |
| Interpretation | automatic | 40 |
| Measurement | automatic | 5594 |
| MeasurementCollection | automatic | 2123 |
| Observation | automatic | 1149 |
| ObservationCollection | automatic | 24 |
| Person | automatic | 1 |
| PhotographicDocumentation | automatic (copy of manual) | 2058 |
| RTIFitting | automatic | 24 |
| RTIMethod | automatic | 1 |
| RTIModel | automatic | 24 |
| Result | automatic | 2082 |
| RockArtFigure | automatic | 11 |
| RockArtFigure | automatic (copy of manual) | 11 |
| RockArtSite | automatic | 1 |
| Software | automatic | 2 |
| TimeInterval | automatic | 41 |
| AgentRole | manual | 80 |
| Claim | manual | 40 |
| CulturalHeritageProject | manual | 1 |
| DatasetSeries | manual | 11 |
| EquipmentConfiguration | manual | 40 |
| Interpretation | manual | 40 |
| PhotographicDocumentation | manual | 2058 |
| RockArtFigure | manual | 11 |
