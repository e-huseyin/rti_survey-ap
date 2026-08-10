# SHACL Validation Report

**Run at:** 21/07/2026 11:14:26

## Summary

| | Count |
|---|---|
| Total shapes | 34 |
| ✅ Passing | 20 |
| ❌ Failing | 9 |
| — No data | 5 |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `a-cd__PhotographicDocumentation_shape.ttl` (Manual)
- **Triples sampled:** 49
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:rights | A photograph must have dct:rights CC BY 4.0. |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:rights | A photograph must have dct:rights CC BY 4.0. |

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `a-dd__Measurement_shape.ttl` (Manual)
- **Triples sampled:** 50
- **Status:** ❌ 21 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-weblayout> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> |  | Node <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-weblayout> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-weblayout> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl/#CulturalHeritageSurvey`
- **Shape file:** `chs__CulturalHeritageSurvey_shape.ttl` (Manual)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl/#EquipmentConfiguration`
- **Shape file:** `chs__EquipmentConfiguration_shape.ttl` (Manual)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl/#ObservationCollection`
- **Shape file:** `chs__ObservationCollection_shape.ttl` (Manual)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl/#Observation`
- **Shape file:** `chs__Observation_shape.ttl` (Manual)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `core__AgentRole_shape.ttl` (Manual)
- **Triples sampled:** 23
- **Status:** ❌ 5 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#agent-huseyin-erdogan> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna-rti/ontology#role-RTI-03-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna-rti/ontology#agent-huseyin-erdogan> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna-rti/ontology#agent-huseyin-erdogan> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna-rti/ontology#role-RTI-03-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset_shape.ttl` (Manual)
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `generated/acd__PhotographicDocumentation.shape.ttl` (Auto-generated)
- **Triples sampled:** 49
- **Status:** ✅ Conforms — no violations

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `generated/acore__AgentRole.shape.ttl` (Auto-generated)
- **Triples sampled:** 23
- **Status:** ✅ Conforms — no violations

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `generated/add__Measurement.shape.ttl` (Auto-generated)
- **Triples sampled:** 50
- **Status:** ❌ 6 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> | add:measurementType | Value does not have class add:MeasurementType |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> | add:measurementType | Value does not have class add:MeasurementType |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> | add:measurementType | Value does not have class add:MeasurementType |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> | add:measurementType | Value does not have class add:MeasurementType |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> | add:measurementType | Value does not have class add:MeasurementType |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> | add:measurementType | Value does not have class add:MeasurementType |

---

## MeasurementCollection

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `generated/add__MeasurementCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 46
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalPark

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalPark`
- **Shape file:** `generated/arco__ArchaeologicalPark.shape.ttl` (Auto-generated)
- **Triples sampled:** 24
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `generated/arco__ArchaeologicalProperty.shape.ttl` (Auto-generated)
- **Triples sampled:** 41
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#fig-F01> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `generated/chs__CulturalHeritageProject.shape.ttl` (Auto-generated)
- **Triples sampled:** 36
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `generated/chs__CulturalHeritageSurvey.shape.ttl` (Auto-generated)
- **Triples sampled:** 57
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#survey-RTI-03> | acd:isSurveyOn | Value does not have class arco:ArchaeologicalProperty |
| <https://w3id.org/rupemagna-rti/ontology#survey-RTI-03> | acd:isSurveyOn | Value does not have class arco:ArchaeologicalProperty |

---

## Equipment

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Equipment`
- **Shape file:** `generated/chs__Equipment.shape.ttl` (Auto-generated)
- **Triples sampled:** 41
- **Status:** ✅ Conforms — no violations

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `generated/chs__EquipmentConfiguration.shape.ttl` (Auto-generated)
- **Triples sampled:** 36
- **Status:** ✅ Conforms — no violations

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `generated/chs__Observation.shape.ttl` (Auto-generated)
- **Triples sampled:** 34
- **Status:** ✅ Conforms — no violations

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `generated/chs__ObservationCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ✅ Conforms — no violations

---

## Software

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Software`
- **Shape file:** `generated/chs__Software.shape.ttl` (Auto-generated)
- **Triples sampled:** 19
- **Status:** ✅ Conforms — no violations

---

## CulturalInstituteOrSite

- **URI:** `http://dati.beniculturali.it/cis/#CulturalInstituteOrSite`
- **Shape file:** `generated/cis__CulturalInstituteOrSite.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## E52_Time-Span

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E52_Time-Span`
- **Shape file:** `generated/crm__E52_Time-Span.shape.ttl` (Auto-generated)
- **Triples sampled:** 18
- **Status:** ✅ Conforms — no violations

---

## E7_Activity

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E7_Activity`
- **Shape file:** `generated/crm__E7_Activity.shape.ttl` (Auto-generated)
- **Triples sampled:** 57
- **Status:** ✅ Conforms — no violations

---

## D10_Software_Execution

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D10_Software_Execution`
- **Shape file:** `generated/crmdig__D10_Software_Execution.shape.ttl` (Auto-generated)
- **Triples sampled:** 39
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#act-rawdev-RTI-05> | crmdig:L10_had_input | Value does not have class crmdig:D9_Data_Object |

---

## D2_Digitization_Process

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D2_Digitization_Process`
- **Shape file:** `generated/crmdig__D2_Digitization_Process.shape.ttl` (Auto-generated)
- **Triples sampled:** 57
- **Status:** ✅ Conforms — no violations

---

## D9_Data_Object

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D9_Data_Object`
- **Shape file:** `generated/crmdig__D9_Data_Object.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ✅ Conforms — no violations

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `generated/dcat__Dataset.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#data-RTI-03> | dct:spatial | Value does not have class arco:ArchaeologicalProperty |
| <https://w3id.org/rupemagna-rti/ontology#data-RTI-03> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `generated/dcat__DatasetSeries.shape.ttl` (Auto-generated)
- **Triples sampled:** 37
- **Status:** ✅ Conforms — no violations

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `generated/dcat__Distribution.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#dist-RTI-03-ptm> | dct:spatial | Value does not have class arco:ArchaeologicalProperty |

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `generated/foaf__Person.shape.ttl` (Auto-generated)
- **Triples sampled:** 11
- **Status:** ✅ Conforms — no violations

---

## Geometry

- **URI:** `http://www.opengis.net/ont/geosparql#Geometry`
- **Shape file:** `generated/geosparql__Geometry.shape.ttl` (Auto-generated)
- **Triples sampled:** 4
- **Status:** ✅ Conforms — no violations

---

## RTIModel

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIModel`
- **Shape file:** `generated/rpm-rti__RTIModel.shape.ttl` (Auto-generated)
- **Triples sampled:** 45
- **Status:** ✅ Conforms — no violations

---

## TimeInterval

- **URI:** `https://w3id.org/italia/onto/TI/TimeInterval`
- **Shape file:** `generated/tiapit__TimeInterval.shape.ttl` (Auto-generated)
- **Triples sampled:** 18
- **Status:** ✅ Conforms — no violations

---

