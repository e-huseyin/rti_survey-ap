# Rupe Magna RTI Ontology — Wiki

Working knowledge base for the **Rupe Magna RTI** cultural-heritage documentation
project: an ontology + SHACL application profile describing 40 RTI (Reflectance
Transformation Imaging) acquisition sessions over 11 engraved figures (F01–F11)
on the *Rupe Magna* rock-art site (Grosio, Valtellina, Italy).

> Reorganised from the working notes in `docs/all_notes`. The flat dump has been
> split into the topic pages below; every page is cross-linked.

## 📑 Start here

| Page | What's in it |
|---|---|
| [Project Overview](Project-Overview.md) | Goal, repo, validation tools, equipment, RTI vs EXIF. |
| [Meeting 2026-06-08](Meeting-2026-06-08.md) | Agenda and open discussion points. |
| [Competency Questions](Competency-Questions.md) | CQs, the quality-analysis use case, CRMsci mapping targets. |
| [Dataset Catalogue](Dataset-Catalogue.md) | All 40 RTI sessions, by figure, with shot parameters & quality tiers. |

## 🧩 Reference

| Page | What's in it |
|---|---|
| [Namespaces](Namespaces.md) | Every prefix used in the ontology and data. |
| [Conventions](Conventions.md) | URI patterns and the `owl → sh` mapping rules. |
| [Measurements](Measurements.md) | The 7 measurement types & 6 units, EXIF and Getty AAT mappings. |
| [Gap Analysis](Gap-Analysis.md) | Class/property inventory, KG-vs-ontology gaps. |
| [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md) | Application-profile clean-up actions. |

## ✅ Validation

| Page | What's in it |
|---|---|
| [Shapes Overview](Shapes-Overview.md) | Index of every class ↔ shape and its current status. |
| [Validation](Validation.md) | Full SHACL report (23 shapes) + the Fix A–G resolution log and pending data gaps. |

## 🏛️ Classes & Shapes

| Class | Shape | Status | Page |
|---|---|---|---|
| `chs:CulturalHeritageProject` | `ProjectShape` | ✅ | [CulturalHeritageProject](CulturalHeritageProject.md) |
| `chs:CulturalHeritageSurvey` | `SurveyShape` | ❌ | [CulturalHeritageSurvey](CulturalHeritageSurvey.md) |
| `chs:EquipmentConfiguration` | `EquipmentConfigurationShape` | ❌ | [EquipmentConfiguration](EquipmentConfiguration.md) |
| `chs:ObservationCollection` | `ObservationCollectionShape` | ❌ | [ObservationCollection](ObservationCollection.md) |
| `chs:Observation` | `ObservationShape` | ❌ | [Observation](Observation.md) |
| `a-cd:PhotographicDocumentation` | `PhotoShape` | ✅ | [PhotographicDocumentation](PhotographicDocumentation.md) |
| `dcat:Dataset` | `DatasetShape` | ❌ | [Dataset](Dataset.md) |
| `dcat:DatasetSeries` | `SeriesShape` | ❌ | [DatasetSeries](DatasetSeries.md) |
| `dcat:Distribution` | `DistributionShape` | ✅ | [Distribution](Distribution.md) |
| `core:AgentRole` | `AgentRoleShape` | ❌ | [AgentRole](AgentRole.md) |
| `arco:ArchaeologicalProperty` | `FigureShape` / `SiteShape` | ✅ | [ArchaeologicalProperty](ArchaeologicalProperty.md) |
| `a-dd:Measurement` | `MeasurementShape` | ❌ | [Measurement](Measurement.md) |

Status reflects the SHACL run of **2026-05-26** — see [Validation](Validation.md).

## 🗺️ Data model at a glance

```
CulturalHeritageProject  (1: rupe-magna-rti)
└── hasSurvey ──> CulturalHeritageSurvey            (40 sessions, 24 selected)
    ├── usesEquipmentConfiguration ──> EquipmentConfiguration (1)
    │   └── a-dd:hasMeasurementCollection ──> MeasurementCollection (1) → 4 Measurement
    ├── hasObservationCollection ──> ObservationCollection (1)
    │   └── hasMember ──> Observation (48 = 6 elevation tiers × 8 azimuths)
    │       ├── hasFeatureOfInterest ──> ArchaeologicalProperty (1)
    │       └── hasResult ──> PhotographicDocumentation (2: JPEG + RAF)
    ├── isSurveyOf ──> ArchaeologicalProperty (figure + site)
    ├── usesMethod ──> rm-method:rti
    └── hasAgentRole ──> AgentRole (1, Photographer)

Dataset (per session) ── distribution ──> Distribution (≥2: JPEG, RAF, [PTM])
DatasetSeries (11, one per figure F01–F11)
```

## 📂 Repository layout

| Path | Contents |
|---|---|
| `src/ontology/` | `rupemagna-rti-ontology.owl` (+ initial version). |
| `tests/shapes/shacl_to_owl/V0/` | Generated SHACL shapes + `validation_repports/`. |
| `tests/competency-questions/` | 8 competency-question SPARQL files (`cq1.rq`…`cq8.rq`). |
| `tests/data/` | `rupe-magna-final_annotated.ttl` instance data. |
| `docs/wiki/` | This wiki. |
