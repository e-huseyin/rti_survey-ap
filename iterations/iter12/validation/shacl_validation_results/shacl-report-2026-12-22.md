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

## Shapes, one by one

Every shape below was validated on all its focus nodes (full validation, no sampling).

## PhotographicDocumentation — automatic

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2058 target instances
- **Status:** ❌ 4116 violations
- **Focus nodes:** 2058
- **Main constraints:** digitalFileName · ClassConstraintComponent (2058); hasCaption · ClassConstraintComponent (2058)
- **Cause:** P9 (acd:digitalFileName / acd:hasCaption declared as object properties)

## Observation — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 1149 target instances
- **Status:** ❌ 240 violations
- **Focus nodes:** 240
- **Main constraints:** hasResult · QualifiedMinCountConstraintComponent (240)
- **Cause:** P3 (5 JPEG-only sessions: no RAF result)

## Observation — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `manual/chs__Observation_shape.ttl` (Manual)
- **Validated:** all focus nodes · 1149 target instances
- **Status:** ❌ 240 violations
- **Focus nodes:** 240
- **Main constraints:** hasResult · QualifiedMinCountConstraintComponent (240)
- **Cause:** P3 (5 JPEG-only sessions: no RAF result)

## Distribution — automatic (copy of manual)

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 91 target instances
- **Status:** ❌ 96 violations
- **Focus nodes:** 48
- **Main constraints:** numberOfItems · MinCountConstraintComponent (48); node · OrConstraintComponent (48)
- **Cause:** P10 + P4 (no schema:numberOfItems on PTM and zip)

## Distribution — manual

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `manual/dcat__Distribution_shape.ttl` (Manual)
- **Validated:** all focus nodes · 91 target instances
- **Status:** ❌ 96 violations
- **Focus nodes:** 48
- **Main constraints:** node · OrConstraintComponent (48); numberOfItems · MinCountConstraintComponent (48)
- **Cause:** P10 + P4 (no schema:numberOfItems on PTM and zip)

## Distribution — automatic

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 91 target instances
- **Status:** ❌ 72 violations
- **Focus nodes:** 72
- **Main constraints:** mediaType · ClassConstraintComponent (48); spatial · ClassConstraintComponent (24)
- **Cause:** P9 (dcat:mediaType range) · P2 (dct:spatial)

## Dataset — automatic (copy of manual)

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 24 target instances
- **Status:** ❌ 43 violations
- **Focus nodes:** 24
- **Main constraints:** spatial · ClassConstraintComponent (24); distribution · MaxCountConstraintComponent (19)
- **Cause:** P2 (dct:spatial) + P4 (4 distributions, max 3)

## Dataset — manual

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `manual/dcat__Dataset_shape.ttl` (Manual)
- **Validated:** all focus nodes · 24 target instances
- **Status:** ❌ 43 violations
- **Focus nodes:** 24
- **Main constraints:** spatial · ClassConstraintComponent (24); distribution · MaxCountConstraintComponent (19)
- **Cause:** P2 (dct:spatial) + P4 (4 distributions, max 3)

## CulturalHeritageSurvey — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 40 target instances
- **Status:** ❌ 40 violations
- **Focus nodes:** 40
- **Main constraints:** isSurveyOn · ClassConstraintComponent (40)
- **Cause:** P2 (owl:sameAs to a Wikidata page: isSurveyOn)

## CulturalHeritageSurvey — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ❌ 40 violations
- **Focus nodes:** 40
- **Main constraints:** isSurveyOn · ClassConstraintComponent (40)
- **Cause:** P2 (owl:sameAs to a Wikidata page: isSurveyOn)

## CulturalHeritageSurvey — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `manual/chs__CulturalHeritageSurvey_shape.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ❌ 40 violations
- **Focus nodes:** 40
- **Main constraints:** isSurveyOn · ClassConstraintComponent (40)
- **Cause:** P2 (owl:sameAs to a Wikidata page: isSurveyOn)

## Dataset — automatic

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 24 target instances
- **Status:** ❌ 24 violations
- **Focus nodes:** 24
- **Main constraints:** spatial · ClassConstraintComponent (24)
- **Cause:** P2 (dct:spatial)

## ArchaeologicalProperty — automatic

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 12 target instances
- **Status:** ❌ 11 violations
- **Focus nodes:** 11
- **Main constraints:** isPartOf · ClassConstraintComponent (11)
- **Cause:** P2 (owl:sameAs to a Wikidata page)

## ObservationCollection — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 24 target instances
- **Status:** ❌ 3 violations
- **Focus nodes:** 3
- **Main constraints:** hasMember · QualifiedMinCountConstraintComponent (3)
- **Cause:** P12 (RTI-18, RTI-26, RTI-40 have 47 frames)

## ObservationCollection — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `manual/chs__ObservationCollection_shape.ttl` (Manual)
- **Validated:** all focus nodes · 24 target instances
- **Status:** ❌ 3 violations
- **Focus nodes:** 3
- **Main constraints:** hasMember · QualifiedMinCountConstraintComponent (3)
- **Cause:** P12 (RTI-18, RTI-26, RTI-40 have 47 frames)

