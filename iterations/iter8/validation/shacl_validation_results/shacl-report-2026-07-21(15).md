# SHACL Validation Report

**Run at:** 21/07/2026 16:26:55

## Summary

| | Count |
|---|---|
| Total shapes | 44 |
| ✅ Passing | 31 |
| ❌ Failing | 13 |
| — No data | 0 |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `a-cd__PhotographicDocumentation_shape.ttl` (Manual)
- **Triples sampled:** 54
- **Status:** ❌ 8 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:rights | A photograph must have dct:rights CC BY 4.0. |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:creator | A photograph must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:format | A photograph's dct:format must be exactly one of "image/jpeg" or "image/x-fujifilm-raf" (the PTM/HSH output is a dcat:Distribution, not an acd:PhotographicDocumentation). |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:rights | A photograph must have dct:rights CC BY 4.0. |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:creator | A photograph must have dct:creator rpm-rti:agent-huseyin-erdogan. |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4954-jpg> |  | Node <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4954-jpg> must conform to one or more shapes in [ sh:property [ sh:hasValue Literal("image/jpeg") ; sh:path dct:format ], [ sh:message Literal("A JPEG's measurement collection must group exactly 3 measurements (file-size, width, height).") ; sh:path add:hasMeasurementCollection ; sh:qualifiedMaxCount Literal("1", datatype=xsd:integer) ; sh:qualifiedMinCount Literal("1", datatype=xsd:integer) ; sh:qualifiedValueShape [ sh:property [ sh:maxCount Literal("3", datatype=xsd:integer) ; sh:minCount Literal("3", datatype=xsd:integer) ; sh:path add:hasMeasurement ] ] ] ] , [ sh:property [ sh:hasValue Literal("image/x-fujifilm-raf") ; sh:path dct:format ], [ sh:message Literal("A RAF's measurement collection must group exactly 2 measurements (width, height).") ; sh:path add:hasMeasurementCollection ; sh:qualifiedMaxCount Literal("1", datatype=xsd:integer) ; sh:qualifiedMinCount Literal("1", datatype=xsd:integer) ; sh:qualifiedValueShape [ sh:property [ sh:maxCount Literal("2", datatype=xsd:integer) ; sh:minCount Literal("2", datatype=xsd:integer) ; sh:path add:hasMeasurement ] ] ] ] |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> |  | Node <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> must conform to one or more shapes in [ sh:property [ sh:hasValue Literal("image/jpeg") ; sh:path dct:format ], [ sh:message Literal("A JPEG's measurement collection must group exactly 3 measurements (file-size, width, height).") ; sh:path add:hasMeasurementCollection ; sh:qualifiedMaxCount Literal("1", datatype=xsd:integer) ; sh:qualifiedMinCount Literal("1", datatype=xsd:integer) ; sh:qualifiedValueShape [ sh:property [ sh:maxCount Literal("3", datatype=xsd:integer) ; sh:minCount Literal("3", datatype=xsd:integer) ; sh:path add:hasMeasurement ] ] ] ] , [ sh:property [ sh:hasValue Literal("image/x-fujifilm-raf") ; sh:path dct:format ], [ sh:message Literal("A RAF's measurement collection must group exactly 2 measurements (width, height).") ; sh:path add:hasMeasurementCollection ; sh:qualifiedMaxCount Literal("1", datatype=xsd:integer) ; sh:qualifiedMinCount Literal("1", datatype=xsd:integer) ; sh:qualifiedValueShape [ sh:property [ sh:maxCount Literal("2", datatype=xsd:integer) ; sh:minCount Literal("2", datatype=xsd:integer) ; sh:path add:hasMeasurement ] ] ] ] |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4955-jpg> | dct:isPartOf | A photograph must be part of exactly one dcat:Distribution. |

---

## Measurement

