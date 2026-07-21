# Competency Questions — Rupe Magna RTI Application Profile v1.4

A CQ set designed to **discriminate** v1.4's design decisions: each question is
chosen so that it would return the wrong answer (or nothing) if the corresponding
feature from the iter2→iter3 changelog were missing. Generic CHS-ODP questions that
any survey ontology answers are kept only where they still bind against real v1.4
terms; everything else targets the CRM alignment, the CHAD-AP process module,
provenance inference, the equipment/software split, reified roles, the layered
measurement model, and the DCAT publication bridge.

## Conventions

Two questions rely on **entailment** and are marked ⚙:
- subclass entailment — instances typed `rpm-rti:RTISurvey` must be recognised as
  `chs:CulturalHeritageSurvey` / `crmdig:D2_Digitization_Process`;
- the `rpm-rti:derivedFrom` property chain `(L11i_was_output_of ∘ L10_had_input)`.

Run against a materialised graph (or an OWL-RL reasoner). Reasoner-free rewrites are
noted inline where they matter.

Prepend these prefixes to every query:

```sparql
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX chs:     <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl/#>
PREFIX acd:     <https://w3id.org/arco/ontology/context-description/>
PREFIX add:     <https://w3id.org/arco/ontology/denotative-description/>
PREFIX acore:   <https://w3id.org/arco/ontology/core/>
PREFIX arco:    <https://w3id.org/arco/ontology/arco/>
PREFIX roapit:  <https://w3id.org/italia/onto/RO/>
PREFIX muapit:  <https://w3id.org/italia/onto/MU/>
PREFIX tiapit:  <https://w3id.org/italia/onto/TI/>
PREFIX crm:     <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX crmsci:  <http://www.cidoc-crm.org/extensions/crmsci/>
PREFIX dcat:    <http://www.w3.org/ns/dcat#>
PREFIX dct:     <http://purl.org/dc/terms/>
PREFIX schema:  <https://schema.org/>
PREFIX geo:     <http://www.w3.org/2003/01/geo/wgs84_pos#>
PREFIX foaf:    <http://xmlns.com/foaf/0.1/>
PREFIX aat:     <http://vocab.getty.edu/aat/>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf:     <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
```

---

## Group A — Survey, target, method/technique

### CQ-A1 — Which rock-art figure did a given RTI survey document? ⚙
*Exercises §1/§9: survey→target via `acd:isSurveyOn`, with the D2 fallback `crmdig:L1_digitized`; target is the `arco:ArchaeologicalProperty` bridge (both CulturalProperty and FeatureOfInterest). Supersedes old CQ1.*

```sparql
SELECT ?surveyLabel ?figureLabel ?figureId
WHERE {
  ?survey a chs:CulturalHeritageSurvey ; rdfs:label ?surveyLabel .
  { ?survey acd:isSurveyOn ?figure } UNION { ?survey crmdig:L1_digitized ?figure }
  ?figure a arco:ArchaeologicalProperty ; rdfs:label ?figureLabel .
  OPTIONAL { ?figure dct:identifier ?figureId }
}
ORDER BY ?surveyLabel
```

### CQ-A2 — Which *procedure* (E29) **and** which *technique* (E55) characterise an acquisition?
*Exercises §3 dual method typing: the changelog's headline claim that `chs:useMethod`→`rpm-rti:RTIMethod` (P33/E29) is paralleled by `crm:P32_used_general_technique`→`rpm-rti:tech-rti` (E55). A survey ontology without the CHAD-AP dual typing returns only one column. Supersedes old CQ2.*

```sparql
SELECT ?surveyLabel ?methodLabel ?techniqueLabel
WHERE {
  ?survey a chs:CulturalHeritageSurvey ; rdfs:label ?surveyLabel .
  OPTIONAL { ?survey chs:useMethod ?m .                 ?m rdfs:label ?methodLabel }
  OPTIONAL { ?survey crm:P32_used_general_technique ?t . ?t rdfs:label ?techniqueLabel }
}
ORDER BY ?surveyLabel
```