## Measurement — automatic (copy of manual)

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 5594 target instances
- **Status:** ❌ 1 violations
- **Focus nodes:** 1
- **Main constraints:** value · MaxCountConstraintComponent (1)
- **Cause:** P17 (RTI-26 has two focal lengths)

## Measurement — manual

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `manual/a-dd__Measurement_shape.ttl` (Manual)
- **Validated:** all focus nodes · 5594 target instances
- **Status:** ❌ 1 violations
- **Focus nodes:** 1
- **Main constraints:** value · MaxCountConstraintComponent (1)
- **Cause:** P17 (RTI-26 has two focal lengths)

## AgentRole — automatic

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 80 target instances
- **Status:** ✅ Conforms — no violations

## AgentRole — automatic (copy of manual)

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 80 target instances
- **Status:** ✅ Conforms — no violations

## ArchaeologicalPark — automatic

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalPark`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## Claim — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Claim`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## Claim — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Claim`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## CulturalHeritageProject — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## CulturalHeritageProject — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## D10_Software_Execution — automatic

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D10_Software_Execution`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 48 target instances
- **Status:** ✅ Conforms — no violations

## D2_Digitization_Process — automatic

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D2_Digitization_Process`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## D9_Data_Object — automatic

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D9_Data_Object`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2154 target instances
- **Status:** ✅ Conforms — no violations

## DatasetSeries — automatic (copy of manual)

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

## DatasetSeries — automatic

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

## E55_Type — automatic

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E55_Type`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 13 target instances
- **Status:** ✅ Conforms — no violations

## E7_Activity — automatic

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E7_Activity`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1277 target instances
- **Status:** ✅ Conforms — no violations

## Equipment — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Equipment`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 4 target instances
- **Status:** ✅ Conforms — no violations

## EquipmentConfiguration — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## EquipmentConfiguration — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## Geometry — automatic

- **URI:** `http://www.opengis.net/ont/geosparql#Geometry`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## Hardware — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Hardware`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2 target instances
- **Status:** ✅ Conforms — no violations

## Interpretation — automatic (copy of manual)

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Interpretation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## Interpretation — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Interpretation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## Measurement — automatic

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 5594 target instances
- **Status:** ✅ Conforms — no violations

## MeasurementCollection — automatic

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2123 target instances
- **Status:** ✅ Conforms — no violations

## Observation — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1149 target instances
- **Status:** ✅ Conforms — no violations

## ObservationCollection — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 24 target instances
- **Status:** ✅ Conforms — no violations

## Person — automatic

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## PhotographicDocumentation — automatic (copy of manual)

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 2058 target instances
- **Status:** ✅ Conforms — no violations

## RTIFitting — automatic

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIFitting`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 24 target instances
- **Status:** ✅ Conforms — no violations

## RTIMethod — automatic

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIMethod`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## RTIModel — automatic

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIModel`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 24 target instances
- **Status:** ✅ Conforms — no violations

## Result — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Result`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2082 target instances
- **Status:** ✅ Conforms — no violations

## RockArtFigure — automatic

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtFigure`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

## RockArtFigure — automatic (copy of manual)

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtFigure`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl` (Manual)
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

## RockArtSite — automatic

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtSite`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## Software — automatic

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Software`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 2 target instances
- **Status:** ✅ Conforms — no violations

## TimeInterval — automatic

- **URI:** `https://w3id.org/italia/onto/TI/TimeInterval`
- **Shape file:** `automatic/shapes-export-2026-12-22.ttl`
- **Validated:** all focus nodes · 41 target instances
- **Status:** ✅ Conforms — no violations

## AgentRole — manual

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `manual/core__AgentRole_shape.ttl` (Manual)
- **Validated:** all focus nodes · 80 target instances
- **Status:** ✅ Conforms — no violations

## Claim — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Claim`
- **Shape file:** `manual/chs__Claim_shape.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## CulturalHeritageProject — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `manual/chs__CulturalHeritageProject_shape.ttl` (Manual)
- **Validated:** all focus nodes · 1 target instances
- **Status:** ✅ Conforms — no violations

## DatasetSeries — manual

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `manual/dcat__DatasetSeries_shape.ttl` (Manual)
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

## EquipmentConfiguration — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `manual/chs__EquipmentConfiguration_shape.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## Interpretation — manual

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Interpretation`
- **Shape file:** `manual/chs__Interpretation_shape.ttl` (Manual)
- **Validated:** all focus nodes · 40 target instances
- **Status:** ✅ Conforms — no violations

## PhotographicDocumentation — manual

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `manual/a-cd__PhotographicDocumentation_shape.ttl` (Manual)
- **Validated:** all focus nodes · 2058 target instances
- **Status:** ✅ Conforms — no violations

## RockArtFigure — manual

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtFigure`
- **Shape file:** `manual/rpm-rti__RockArtFigure_shape.ttl` (Manual)
- **Validated:** all focus nodes · 11 target instances
- **Status:** ✅ Conforms — no violations

