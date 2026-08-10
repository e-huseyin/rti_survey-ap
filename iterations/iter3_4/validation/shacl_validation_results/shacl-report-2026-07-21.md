# SHACL Validation Report

**Run at:** 21/07/2026 11:11:15

## Summary

| | Count |
|---|---|
| Total shapes | 34 |
| ✅ Passing | 12 |
| ❌ Failing | 7 |
| — No data | 15 |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `a-cd__PhotographicDocumentation_shape.ttl` (Manual)
- **Triples sampled:** 51
- **Status:** ❌ 3 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/photo/DSCF6438-jpg> | dct:creator | A photograph must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/photo/DSCF6438-raw> | dct:creator | A photograph must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/photo/DSCF6439-raw> | dct:creator | A photograph must have dct:creator rpm-rti:agent-huseyin-erdogan. |

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `a-dd__Measurement_shape.ttl` (Manual)
- **Triples sampled:** 54
- **Status:** ❌ 21 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-focal-length> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-shutter-speed> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-aperture> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-focal-length> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-iso> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-shutter-speed> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-focal-length> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-38-focal-length> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-shutter-speed> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-38-shutter-speed> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-aperture> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-40-aperture> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-focal-length> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-40-focal-length> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-iso> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-40-iso> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-shutter-speed> |  | Node <https://w3id.org/rupemagna/resource/measurement/RTI-40-shutter-speed> must conform to one or more shapes in [ sh:property [ sh:datatype xsd:integer ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-iso rpm-rti:mtype-file-size rpm-rti:mtype-image-width rpm-rti:mtype-image-height ) ; sh:path add:measurementType ] ] , [ sh:property [ sh:datatype xsd:decimal ; sh:path muapit:value ], [ sh:in ( rpm-rti:mtype-f-number rpm-rti:mtype-exposure-time rpm-rti:mtype-focal-length ) ; sh:path add:measurementType ] ] |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-aperture> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-focal-length> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-38-shutter-speed> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-aperture> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-focal-length> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-iso> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |
| <https://w3id.org/rupemagna/resource/measurement/RTI-40-shutter-speed> | muapit:hasMeasurementUnit | A measurement must have exactly one muapit:MeasurementUnit. |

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
- **Triples sampled:** 37
- **Status:** ❌ 27 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/role/RTI-24-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-26-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-28-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-33-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-34-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-35-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-37-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-38-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-40-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-24-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-26-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-28-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-33-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-34-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-35-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-37-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-38-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-40-photographer> | roapit:withRole | An AgentRole must carry exactly one roapit:withRole pointing to a roapit:Role individual (e.g. rpm-rti:role-photographer). |
| <https://w3id.org/rupemagna/resource/role/RTI-24-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-26-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-28-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-33-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-34-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-35-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-37-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-38-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/role/RTI-40-photographer> | acore:hasAgent | An AgentRole must have acore:hasAgent rpm-rti:agent-huseyin-erdogan. |

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset_shape.ttl` (Manual)
- **Triples sampled:** 54
- **Status:** ❌ 4 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/dataset/RTI-03> | dct:creator | A dataset must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/dataset/RTI-05> | dct:creator | A dataset must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/dataset/RTI-07> | dct:creator | A dataset must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna/resource/dataset/RTI-07> | dcat:distribution | A dataset must have at least two dcat:Distribution (JPEG + RAF; PTM optional). |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `generated/acd__PhotographicDocumentation.shape.ttl` (Auto-generated)
- **Triples sampled:** 51
- **Status:** ✅ Conforms — no violations

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `generated/acore__AgentRole.shape.ttl` (Auto-generated)
- **Triples sampled:** 37
- **Status:** ✅ Conforms — no violations

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `generated/add__Measurement.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## MeasurementCollection