---

## Group B — Observations & the single-result semantics

### CQ-B1 — Which observations belong to a session, and what single RAF result does each yield?
*Exercises §4: the survey→observation path now runs through the collection (`hasObservationCollection`→`hasMember`), and each `chs:Observation` yields exactly one `chs:hasResult`. Supersedes old CQ3.*

```sparql
SELECT ?surveyLabel ?observationLabel ?rafResultLabel
WHERE {
  ?survey a chs:CulturalHeritageSurvey ; rdfs:label ?surveyLabel ;
          chs:hasObservationCollection ?ocoll .
  ?ocoll  chs:hasMember ?obs .
  ?obs    rdfs:label ?observationLabel .
  OPTIONAL { ?obs chs:hasResult ?raf . ?raf rdfs:label ?rafResultLabel }
}
ORDER BY ?surveyLabel ?observationLabel
```

### CQ-B2 — Confirm the JPEG is a *derivative*, not a sibling result of the exposure. ⚙
*Exercises §4 directly: the model's correctness hinges on the RAF being the observation's result while the JPEG is the output of `rpm-rti:RAWDevelopment`. This CQ should return, per observation, its RAF result AND the developed image that `derivedFrom` it — and the developed image must NOT appear as a `chs:hasResult` of the observation.*

```sparql
SELECT ?observationLabel ?rafLabel ?developedLabel
WHERE {
  ?obs a chs:Observation ; rdfs:label ?observationLabel ;
       chs:hasResult ?raf .
  ?raf rdfs:label ?rafLabel .
  OPTIONAL {
    ?developed rpm-rti:derivedFrom ?raw .
    ?raw ^chs:hasResult ?ocoll . ?ocoll chs:hasMember ?obs .
    ?developed a rpm-rti:DevelopedImageSet ; rdfs:label ?developedLabel .
    FILTER NOT EXISTS { ?obs chs:hasResult ?developed }
  }
}
ORDER BY ?observationLabel
```

---

## Group C — Reified agents & role classes

### CQ-C1 — Which agent carried out each activity, in which typed role?
*Exercises §7: `acore:hasAgentRole` now sits on `crm:E7_Activity` (not just the survey), `acore:hasAgent` replaces `roapit:isRoleOf`, and `roapit:withRole` points at a `roapit:Role` **class** (PhotographerRole/AnalystRole) rather than a string literal. Supersedes old CQ4.*

```sparql
SELECT ?activityLabel ?agentName ?roleLabel ?roleClass
WHERE {
  ?activity a crm:E7_Activity ; rdfs:label ?activityLabel ;
            acore:hasAgentRole ?ar .
  ?ar acore:hasAgent ?agent ; roapit:withRole ?role .
  ?agent foaf:name ?agentName .
  ?role  rdfs:label ?roleLabel ; a ?roleClass .
  FILTER (?roleClass IN (rpm-rti:PhotographerRole, rpm-rti:AnalystRole))
}
ORDER BY ?activityLabel ?agentName
```

### CQ-C2 — Does role assignment reach the *processing* stages, not just acquisition?
*Exercises the §7 domain broadening specifically: retrieve roles attached to `crmdig:D10_Software_Execution` activities. Empty result here means the broadening from survey→E7_Activity is not being used by the data.*

```sparql
SELECT ?executionLabel ?roleLabel ?agentName
WHERE {
  ?exec a crmdig:D10_Software_Execution ; rdfs:label ?executionLabel ;
        acore:hasAgentRole ?ar .
  ?ar roapit:withRole ?role ; acore:hasAgent ?agent .
  ?role rdfs:label ?roleLabel .
  ?agent foaf:name ?agentName .
}
ORDER BY ?executionLabel
```

---

## Group D — Equipment / software split & exposure parameters

