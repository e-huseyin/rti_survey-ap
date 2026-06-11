# SHACL Validation Report

**Generated:** 10/06/2026 15:35:35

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
- **Shape file:** `a-cd__PhotographicDocumentation.shape.ttl`
- **Triples sampled:** 52
- **Status:** ✅ Conforms — no violations

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `a-dd__Measurement.shape.ttl`
- **Triples sampled:** 54
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-meas:RTI-38-aperture | a-dd:measurementType | Less than 1 values on rm-meas:RTI-38-aperture->a-dd:measurementType |
| rm-meas:RTI-38-aperture | muapit:hasMeasurementUnit | Less than 1 values on rm-meas:RTI-38-aperture->muapit:hasMeasurementUnit |

---

## MeasurementCollection

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `a-dd__MeasurementCollection.shape.ttl`
- **Triples sampled:** 70
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `arco__ArchaeologicalProperty.shape.ttl`
- **Triples sampled:** 45
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `chs__CulturalHeritageProject.shape.ttl`
- **Triples sampled:** 74
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `chs__CulturalHeritageSurvey.shape.ttl`
- **Triples sampled:** 60
- **Status:** ❌ 3 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-survey:RTI-35 | chs:isSurveyOn | Less than 2 values on rm-survey:RTI-35->chs:isSurveyOn |
| rm-survey:RTI-35 | chs:usesEquipmentConfiguration | Less than 1 values on rm-survey:RTI-35->chs:usesEquipmentConfiguration |
| rm-survey:RTI-35 | core:hasAgentRole | Less than 1 values on rm-survey:RTI-35->core:hasAgentRole |

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `chs__EquipmentConfiguration.shape.ttl`
- **Triples sampled:** 48
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-econf:RTI-33 | a-dd:hasMeasurementCollection | Less than 1 values on rm-econf:RTI-33->a-dd:hasMeasurementCollection |
| rm-econf:RTI-33 | chs:usesEquipment | Less than 2 values on rm-econf:RTI-33->chs:usesEquipment |

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `chs__Observation.shape.ttl`
- **Triples sampled:** 56
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-obs:DSCF6443 | chs:hasResult | Value does not have class a-cd:PhotographicDocumentation |
| rm-obs:DSCF6443 | chs:hasResult | Less than 2 values on rm-obs:DSCF6443->chs:hasResult |

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `chs__ObservationCollection.shape.ttl`
- **Triples sampled:** 74
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-ocoll:RTI-40 | chs:hasMember | Less than 48 values on rm-ocoll:RTI-40->chs:hasMember |

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `core__AgentRole.shape.ttl`
- **Triples sampled:** 37
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-role:RTI-24-photographer | roapit:isRoleOf | Node rm-role:RTI-24-photographer->roapit:isRoleOf does not contain a value in the set: ['<https://w3id.org/rupemagna/resource/agent/huseyin-erdogan>'] |

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset.shape.ttl`
- **Triples sampled:** 53
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-data:RTI-07 | dcat:distribution | Less than 2 values on rm-data:RTI-07->dcat:distribution |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `dcat__DatasetSeries.shape.ttl`
- **Triples sampled:** 58
- **Status:** ❌ 7 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-series:F01 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F01 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F01 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F01 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F02 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F03 | dcat:seriesMember | Value does not have class dcat:Dataset |
| rm-series:F03 | dcat:seriesMember | Value does not have class dcat:Dataset |

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `dcat__Distribution.shape.ttl`
- **Triples sampled:** 50
- **Status:** ✅ Conforms — no violations

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `foaf__Person.shape.ttl`
- **Triples sampled:** 9
- **Status:** ✅ Conforms — no violations

---