- **URI:** `https://w3id.org/arco/ontology/denotative-description/Measurement`
- **Shape file:** `a-dd__Measurement_shape.ttl` (Manual)
- **Triples sampled:** 50
- **Status:** ❌ 8 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-weblayout> | muapit:value | A measurement must have exactly one muapit:value. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-cpm> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-croporigin> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-nplanes> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-openlime> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-quality> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-type> | add:measurementType | A measurement must have exactly one add:MeasurementType. |
| <https://w3id.org/rupemagna-rti/ontology#meas-RTI-03-ptm-weblayout> | add:measurementType | A measurement must have exactly one add:MeasurementType. |

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `chs__CulturalHeritageProject_shape.ttl` (Manual)
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `chs__CulturalHeritageSurvey_shape.ttl` (Manual)
- **Triples sampled:** 56
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#survey-RTI-03> | acd:isSurveyOn | A survey must be a survey of at least two arco:ArchaeologicalProperty instances (the figure and the site). |

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `chs__EquipmentConfiguration_shape.ttl` (Manual)
- **Triples sampled:** 52
- **Status:** ❌ 4 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#econf-RTI-03> | add:hasMeasurement | Exactly one ISO measurement required. |
| <https://w3id.org/rupemagna-rti/ontology#econf-RTI-03> | add:hasMeasurement | Exactly one exposure-time measurement required. |
| <https://w3id.org/rupemagna-rti/ontology#econf-RTI-03> | add:hasMeasurement | Exactly one f-number measurement required. |
| <https://w3id.org/rupemagna-rti/ontology#econf-RTI-03> | add:hasMeasurement | Exactly one focal-length measurement required. |

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `chs__ObservationCollection_shape.ttl` (Manual)
- **Triples sampled:** 55
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#ocoll-RTI-03> | chs:hasMember | An ObservationCollection must have exactly 48 chs:Observation members. |

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `chs__Observation_shape.ttl` (Manual)
- **Triples sampled:** 38
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#obs-DSCF4954> | chs:hasResult | An Observation must have exactly one acd:PhotographicDocumentation result (the RAF raw capture). |

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `core__AgentRole_shape.ttl` (Manual)
- **Triples sampled:** 28
- **Status:** ✅ Conforms — no violations

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `dcat__DatasetSeries_shape.ttl` (Manual)
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

---

## Dataset

- **URI:** `http://www.w3.org/ns/dcat#Dataset`
- **Shape file:** `dcat__Dataset_shape.ttl` (Manual)
- **Triples sampled:** 54
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#data-RTI-03> | dct:spatial | A dataset must have dct:spatial rpm-rti:site-rupe-magna. |
| <https://w3id.org/rupemagna-rti/ontology#data-RTI-03> | dcat:distribution | A dataset must have at least two dcat:Distribution (JPEG + RAF; PTM optional). |

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `dcat__Distribution_shape.ttl` (Manual)
- **Triples sampled:** 55
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#dist-RTI-03-ptm> | schema:numberOfItems | A distribution must have exactly one schema:numberOfItems. |
| <https://w3id.org/rupemagna-rti/ontology#dist-RTI-03-ptm> |  | Node <https://w3id.org/rupemagna-rti/ontology#dist-RTI-03-ptm> must conform to one or more shapes in [ sh:property [ sh:in ( Literal("image/jpeg") Literal("image/x-fujifilm-raf") ) ; sh:path dct:format ], [ sh:maxInclusive Literal("48", datatype=xsd:integer) ; sh:path schema:numberOfItems ] ] , [ sh:property [ sh:hasValue Literal("1", datatype=xsd:integer) ; sh:path schema:numberOfItems ], [ sh:hasValue Literal("image/x-ptm") ; sh:path dct:format ] ] |

---

## PhotographicDocumentation

- **URI:** `https://w3id.org/arco/ontology/context-description/PhotographicDocumentation`
- **Shape file:** `generated/acd__PhotographicDocumentation.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ❌ 2 violations

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4954-jpg> | acd:hasCaption | Value does not have class xsd:string |
| <https://w3id.org/rupemagna-rti/ontology#photo-DSCF4954-jpg> | acd:digitalFileName | Value does not have class xsd:string |

---

## AgentRole

- **URI:** `https://w3id.org/arco/ontology/core/AgentRole`
- **Shape file:** `generated/acore__AgentRole.shape.ttl` (Auto-generated)
- **Triples sampled:** 28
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
- **Triples sampled:** 26
- **Status:** ✅ Conforms — no violations

---

## ArchaeologicalProperty

- **URI:** `https://w3id.org/arco/ontology/arco/ArchaeologicalProperty`
- **Shape file:** `generated/arco__ArchaeologicalProperty.shape.ttl` (Auto-generated)
- **Triples sampled:** 41
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageProject

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageProject`
- **Shape file:** `generated/chs__CulturalHeritageProject.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## CulturalHeritageSurvey

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#CulturalHeritageSurvey`
- **Shape file:** `generated/chs__CulturalHeritageSurvey.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

---

## Equipment

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Equipment`
- **Shape file:** `generated/chs__Equipment.shape.ttl` (Auto-generated)
- **Triples sampled:** 45
- **Status:** ✅ Conforms — no violations

---

## EquipmentConfiguration

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#EquipmentConfiguration`
- **Shape file:** `generated/chs__EquipmentConfiguration.shape.ttl` (Auto-generated)
- **Triples sampled:** 52
- **Status:** ✅ Conforms — no violations

---

## Hardware

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Hardware`
- **Shape file:** `generated/chs__Hardware.shape.ttl` (Auto-generated)
- **Triples sampled:** 24
- **Status:** ✅ Conforms — no violations

---

## Observation

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Observation`
- **Shape file:** `generated/chs__Observation.shape.ttl` (Auto-generated)
- **Triples sampled:** 38
- **Status:** ✅ Conforms — no violations

---

