# SHACL Validation Report

**Run at:** 11/06/2026 10:45:14

## Summary

| | Count |
|---|---|
| Total shapes | 11 |
| ✅ Passing | 9 |
| ❌ Failing | 2 |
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
- **Status:** ✅ Conforms — no violations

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
| rm-survey:RTI-37 | core:hasAgentRole | Value does not have class core:AgentRole |

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `chs__Observation.shape.ttl`
- **Triples sampled:** 53
- **Status:** ✅ Conforms — no violations

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `core__AgentRole.shape.ttl`
- **Triples sampled:** 38
- **Status:** ✅ Conforms — no violations

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset.shape.ttl`
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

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