### CQ-D1 — Which hardware **and** which software were used across a session's pipeline?
*Exercises §5: the new `chs:Hardware` / `chs:Software` split under `chs:Equipment`, plus the process-module distinction between hardware on the acquisition (`crm:P16_used_specific_object` / `rpm-rti:usedDevice`, a D8 device) and software on each execution (`crmdig:L23_used_software_or_firmware` / `rpm-rti:usedSoftware`, a D14). A hardware-only ontology (iter2) cannot populate the software column. Supersedes old CQ5.*

```sparql
SELECT DISTINCT ?activityLabel ?resourceLabel ?resourceKind
WHERE {
  ?activity a crm:E7_Activity ; rdfs:label ?activityLabel .
  {
    ?activity crm:P16_used_specific_object|rpm-rti:usedDevice ?res .
    ?res a chs:Hardware ; rdfs:label ?resourceLabel .
    BIND("hardware" AS ?resourceKind)
  } UNION {
    ?activity crmdig:L23_used_software_or_firmware|rpm-rti:usedSoftware ?res .
    ?res a chs:Software ; rdfs:label ?resourceLabel .
    BIND("software" AS ?resourceKind)
  }
}
ORDER BY ?activityLabel ?resourceKind
```

### CQ-D2 — Which exposure parameters (ISO, aperture, shutter, focal length) characterise a session, with value and unit?
*Exercises §5/§6: `chs:EquipmentConfiguration` is itself an `add:MeasurementCollection` grouping the four exposure measurements directly via `add:hasMeasurement`; value is `muapit:value` (MU ns), unit via `muapit:hasMeasurementUnit`. Supersedes old CQ8.*

```sparql
SELECT ?configLabel ?paramTypeLabel ?paramValue ?unitLabel
WHERE {
  ?config a chs:EquipmentConfiguration ; rdfs:label ?configLabel ;
          add:hasMeasurement ?meas .
  ?meas add:measurementType ?ptype ; muapit:value ?paramValue .
  ?ptype rdfs:label ?paramTypeLabel .
  OPTIONAL { ?meas muapit:hasMeasurementUnit ?u . ?u rdfs:label ?unitLabel }
}
ORDER BY ?configLabel ?paramTypeLabel
```

---

## Group E — Layered measurement model

### CQ-E1 — Which per-image measurements (file size, width, height) does a given photograph carry?
*Exercises §5: `add:hasMeasurementCollection` is now narrowed to `acd:PhotographicDocumentation` — this is the *image-level* tier, distinct from the session-level exposure tier of CQ-D2. Distinguishing the two tiers is a v1.4-specific test.*

```sparql
SELECT ?photoLabel ?paramTypeLabel ?value ?unitLabel
WHERE {
  ?photo a acd:PhotographicDocumentation ; rdfs:label ?photoLabel ;
         add:hasMeasurementCollection ?mc .
  ?mc add:hasMeasurement ?meas .
  ?meas add:measurementType ?ptype ; muapit:value ?value .
  ?ptype rdfs:label ?paramTypeLabel .
  OPTIONAL { ?meas muapit:hasMeasurementUnit ?u . ?u rdfs:label ?unitLabel }
}
ORDER BY ?photoLabel ?paramTypeLabel
```

### CQ-E2 — Which PTM/RTI header parameters (crop origin, n-planes, open flag) are recorded, and on what? ⚠
*Exercises §6's three new `mtype-ptm-*` types. **Surfaces a gap** — see "Gaps" below: the profile narrows `add:hasMeasurementCollection` to `PhotographicDocumentation`, so there is no profiled path attaching these header measurements to the `rpm-rti:RTIModel` / `-ptm` distribution. The query is written attachment-agnostically and will bind only if the data (or a fixed TBox) provides a link.*

```sparql
SELECT ?carrierLabel ?paramTypeLabel ?value
WHERE {
  VALUES ?ptype { rpm-rti:mtype-ptm-crop-origin
                  rpm-rti:mtype-ptm-nplanes
                  rpm-rti:mtype-ptm-open }
  ?meas add:measurementType ?ptype ; muapit:value ?value .
  ?ptype rdfs:label ?paramTypeLabel .
  OPTIONAL {
    ?coll add:hasMeasurement ?meas .
    ?carrier (add:hasMeasurementCollection|^rpm-rti:isDistributedAs)? ?coll .
    ?carrier rdfs:label ?carrierLabel .
  }
}
ORDER BY ?carrierLabel ?paramTypeLabel
```