## ObservationCollection

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#ObservationCollection`
- **Shape file:** `generated/chs__ObservationCollection.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ✅ Conforms — no violations

---

## Result

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Result`
- **Shape file:** `generated/chs__Result.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ✅ Conforms — no violations

---

## Software

- **URI:** `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#Software`
- **Shape file:** `generated/chs__Software.shape.ttl` (Auto-generated)
- **Triples sampled:** 21
- **Status:** ✅ Conforms — no violations

---

## CulturalInstituteOrSite

- **URI:** `http://dati.beniculturali.it/cis/#CulturalInstituteOrSite`
- **Shape file:** `generated/cis__CulturalInstituteOrSite.shape.ttl` (Auto-generated)
- **Triples sampled:** 26
- **Status:** ✅ Conforms — no violations

---

## E52_Time-Span

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E52_Time-Span`
- **Shape file:** `generated/crm__E52_Time-Span.shape.ttl` (Auto-generated)
- **Triples sampled:** 50
- **Status:** ✅ Conforms — no violations

---

## E7_Activity

- **URI:** `http://www.cidoc-crm.org/cidoc-crm/E7_Activity`
- **Shape file:** `generated/crm__E7_Activity.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

---

## D10_Software_Execution

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D10_Software_Execution`
- **Shape file:** `generated/crmdig__D10_Software_Execution.shape.ttl` (Auto-generated)
- **Triples sampled:** 48
- **Status:** ✅ Conforms — no violations

---

## D2_Digitization_Process

- **URI:** `http://www.cidoc-crm.org/extensions/CRMdig/D2_Digitization_Process`
- **Shape file:** `generated/crmdig__D2_Digitization_Process.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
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
- **Triples sampled:** 54
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#data-RTI-03> | dct:spatial | Value does not have class arco:ArchaeologicalProperty |

---

## DatasetSeries

- **URI:** `http://www.w3.org/ns/dcat#DatasetSeries`
- **Shape file:** `generated/dcat__DatasetSeries.shape.ttl` (Auto-generated)
- **Triples sampled:** 56
- **Status:** ✅ Conforms — no violations

---

## Distribution

- **URI:** `http://www.w3.org/ns/dcat#Distribution`
- **Shape file:** `generated/dcat__Distribution.shape.ttl` (Auto-generated)
- **Triples sampled:** 55
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#dist-RTI-03-ptm> | dct:spatial | Value does not have class arco:ArchaeologicalProperty |

---

## Person

- **URI:** `http://xmlns.com/foaf/0.1/Person`
- **Shape file:** `generated/foaf__Person.shape.ttl` (Auto-generated)
- **Triples sampled:** 9
- **Status:** ✅ Conforms — no violations

---

## Geometry

- **URI:** `http://www.opengis.net/ont/geosparql#Geometry`
- **Shape file:** `generated/geosparql__Geometry.shape.ttl` (Auto-generated)
- **Triples sampled:** 4
- **Status:** ✅ Conforms — no violations

---

## RTIFitting

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIFitting`
- **Shape file:** `generated/rpm-rti__RTIFitting.shape.ttl` (Auto-generated)
- **Triples sampled:** 48
- **Status:** ✅ Conforms — no violations

---

## RTIMethod

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIMethod`
- **Shape file:** `generated/rpm-rti__RTIMethod.shape.ttl` (Auto-generated)
- **Triples sampled:** 8
- **Status:** ✅ Conforms — no violations

---

## RTIModel

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RTIModel`
- **Shape file:** `generated/rpm-rti__RTIModel.shape.ttl` (Auto-generated)
- **Triples sampled:** 54
- **Status:** ✅ Conforms — no violations

---

## RockArtFigure

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtFigure`
- **Shape file:** `generated/rpm-rti__RockArtFigure.shape.ttl` (Auto-generated)
- **Triples sampled:** 45
- **Status:** ✅ Conforms — no violations

---

## RockArtSite

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtSite`
- **Shape file:** `generated/rpm-rti__RockArtSite.shape.ttl` (Auto-generated)
- **Triples sampled:** 26
- **Status:** ✅ Conforms — no violations

---

## TimeInterval

- **URI:** `https://w3id.org/italia/onto/TI/TimeInterval`
- **Shape file:** `generated/tiapit__TimeInterval.shape.ttl` (Auto-generated)
- **Triples sampled:** 50
- **Status:** ✅ Conforms — no violations

---

## RockArtFigure

- **URI:** `https://w3id.org/rupemagna-rti/ontology#RockArtFigure`
- **Shape file:** `rpm-rti__RockArtFigure_shape.ttl` (Manual)
- **Triples sampled:** 45
- **Status:** ❌ 1 violation

### Violations

| Focus Node | Path | Message |
|---|---|---|
| <https://w3id.org/rupemagna-rti/ontology#fig-F02> | dct:identifier | A rock art figure's dct:identifier must match "FNN" (e.g. "F01"). |

---