- **URI:** `https://w3id.org/arco/ontology/denotative-description/MeasurementCollection`
- **Shape file:** `generated/add__MeasurementCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 70
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalPark

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalPark`
- **Shape file:** `generated/arco__ArchaeologicalPark.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `generated/arco__ArchaeologicalProperty.shape.ttl` (Auto-generated)
- **Triples sampled:** 46
- **Status:** ❌ 5 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/figure/F01> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |
| <https://w3id.org/rupemagna/resource/figure/F02> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |
| <https://w3id.org/rupemagna/resource/figure/F03> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |
| <https://w3id.org/rupemagna/resource/figure/F04> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |
| <https://w3id.org/rupemagna/resource/figure/F05> | arco:isPartOf | Value does not have class arco:ArchaeologicalPark |

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `generated/chs__CulturalHeritageProject.shape.ttl` (Auto-generated)
- **Triples sampled:** 74
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `generated/chs__CulturalHeritageSurvey.shape.ttl` (Auto-generated)
- **Triples sampled:** 58
- **Status:** ✅ Conforms — no violations

---

## Equipment

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Equipment`
- **Shape file:** `generated/chs__Equipment.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `generated/chs__EquipmentConfiguration.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ✅ Conforms — no violations

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `generated/chs__Observation.shape.ttl` (Auto-generated)
- **Triples sampled:** 52
- **Status:** ✅ Conforms — no violations

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `generated/chs__ObservationCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 74
- **Status:** ✅ Conforms — no violations

---

## Software

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Software`
- **Shape file:** `generated/chs__Software.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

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
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## E7_Activity

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E7_Activity`
- **Shape file:** `generated/crm__E7_Activity.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## D10_Software_Execution

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D10_Software_Execution`
- **Shape file:** `generated/crmdig__D10_Software_Execution.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## D2_Digitization_Process

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D2_Digitization_Process`
- **Shape file:** `generated/crmdig__D2_Digitization_Process.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## D9_Data_Object

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D9_Data_Object`
- **Shape file:** `generated/crmdig__D9_Data_Object.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `generated/dcat__Dataset.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/dataset/RTI-03> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |
| <https://w3id.org/rupemagna/resource/dataset/RTI-05> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `generated/dcat__DatasetSeries.shape.ttl` (Auto-generated)
- **Triples sampled:** 57
- **Status:** ✅ Conforms — no violations

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `generated/dcat__Distribution.shape.ttl` (Auto-generated)
- **Triples sampled:** 44
- **Status:** ❌ 6 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna/resource/distribution/RTI-38-jpg> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |
| <https://w3id.org/rupemagna/resource/distribution/RTI-38-raw> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |
| <https://w3id.org/rupemagna/resource/distribution/RTI-40-jpg> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |
| <https://w3id.org/rupemagna/resource/distribution/RTI-40-raw> | prov:wasGeneratedBy | Value does not have class crm:E7_Activity |
| <https://w3id.org/rupemagna/resource/distribution/RTI-38-jpg> | dcat:mediaType | Value does not have class dcat:DatasetSeries |
| <https://w3id.org/rupemagna/resource/distribution/RTI-40-jpg> | dcat:mediaType | Value does not have class dcat:DatasetSeries |

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `generated/foaf__Person.shape.ttl` (Auto-generated)
- **Triples sampled:** 8
- **Status:** ✅ Conforms — no violations

---

## Geometry

- **URI:** `http://www.opengis.net/ont/geosparql#Geometry`
- **Shape file:** `generated/geosparql__Geometry.shape.ttl` (Auto-generated)
- **Triples sampled:** 3
- **Status:** ✅ Conforms — no violations

---

## RTIModel

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIModel`
- **Shape file:** `generated/rpm-rti__RTIModel.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

## TimeInterval

- **URI:** `https://w3id.org/italia/onto/TI/TimeInterval`
- **Shape file:** `generated/tiapit__TimeInterval.shape.ttl` (Auto-generated)
- **Triples sampled:** 0
- **Status:** — No instances found in data graph

---

