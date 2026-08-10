# Competency Questions Report

**Generated:** 21/07/2026 10:18:53  
**Last full run:** 21/07/2026 10:18:51

## Summary

| | Count |
|---|---|
| Total CQs | 10 |
| ✅ With results | 4 |
| ⚠️ No results / Error | 6 |
| ❌ No query | 0 |

---

## CQ1 — Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest? v1.4 notes: - survey→target link is acd:isSurveyOn (context-description ns), NOT chs:isSurveyOn. - RTISurvey ⊑ crmdig:D2_Digitization_Process, so the acquisition also exposes the target via crmdig:L1_digitized; both paths are unioned for robustness. - the target is always an arco:ArchaeologicalProperty, itself ⊑ chs:CulturalProperty AND ⊑ chs:FeatureOfInterest (the profile's central bridge).

**Question:** Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest? v1.4 notes: - survey→target link is acd:isSurveyOn (context-description ns), NOT chs:isSurveyOn. - RTISurvey ⊑ crmdig:D2_Digitization_Process, so the acquisition also exposes the target via crmdig:L1_digitized; both paths are unioned for robustness. - the target is always an arco:ArchaeologicalProperty, itself ⊑ chs:CulturalProperty AND ⊑ chs:FeatureOfInterest (the profile's central bridge).

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX acd:    <https://w3id.org/arco/ontology/context-description/>
PREFIX crmdig: <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?targetLabel
WHERE {
    ?survey a chs:CulturalHeritageSurvey ;
            rdfs:label ?surveyLabel .

    { ?survey acd:isSurveyOn      ?target . }
    UNION
    { ?survey crmdig:L1_digitized ?target . }

    ?target rdfs:label ?targetLabel .
}
ORDER BY ?surveyLabel
```

---

## CQ2 — Which method or investigation technique was adopted in a specific survey or investigation activity? v1.4 notes: - property is chs:useMethod (⊑ crm:P33), NOT chs:usesMethod. - the RTI procedure individual is an rpm-rti:RTIMethod (⊑ chs:Method). - an E55 technique (rpm-rti:tech-rti) is also available via crm:P32; add a UNION on P32 if you also want the technique typing.

**Question:** Which method or investigation technique was adopted in a specific survey or investigation activity? v1.4 notes: - property is chs:useMethod (⊑ crm:P33), NOT chs:usesMethod. - the RTI procedure individual is an rpm-rti:RTIMethod (⊑ chs:Method). - an E55 technique (rpm-rti:tech-rti) is also available via crm:P32; add a UNION on P32 if you also want the technique typing.

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:   <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?methodLabel
WHERE {
    ?survey  a chs:CulturalHeritageSurvey ;
             rdfs:label     ?surveyLabel ;
             chs:useMethod  ?method .
    ?method  rdfs:label     ?methodLabel .
}
ORDER BY ?surveyLabel
```

---

## CQ3 — Which observations were produced during a given survey or investigation activity? v1.4 notes: - there is no chs:hasObservation. A survey reaches its 48 Observations through the ObservationCollection: chs:hasObservationCollection → chs:hasMember. - an Observation yields ONE result via chs:hasResult (the RAF acd:PhotographicDocumentation); the JPEG is a downstream derivative of rpm-rti:RAWDevelopment, not a sibling result.

**Question:** Which observations were produced during a given survey or investigation activity? v1.4 notes: - there is no chs:hasObservation. A survey reaches its 48 Observations through the ObservationCollection: chs:hasObservationCollection → chs:hasMember. - an Observation yields ONE result via chs:hasResult (the RAF acd:PhotographicDocumentation); the JPEG is a downstream derivative of rpm-rti:RAWDevelopment, not a sibling result.

**Status:** 2202 results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?observationLabel ?resultLabel
WHERE {
    ?survey      a chs:CulturalHeritageSurvey ;
                 rdfs:label                 ?surveyLabel ;
                 chs:hasObservationCollection ?ocoll .
    ?ocoll       chs:hasMember              ?observation .
    ?observation rdfs:label                 ?observationLabel .

    OPTIONAL {
        ?observation chs:hasResult ?result .
        ?result      rdfs:label    ?resultLabel .
    }
}
ORDER BY ?surveyLabel ?observationLabel
```

---

## CQ4 — Which experts participated in the survey or investigation activity, and with which roles? v1.4 notes: - the AgentRole vocabulary is ArCo core (acore: = https://w3id.org/arco/ontology/core/), NOT the italia core namespace. - AgentRole→person is acore:hasAgent (NOT core:isRoleOf); AgentRole→role is roapit:withRole. - acore:hasAgentRole is declared on crm:E7_Activity, so the RTISurvey (a D2 acquisition) and the D10 executions can each carry a role; querying the survey covers the acquisition. - person name is exposed via foaf:name (declared as annotation property in the profile).

**Question:** Which experts participated in the survey or investigation activity, and with which roles? v1.4 notes: - the AgentRole vocabulary is ArCo core (acore: = https://w3id.org/arco/ontology/core/), NOT the italia core namespace. - AgentRole→person is acore:hasAgent (NOT core:isRoleOf); AgentRole→role is roapit:withRole. - acore:hasAgentRole is declared on crm:E7_Activity, so the RTISurvey (a D2 acquisition) and the D10 executions can each carry a role; querying the survey covers the acquisition. - person name is exposed via foaf:name (declared as annotation property in the profile).

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:     <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX acore:  <https://w3id.org/arco/ontology/core/>
PREFIX roapit: <https://w3id.org/italia/onto/RO/>
PREFIX foaf:   <http://xmlns.com/foaf/0.1/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?agentName ?roleLabel
WHERE {
    ?survey    a chs:CulturalHeritageSurvey ;
               rdfs:label         ?surveyLabel ;
               acore:hasAgentRole ?agentRole .
    ?agentRole acore:hasAgent     ?agent ;
               roapit:withRole    ?role .
    ?agent     foaf:name          ?agentName .
    ?role      rdfs:label         ?roleLabel .
}
ORDER BY ?surveyLabel ?agentName
```

---

## CQ5 — Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity? v1.4 notes: - property names unchanged (chs:usesEquipmentConfiguration, chs:usesEquipment); only the chs: namespace was corrected. - the EquipmentConfiguration is also an add:MeasurementCollection carrying the 4 exposure measurements (see CQ8); its Hardware is linked via chs:usesEquipment.

**Question:** Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity? v1.4 notes: - property names unchanged (chs:usesEquipmentConfiguration, chs:usesEquipment); only the chs: namespace was corrected. - the EquipmentConfiguration is also an add:MeasurementCollection carrying the 4 exposure measurements (see CQ8); its Hardware is linked via chs:usesEquipment.

**Status:** 48 results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs: <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?equipmentLabel ?configLabel
WHERE {
    ?survey a chs:CulturalHeritageSurvey ;
            rdfs:label                      ?surveyLabel ;
            chs:usesEquipmentConfiguration  ?config .
    ?config rdfs:label                      ?configLabel .

    OPTIONAL {
        ?config chs:usesEquipment ?equipment .
        ?equipment rdfs:label     ?equipmentLabel .
    }
}
ORDER BY ?surveyLabel ?equipmentLabel
```

---

## CQ6 — What interpretations or claims are supported by the observations produced during a survey? !!! NOT COVERED BY rupemagna-rti 1.4 !!! The profile declares chs:Interpretation (⊑ crmsci:S6_Data_Evaluation) but does NOT profile any interpretation→observation link (no chs:basedOn) nor an interpretation→claim link (no chs:supports). RTI acquisition is modelled directly as a survey/digitisation pipeline, not as interpretation (see the comment on acd:PhotoInterpretationRendering). To restore this CQ you must first add to the ontology, e.g.: rpm-rti:basedOn  a owl:ObjectProperty ; rdfs:subPropertyOf crmsci:O8_observed ;   # or a suitable S6→S4 link rdfs:domain chs:Interpretation ; rdfs:range chs:Observation . rpm-rti:supports a owl:ObjectProperty ; rdfs:domain chs:Interpretation ; rdfs:range crm:E13_Attribute_Assignment . Best-effort placeholder: enumerate any Interpretation individuals currently present. (Returns empty against the standard v1.4 example data.)

**Question:** What interpretations or claims are supported by the observations produced during a survey? !!! NOT COVERED BY rupemagna-rti 1.4 !!! The profile declares chs:Interpretation (⊑ crmsci:S6_Data_Evaluation) but does NOT profile any interpretation→observation link (no chs:basedOn) nor an interpretation→claim link (no chs:supports). RTI acquisition is modelled directly as a survey/digitisation pipeline, not as interpretation (see the comment on acd:PhotoInterpretationRendering). To restore this CQ you must first add to the ontology, e.g.: rpm-rti:basedOn  a owl:ObjectProperty ; rdfs:subPropertyOf crmsci:O8_observed ;   # or a suitable S6→S4 link rdfs:domain chs:Interpretation ; rdfs:range chs:Observation . rpm-rti:supports a owl:ObjectProperty ; rdfs:domain chs:Interpretation ; rdfs:range crm:E13_Attribute_Assignment . Best-effort placeholder: enumerate any Interpretation individuals currently present. (Returns empty against the standard v1.4 example data.)

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?interpretationLabel ?observationLabel
WHERE {
    ?interpretation a chs:Interpretation ;
                    rdfs:label ?interpretationLabel .

    # No profiled link yet — left OPTIONAL so the query does not silently break
    # once a basedOn-style property is introduced.
    OPTIONAL {
        ?interpretation ?basedOn ?observation .
        ?observation a chs:Observation ;
                     rdfs:label ?observationLabel .
    }
}
ORDER BY ?interpretationLabel
```

---

## CQ7 — How are post-processed outputs (developed image sets, RTI models, renderings, published distributions) related to the underlying acquisition activity? v1.4 notes: - chs:Observation / chs:produces are the wrong spine here. The processing chain lives in the Process Module: a crmdig:D2 acquisition L11_had_output the RawCaptureSet, then D10 software executions (RAWDevelopment, RTIFitting, RTIExport) chain via L10/L11. - rpm-rti:derivedFrom is the shortcut over (L11i_was_output_of ∘ L10_had_input), so every downstream data object is derivedFrom the raw set (requires the property-chain entailment). - each data object is published through rpm-rti:isDistributedAs → dcat:Distribution.

**Question:** How are post-processed outputs (developed image sets, RTI models, renderings, published distributions) related to the underlying acquisition activity? v1.4 notes: - chs:Observation / chs:produces are the wrong spine here. The processing chain lives in the Process Module: a crmdig:D2 acquisition L11_had_output the RawCaptureSet, then D10 software executions (RAWDevelopment, RTIFitting, RTIExport) chain via L10/L11. - rpm-rti:derivedFrom is the shortcut over (L11i_was_output_of ∘ L10_had_input), so every downstream data object is derivedFrom the raw set (requires the property-chain entailment). - each data object is published through rpm-rti:isDistributedAs → dcat:Distribution.

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:   <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX dcat:    <http://www.w3.org/ns/dcat#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf:     <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?acquisitionLabel ?outputLabel ?outputType ?distributionLabel
WHERE {
    ?acquisition a crmdig:D2_Digitization_Process ;
                 rdfs:label            ?acquisitionLabel ;
                 crmdig:L11_had_output ?rawSet .

    # the raw set itself plus everything derived from it downstream
    ?output rpm-rti:derivedFrom* ?rawSet ;
            rdfs:label           ?outputLabel .

    OPTIONAL { ?output rdf:type ?outputType . }

    OPTIONAL {
        ?output rpm-rti:isDistributedAs ?distribution .
        ?distribution rdfs:label        ?distributionLabel .
    }
}
ORDER BY ?acquisitionLabel ?outputLabel
```

---

## CQ8 — Which acquisition parameters (exposure time, ISO, aperture, focal length) characterised a specific photographic acquisition cycle within a survey? Session-level parameters are add:Measurement instances grouped by the chs:EquipmentConfiguration (which IS an add:MeasurementCollection). v1.4 notes: - the numeric value property is muapit:value (MU namespace), NOT add:value. - add:hasMeasurement / add:measurementType are the a-dd properties (same URIs, add: prefix). - EquipmentConfiguration groups the 4 exposure measurements directly via add:hasMeasurement. (Per-image file-size/width/height measurements hang off the photograph's own add:hasMeasurementCollection instead.)

**Question:** Which acquisition parameters (exposure time, ISO, aperture, focal length) characterised a specific photographic acquisition cycle within a survey? Session-level parameters are add:Measurement instances grouped by the chs:EquipmentConfiguration (which IS an add:MeasurementCollection). v1.4 notes: - the numeric value property is muapit:value (MU namespace), NOT add:value. - add:hasMeasurement / add:measurementType are the a-dd properties (same URIs, add: prefix). - EquipmentConfiguration groups the 4 exposure measurements directly via add:hasMeasurement. (Per-image file-size/width/height measurements hang off the photograph's own add:hasMeasurementCollection instead.)

**Status:** No results (run at 21/07/2026 10:18:51)

```sparql
PREFIX chs:   <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX add:    <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit: <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?configLabel ?paramTypeLabel ?paramValue ?unitLabel
WHERE {
    ?config a chs:EquipmentConfiguration ;
            rdfs:label          ?configLabel ;
            add:hasMeasurement  ?measurement .
    ?measurement add:measurementType ?paramType ;
                 muapit:value        ?paramValue .
    ?paramType rdfs:label ?paramTypeLabel .

    OPTIONAL {
        ?measurement muapit:hasMeasurementUnit ?unit .
        ?unit        rdfs:label                ?unitLabel .
    }
}
ORDER BY ?configLabel ?paramTypeLabel
```

---

## CQ9 — CQ1 How many files are there for each file format in the dataset?"

**Question:** CQ1 How many files are there for each file format in the dataset?"

**Status:** 3 results (run at 21/07/2026 10:18:51)

```sparql
PREFIX dct: <http://purl.org/dc/terms/>

SELECT ?format (COUNT(?file) AS ?count)
WHERE {
  ?file dct:format ?format .
}
GROUP BY ?format
```

---

## CQ10 — CQ2  For each figure, how many JPEG / RAW / RTI files document it? (JPEG + RAW summed from numberOfItems; RTI counted as distributions). Traverses survey→figure, filtering out the co-asserted site on chs:isSurveyOn.

**Question:** CQ2  For each figure, how many JPEG / RAW / RTI files document it? (JPEG + RAW summed from numberOfItems; RTI counted as distributions). Traverses survey→figure, filtering out the co-asserted site on chs:isSurveyOn.

**Status:** 11 results (run at 21/07/2026 10:18:51)

```sparql
PREFIX dct:    <http://purl.org/dc/terms/>
PREFIX dcat:   <http://www.w3.org/ns/dcat#>
PREFIX schema: <https://schema.org/>
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX prov:   <http://www.w3.org/ns/prov#>

SELECT ?figure
  (SUM(IF(?fmt = "image/jpeg",            ?n, 0)) AS ?jpeg)
  (SUM(IF(?fmt = "image/x-fujifilm-raf",  ?n, 0)) AS ?raw)
  (SUM(IF(?fmt = "RTI (WEB)",             1,  0)) AS ?rti)
WHERE {
  ?ds a dcat:Dataset ; prov:wasGeneratedBy ?survey ; dcat:distribution ?d .
  ?survey chs:isSurveyOn ?figure .
  FILTER(CONTAINS(STR(?figure), "/figure/"))    # exclude the co-asserted site
  ?d dct:format ?fmt .
  OPTIONAL { ?d schema:numberOfItems ?n }
}
GROUP BY ?figure
ORDER BY ?figure
```

---

