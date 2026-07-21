# Shapes Overview

[← Home](Home.md)

Index of every SHACL shape in `tests/shapes/shacl_to_owl/V0/`, its target class, and its
status from the **2026-05-26** validation run. Full details and fixes in
[Validation](Validation.md).

## Summary (run 2026-05-26 16:46:41)

| Count | |
|---|---|
| Total shapes | 23 |
| ✅ Passing | 7 |
| ❌ Failing | 8 |
| — No data | 8 |

## Status by shape

| Shape (target class) | Status | Page |
|---|---|---|
| `CulturalHeritageProject` | ✅ Conforms | [page](CulturalHeritageProject.md) |
| `CulturalHeritageSurvey` | ❌ 15 violations | [page](CulturalHeritageSurvey.md) |
| `EquipmentConfiguration` | ❌ 13 violations | [page](EquipmentConfiguration.md) |
| `Observation` | ❌ 12 violations | [page](Observation.md) |
| `ObservationCollection` | ❌ 1 violation | [page](ObservationCollection.md) |
| `PhotographicDocumentation` | ✅ Conforms | [page](PhotographicDocumentation.md) |
| `Measurement` | ❌ 2 violations | [page](Measurement.md) |
| `MeasurementCollection` | ✅ Conforms | — |
| `ArchaeologicalProperty` | ✅ Conforms | [page](ArchaeologicalProperty.md) |
| `AgentRole` | ❌ 1 violation | [page](AgentRole.md) |
| `Dataset` | ❌ 1 violation | [page](Dataset.md) |
| `DatasetSeries` | ❌ 7 violations | [page](DatasetSeries.md) |
| `Distribution` | ✅ Conforms | [page](Distribution.md) |
| `Result` | ✅ Conforms | — |
| `Person` (foaf) | ✅ Conforms | — |
| `Claim` | — No data | — |
| `CulturalProperty` | — No data | — |
| `Equipment` | — No data | — |
| `FeatureOfInterest` | — No data | — |
| `Interpretation` | — No data | — |
| `Sample` | — No data | — |
| `Sampling` | — No data | — |
| `ObservableProperty` (e-rih) | — No data | — |

## Class ↔ shape ↔ relationships

| Class | Shape | Key outgoing constraints |
|---|---|---|
| [CulturalHeritageProject](CulturalHeritageProject.md) | `ProjectShape` | `hasSurvey` → Survey |
| [CulturalHeritageSurvey](CulturalHeritageSurvey.md) | `SurveyShape` | `usesEquipmentConfiguration` (1), `hasObservationCollection` (1), `isSurveyOf` (figure+site), `hasAgentRole` (1), `usesMethod` |
| [EquipmentConfiguration](EquipmentConfiguration.md) | `EquipmentConfigurationShape` | `usesEquipment` (2), `hasMeasurementCollection` (1) |
| [ObservationCollection](ObservationCollection.md) | `ObservationCollectionShape` | `hasMember` (48) |
| [Observation](Observation.md) | `ObservationShape` | `hasFeatureOfInterest` (1), `hasResult` (2) |
| [PhotographicDocumentation](PhotographicDocumentation.md) | `PhotoShape` | `creator`, `rights`, `isPartOf` (1 Distribution), `format` |
| [Dataset](Dataset.md) | `DatasetShape` | `distribution` (≥2), `spatial`, `creator`, `license` |
| [DatasetSeries](DatasetSeries.md) | `SeriesShape` | `seriesMember` → Dataset |
| [Distribution](Distribution.md) | `DistributionShape` | `numberOfItems` |
| [AgentRole](AgentRole.md) | `AgentRoleShape` | `isRoleOf`, `withRole` |
| [ArchaeologicalProperty](ArchaeologicalProperty.md) | `FigureShape` / `SiteShape` | `isPartOf` (1), `identifier`, geo |
| [Measurement](Measurement.md) | `MeasurementShape` | `measurementType` (1), `hasMeasurementUnit` (1), `value` |
