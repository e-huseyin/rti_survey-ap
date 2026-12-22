# Ontology Analysis Report

**Run at:** 22/12/2026  
**Method:** declared terms of the 1.8 global ontology (classes; object, datatype and annotation properties) against the terms used in the KG — the same counts as the X-DigCheck report (checked: it gives iter11's 75 / 92 / 69 / 89 / 6 / 3 / 0 / 0).

## Summary

| | iter11 | iter12 |
|---|---|---|
| Ontology classes | 75 | 77 |
| Ontology properties | 92 | 100 |
| KG classes | 69 | 72 |
| KG properties | 89 | 100 |
| Unused classes | 6 | 5 |
| Unused properties | 3 | 4 |
| Undeclared KG classes | 0 | 0 |
| Undeclared KG properties | 0 | 4 |

## Undeclared KG properties

All four come from P4 (the publication data added to the KG on 09/12/2026), not from P5; they need a profile update of their own:

- `http://purl.org/dc/terms/isReferencedBy`
- `http://www.w3.org/ns/dcat#accessURL`
- `http://www.w3.org/ns/dcat#downloadURL`
- `http://www.w3.org/ns/dcat#landingPage`

## Unused terms

- Classes: `E58_Measurement_Unit`, `PhotoInterpretationRendering`, `MeasurementType`, `MeasurementUnit`, `Technique`
- Properties: `P127i_has_narrower_term`, `closeMatch`, `exactMatch`, `notation` (`P127i_has_narrower_term` is the declared inverse; the KG asserts only `P127_has_broader_term`).

## Class usage in KG

| Class | Instances |
|---|---|
| `E54_Dimension` | 5594 |
| `Measurement` | 5594 |
| `D9_Data_Object` | 2154 |
| `Collection` | 2147 |
| `MeasurementCollection` | 2123 |
| `D1_Digital_Object` | 2082 |
| `Result` | 2082 |
| `E36_Visual_Item` | 2058 |
| `PhotographicDocumentation` | 2058 |
| `E7_Activity` | 1277 |
| `S4_Observation` | 1149 |
| `Situation` | 1149 |
| `Observation` | 1149 |
| `E16_Measurement` | 1149 |
| `Distribution` | 91 |
| `PC14_carried_out_by` | 80 |
| `AgentRole` | 80 |
| `D10_Software_Execution` | 48 |
| `TemporalScope` | 41 |
| `E52_Time-Span` | 41 |
| `TimeInterval` | 41 |
| `Description` | 41 |
| `CulturalHeritageSurvey` | 40 |
| `Interpretation` | 40 |
| `EquipmentConfiguration` | 40 |
| `D2_Digitization_Process` | 40 |
| `RTISurvey` | 40 |
| `Claim` | 40 |
| `Survey` | 40 |
| `S6_Data_Evaluation` | 40 |
| `RawCaptureSet` | 24 |
| `RTIFitting` | 24 |
| `Dataset` | 24 |
| `DevelopedImageSet` | 24 |
| `RTIModel` | 24 |
| `ObservationCollection` | 24 |
| `RAWDevelopment` | 24 |
| `E55_Type` | 13 |
| `CulturalProperty` | 12 |
| `E24_Physical_Human-Made_Thing` | 12 |
| `S15_Observable_Entity` | 12 |
| `ArchaeologicalProperty` | 12 |
| `FeatureOfInterest` | 12 |
| `RockArtFigure` | 11 |
| `E25_Human-Made_Feature` | 11 |
| `DatasetSeries` | 11 |
| `Equipment` | 4 |
| `E22_Human-Made_Object` | 4 |
| `Software` | 2 |
| `Hardware` | 2 |
| `D8_Digital_Device` | 2 |
| `Role` | 2 |
| `D14_Software` | 2 |
| `RTIMethod` | 1 |
| `PhotographerRole` | 1 |
| `CulturalInstituteOrSite` | 1 |
| `SpaceProjectScope` | 1 |
| `E39_Actor` | 1 |
| `RockArtSite` | 1 |
| `ArchaeologicalPark` | 1 |
| `LicenseDocument` | 1 |
| `E53_Place` | 1 |
| `Person` | 1 |
| `E29_Design_or_Procedure` | 1 |
| `Location` | 1 |
| `CulturalHeritageProject` | 1 |
| `AnalystRole` | 1 |
| `Agent` | 1 |
| `Method` | 1 |
| `Geometry` | 1 |
| `E27_Site` | 1 |
| `Method` | 1 |
