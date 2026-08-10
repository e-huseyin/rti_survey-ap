# SHACL Validation Report

**Run at:** 21/07/2026 09:54:31

## Summary

| | Count |
|---|---|
| Total shapes | 14 |
| ✅ Passing | 6 |
| ❌ Failing | 8 |
| — No data | 0 |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `generated/a-cd__PhotographicDocumentation.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `generated/a-dd__Measurement.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture> | a-dd:measurementType | Less than 1 values on <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture>->a-dd:measurementType |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture> | muapit:hasMeasurementUnit | Less than 1 values on <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture>->muapit:hasMeasurementUnit |

---

## MeasurementCollection

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `generated/a-dd__MeasurementCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 71
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `generated/arco__ArchaeologicalProperty.shape.ttl` (Auto-generated)
- **Triples sampled:** 46
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `generated/chs__CulturalHeritageProject.shape.ttl` (Auto-generated)
- **Triples sampled:** 75
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `generated/chs__CulturalHeritageSurvey.shape.ttl` (Auto-generated)
- **Triples sampled:** 59
- **Status:** ❌ 4 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/survey/RTI-37> | core:hasAgentRole | Value does not have class core:AgentRole |
| <https://w3id.org/rupemagna/resource/survey/RTI-37> | chs:isSurveyOn | Less than 2 values on <https://w3id.org/rupemagna/resource/survey/RTI-37>->chs:isSurveyOn |
| <https://w3id.org/rupemagna/resource/survey/RTI-38> | chs:isSurveyOn | Less than 2 values on <https://w3id.org/rupemagna/resource/survey/RTI-38>->chs:isSurveyOn |
| <https://w3id.org/rupemagna/resource/survey/RTI-40> | chs:isSurveyOn | Less than 2 values on <https://w3id.org/rupemagna/resource/survey/RTI-40>->chs:isSurveyOn |

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `generated/chs__EquipmentConfiguration.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/equipment-config/RTI-34> | a-dd:hasMeasurementCollection | Less than 1 values on <https://w3id.org/rupemagna/resource/equipment-config/RTI-34>->a-dd:hasMeasurementCollection |
| <https://w3id.org/rupemagna/resource/equipment-config/RTI-34> | chs:usesEquipment | Less than 2 values on <https://w3id.org/rupemagna/resource/equipment-config/RTI-34>->chs:usesEquipment |

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `generated/chs__Observation.shape.ttl` (Auto-generated)
- **Triples sampled:** 53
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/observation/DSCF6442> | chs:hasResult | Less than 2 values on <https://w3id.org/rupemagna/resource/observation/DSCF6442>->chs:hasResult |

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `generated/chs__ObservationCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 75
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/observation-collection/RTI-40> | chs:hasMember | Less than 48 values on <https://w3id.org/rupemagna/resource/observation-collection/RTI-40>->chs:hasMember |

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `generated/core__AgentRole.shape.ttl` (Auto-generated)
- **Triples sampled:** 38
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/role/RTI-24-photographer> | roapit:isRoleOf | Node <https://w3id.org/rupemagna/resource/role/RTI-24-photographer>->roapit:isRoleOf does not contain a value in the set: ['<https://w3id.org/rupemagna/resource/agent/huseyin-erdogan>'] |

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `generated/dcat__Dataset.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/dataset/RTI-07> | dcat:distribution | Less than 2 values on <https://w3id.org/rupemagna/resource/dataset/RTI-07>->dcat:distribution |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `generated/dcat__DatasetSeries.shape.ttl` (Auto-generated)
- **Triples sampled:** 59
- **Status:** ❌ 7 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/dataset-series/F01> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F01> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F01> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F01> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F02> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F03> | dcat:seriesMember | Value does not have class dcat:Dataset |
| <https://w3id.org/rupemagna/resource/dataset-series/F03> | dcat:seriesMember | Value does not have class dcat:Dataset |

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `generated/dcat__Distribution.shape.ttl` (Auto-generated)
- **Triples sampled:** 46
- **Status:** ✅ Conforms — no violations

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `generated/foaf__Person.shape.ttl` (Auto-generated)
- **Triples sampled:** 11
- **Status:** ✅ Conforms — no violations

---