---

## Group F — CHAD-AP process module & provenance

### CQ-F1 — What is the processing chain of a session: which execution produced which data object from which input?
*Exercises §3: the `L10_had_input` / `L11_had_output` spine over `crmdig:D10_Software_Execution`. This is the core new structure iter2 had no equivalent of.*

```sparql
SELECT ?executionLabel ?inputLabel ?outputLabel ?softwareLabel
WHERE {
  ?exec a crmdig:D10_Software_Execution ; rdfs:label ?executionLabel ;
        crmdig:L10_had_input ?in ; crmdig:L11_had_output ?out .
  ?in  rdfs:label ?inputLabel .
  ?out rdfs:label ?outputLabel .
  OPTIONAL { ?exec crmdig:L23_used_software_or_firmware ?sw . ?sw rdfs:label ?softwareLabel }
}
ORDER BY ?executionLabel
```

### CQ-F2 — From which raw capture set is a given RTI model derived (transitively)? ⚙
*Exercises §3's property-chain inference directly: `rpm-rti:derivedFrom` should chain `RTIModel → DevelopedImageSet → RawCaptureSet`. If the reasoner (or materialisation) is off, this returns nothing — which is itself the test that the chain axiom is doing work.*

```sparql
SELECT ?modelLabel ?ancestorLabel ?ancestorType
WHERE {
  ?model a rpm-rti:RTIModel ; rdfs:label ?modelLabel ;
         rpm-rti:derivedFrom+ ?ancestor .
  ?ancestor rdfs:label ?ancestorLabel ; a ?ancestorType .
  FILTER (?ancestorType IN (rpm-rti:DevelopedImageSet, rpm-rti:RawCaptureSet))
}
ORDER BY ?modelLabel ?ancestorLabel
```
*Reasoner-free variant: replace `rpm-rti:derivedFrom+` with the explicit walk*
`(crmdig:L11i_was_output_of/crmdig:L10_had_input)+`.

### CQ-F3 — Full lineage of an RTI model back to the physical figure, with actors and software. ⚙
*Integrative provenance CQ spanning §2/§3/§7: figure → digitised-by acquisition → raw set → derivation chain → model, annotated with who carried out the acquisition and which software fitted the model. This is the flagship "does the whole CHAD-AP spine connect end to end?" question.*

```sparql
SELECT ?figureLabel ?acquisitionLabel ?photographerName ?modelLabel ?fittingSoftwareLabel
WHERE {
  ?acq a crmdig:D2_Digitization_Process ; rdfs:label ?acquisitionLabel ;
       crmdig:L1_digitized ?figure ;
       crmdig:L11_had_output ?raw .
  ?figure rdfs:label ?figureLabel .
  OPTIONAL {
    ?acq acore:hasAgentRole ?ar . ?ar acore:hasAgent ?ag . ?ag foaf:name ?photographerName .
  }
  ?model a rpm-rti:RTIModel ; rpm-rti:derivedFrom+ ?raw ; rdfs:label ?modelLabel .
  OPTIONAL {
    ?fitting a rpm-rti:RTIFitting ; crmdig:L11_had_output ?model ;
             crmdig:L23_used_software_or_firmware ?sw .
    ?sw rdfs:label ?fittingSoftwareLabel .
  }
}
ORDER BY ?figureLabel
```

### CQ-F4 — Can every activity of one acquisition session be enumerated uniformly as `crm:E7_Activity`, with its `aat` type?
*Exercises §2 (the point of the CRM alignment) together with §3. Acquisition (D2) and all processing steps (D10) should be reachable as `E7_Activity` and carry a `crm:P2_has_type` AAT code (data processing / modelling / saving). Tests whether the alignment actually enables cross-stage abstraction. Executions are gathered through the shared data-object chain, since there is no direct session→step link (see Gaps).*

