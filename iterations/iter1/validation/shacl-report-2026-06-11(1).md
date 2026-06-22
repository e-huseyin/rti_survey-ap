# SHACL Validation Report

**Run at:** 11/06/2026 10:45:59

## Summary

| | Count |
|---|---|
| Total shapes | 13 |
| ✅ Passing | 5 |
| ❌ Failing | 8 |
| — No data | 0 |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `a-cd__PhotographicDocumentation.shape.ttl`
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `a-dd__Measurement.shape.ttl`
- **Triples sampled:** 55
- **Status:** ❌ 3 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-meas:RTI-38-aperture | muapit:value | A measurement must have exactly one muapit:value. |
| rm-meas:RTI-38-aperture | a-dd:measurementType | A measurement must have exactly one a-dd:MeasurementType. |
| rm-meas:RTI-38-aperture | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |

---

## MeasurementCollection

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `a-dd__MeasurementCollection.shape.ttl`
- **Triples sampled:** 71
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `arco__ArchaeologicalProperty.shape.ttl`
- **Triples sampled:** 46
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `chs__CulturalHeritageSurvey.shape.ttl`
- **Triples sampled:** 59
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-survey:RTI-37 | core:hasAgentRole | A survey must have exactly one core:AgentRole. |

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `chs__EquipmentConfiguration.shape.ttl`
- **Triples sampled:** 56
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-econf:RTI-34 | chs:usesEquipment | An EquipmentConfiguration must use the camera rm-equip:fujifilm-xs20. |
| rm-econf:RTI-34 | a-dd:hasMeasurementCollection | An EquipmentConfiguration must have exactly one a-dd:MeasurementCollection. |

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `chs__Observation.shape.ttl`
- **Triples sampled:** 53
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-obs:DSCF6442 | chs:hasResult | An Observation must have exactly two a-cd:PhotographicDocumentation results (JPEG + RAF). |

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `chs__ObservationCollection.shape.ttl`
- **Triples sampled:** 75
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-ocoll:RTI-40 | chs:hasMember | An ObservationCollection must have exactly 48 chs:Observation members. |

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `core__AgentRole.shape.ttl`
- **Triples sampled:** 38
- **Status:** ❌ 4 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-role:RTI-24-photographer | roapit:withRole | An AgentRole must carry withRole "Photographer". |
| rm-role:RTI-24-photographer | roapit:isRoleOf | An AgentRole must be the role of rm-agent:huseyin-erdogan. |
| rm-role:RTI-24-photographer | roapit:withRole | An AgentRole must carry withRole "Photographer". |
| rm-role:RTI-24-photographer | roapit:isRoleOf | An AgentRole must be the role of rm-agent:huseyin-erdogan. |

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset.shape.ttl`
- **Triples sampled:** 56
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| rm-data:RTI-07 | dcat:distribution | A dataset must have at least two dcat:Distribution (JPEG + RAF; PTM optional). |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `dcat__DatasetSeries.shape.ttl`
- **Triples sampled:** 59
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
- **Triples sampled:** 46
- **Status:** ✅ Conforms — no violations

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `foaf__Person.shape.ttl`
- **Triples sampled:** 11
- **Status:** ✅ Conforms — no violations

---