```sparql
SELECT DISTINCT ?activityLabel ?activityClass ?aatType
WHERE {
  ?acq a crmdig:D2_Digitization_Process ; crmdig:L11_had_output ?seed .
  {
    BIND(?acq AS ?activity)
  } UNION {
    ?obj rpm-rti:derivedFrom* ?seed .
    ?activity crmdig:L11_had_output ?obj .
    ?activity a crmdig:D10_Software_Execution .
  }
  ?activity a ?activityClass ; rdfs:label ?activityLabel .
  FILTER (?activityClass IN (rpm-rti:RTISurvey, rpm-rti:RAWDevelopment,
                             rpm-rti:RTIFitting, rpm-rti:RTIExport))
  OPTIONAL { ?activity crm:P2_has_type ?aatType }
}
ORDER BY ?activityLabel
```

### CQ-F5 — When did each pipeline activity run (time-spans)?
*Exercises the process-module temporal axes: `crm:P4_has_time-span`→E52 with `P82a/P82b`, and the survey's own `chs:hasTemporalScope`→`tiapit:TimeInterval` (start/end). Tests that the CHAD-AP time-span carrier is populated on activities, not only on the survey scope.*

```sparql
SELECT ?activityLabel ?begin ?end
WHERE {
  ?activity a crm:E7_Activity ; rdfs:label ?activityLabel .
  {
    ?activity crm:P4_has_time-span ?ts .
    OPTIONAL { ?ts crm:P82a_begin_of_the_begin ?begin }
    OPTIONAL { ?ts crm:P82b_end_of_the_end     ?end }
  } UNION {
    ?activity chs:hasTemporalScope ?ti .
    OPTIONAL { ?ti tiapit:startTime ?begin }
    OPTIONAL { ?ti tiapit:endTime   ?end }
  }
}
ORDER BY ?begin ?activityLabel
```

---

## Group G — DCAT publication bridge & spatial structure

### CQ-G1 — How is each data object published — which distribution, format, and item count?
*Exercises §8 and the DCAT layer: `rpm-rti:isDistributedAs` (D9→Distribution), `dct:format`, `schema:numberOfItems`. Reformulates old CQ7's intent ("relate outputs to acquisition") onto the actual v1.4 publication path.*

```sparql
SELECT ?objectLabel ?objectType ?distLabel ?format ?nItems
WHERE {
  ?obj a crmdig:D9_Data_Object ; rdfs:label ?objectLabel ;
       rpm-rti:isDistributedAs ?dist .
  OPTIONAL { ?obj a ?objectType .
             FILTER (?objectType IN (rpm-rti:RawCaptureSet, rpm-rti:DevelopedImageSet, rpm-rti:RTIModel)) }
  ?dist rdfs:label ?distLabel .
  OPTIONAL { ?dist dct:format ?format }
  OPTIONAL { ?dist schema:numberOfItems ?nItems }
}
ORDER BY ?objectLabel
```

### CQ-G2 — Which acquisition datasets make up a figure's series, and how many files does each distribution hold?
*Exercises the DCAT dataset/series structure: `dcat:DatasetSeries` (F01–F11), `dcat:inSeries`/`seriesMember`, `dcat:distribution`, `schema:numberOfItems` (48 for jpg/raf, 1 for ptm).*

```sparql
SELECT ?seriesLabel ?datasetLabel ?distLabel ?nItems
WHERE {
  ?series a dcat:DatasetSeries ; rdfs:label ?seriesLabel .
  ?dataset dcat:inSeries ?series ; rdfs:label ?datasetLabel .
  OPTIONAL {
    ?dataset dcat:distribution ?dist .
    ?dist rdfs:label ?distLabel .
    OPTIONAL { ?dist schema:numberOfItems ?nItems }
  }
}
ORDER BY ?seriesLabel ?datasetLabel
```

### CQ-G3 — Where is a rock-art figure located, and which site is it part of?
*Exercises §9: the new CRM-typed `rpm-rti:RockArtFigure` / `rpm-rti:RockArtSite`, `geo:lat/long/alt` on the figure, and `arco:isPartOf` to the park/site.*

```sparql
SELECT ?figureLabel ?lat ?long ?alt ?siteLabel
WHERE {
  ?figure a arco:ArchaeologicalProperty ; rdfs:label ?figureLabel .
  OPTIONAL { ?figure geo:lat ?lat }
  OPTIONAL { ?figure geo:long ?long }
  OPTIONAL { ?figure geo:alt ?alt }
  OPTIONAL { ?figure arco:isPartOf ?site . ?site rdfs:label ?siteLabel }
}
ORDER BY ?figureLabel
```

### CQ-G4 — Which renderings were produced from a given RTI model? ⚠
*Exercises §3's explicit model-vs-rendering distinction (`rpm-rti:RTIRendering` ≠ `rpm-rti:RTIModel`). **Surfaces a gap**: the TBox provides no dedicated `renderedFrom` property, so this only works if a rendering is the `L11_had_output` of a D10 that took the model as `L10_had_input` (hence `derivedFrom`). If your data has renderings, decide whether an explicit link is warranted.*

```sparql
SELECT ?modelLabel ?renderingLabel
WHERE {
  ?model a rpm-rti:RTIModel ; rdfs:label ?modelLabel .
  ?rendering a rpm-rti:RTIRendering ; rpm-rti:derivedFrom+ ?model ;
             rdfs:label ?renderingLabel .
}
ORDER BY ?modelLabel
```

---

## Coverage matrix (CQ → changelog feature)

| Feature (changelog §) | CQs |
|---|---|
| §2 CRM/CRMdig alignment (retrieval by superclass) | A2, C1, D1, F4 |
| §3 Process module: L10/L11 chain | B2, F1, F3, F4 |
| §3 `derivedFrom` property-chain inference | B2, F2, F3, G4 |
| §3 Dual method/technique typing | A2 |
| §3 Model vs rendering distinction | G4 |
| §4 One-result (RAF) semantics | B1, B2 |
| §5 Hardware/Software split | D1 |
| §5 Config-as-MeasurementCollection; per-image tier | D2, E1 |
| §6 CRM-aligned measurement + 3 PTM header types | E2 |
| §7 Reified role on any E7_Activity; role classes | C1, C2 |
| §8 Annotation-only metadata; `dct:format`; DCAT | G1, G2 |
| §9 RockArtSite/Figure, geo, isPartOf | A1, G3 |
| Time-spans (CHAD-AP) | F5 |

---

## Gaps this set deliberately surfaces

1. **Interpretation layer (old CQ6) is unmodelled.** `chs:Interpretation` is declared
   but no `basedOn`/`supports` property connects it to observations or claims. Either
   add the links (e.g. a `crmsci`-grounded `basedOn`, and an
   `E13_Attribute_Assignment` for claims) or drop the interpretation CQ from the suite.

2. **PTM header measurements have no attachment point (CQ-E2 ⚠).** §5 narrowed
   `add:hasMeasurementCollection` to `acd:PhotographicDocumentation`, yet §6 added the
   three `mtype-ptm-*` types describing the *model/output* file. There is no profiled
   path from `rpm-rti:RTIModel` (or the `-ptm` distribution) to a measurement
   collection. Consider re-broadening the domain, adding a dedicated property, or
   attaching header params to the `-ptm` `dcat:Distribution`.

3. **No direct session→processing-step link (CQ-F4).** Processing executions are
   reachable from the acquisition only by walking the data-object chain. That is
   sound, but if enumerating "all steps of session X" is a frequent query, a shortcut
   (e.g. a `dul:hasComponent`-style property, or `crm:P9_consists_of` over a bounding
   activity) would make the CQ ergonomic rather than path-dependent.

4. **No explicit `renderedFrom` (CQ-G4 ⚠).** The model/rendering split is asserted at
   the class level but leans entirely on `derivedFrom` at the instance level. A named
   sub-property of `P138_represents`/`derivedFrom` would make renderings first-class.
