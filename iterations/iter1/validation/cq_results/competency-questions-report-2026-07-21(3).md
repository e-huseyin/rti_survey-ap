# Competency Questions Report

**Generated:** 21/07/2026 09:57:35  
**Last full run:** 21/07/2026 09:57:33

## Summary

| | Count |
|---|---|
| Total CQs | 8 |
| ✅ With results | 0 |
| ⚠️ No results / Error | 8 |
| ❌ No query | 0 |

---

## CQ1 — Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest?

**Question:** Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:  <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?targetLabel
WHERE {
    ?survey a chs:CulturalHeritageSurvey ;
            rdfs:label ?surveyLabel .

    { ?survey chs:isSurveyOn ?target . }
    UNION
    { ?survey chs:isSurveyOn ?target . ?target a chs:FeatureOfInterest . }

    ?target rdfs:label ?targetLabel .
}
ORDER BY ?surveyLabel
```

---

## CQ2 — Which method or investigation technique was adopted in a specific survey or investigation activity?

**Question:** Which method or investigation technique was adopted in a specific survey or investigation activity?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:  <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?methodLabel
WHERE {
    ?survey  a chs:CulturalHeritageSurvey ;
             rdfs:label     ?surveyLabel ;
             chs:usesMethod ?method .
    ?method  rdfs:label     ?methodLabel .
}
ORDER BY ?surveyLabel
```

---

## CQ3 — Which observations were produced during a given survey or investigation activity?

**Question:** Which observations were produced during a given survey or investigation activity?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:  <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?observationLabel ?resultLabel
WHERE {
    ?survey      a chs:CulturalHeritageSurvey ;
                 rdfs:label        ?surveyLabel ;
                 chs:hasObservation ?observation .
    ?observation rdfs:label        ?observationLabel .

    OPTIONAL {
        ?observation chs:produces ?result .
        ?result      rdfs:label   ?resultLabel .
    }
}
ORDER BY ?surveyLabel ?observationLabel
```

---

## CQ4 — Which experts participated in the survey or investigation activity, and with which roles?

**Question:** Which experts participated in the survey or investigation activity, and with which roles?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:    <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX core:   <https://w3id.org/italia/onto/core/>
PREFIX roapit: <https://w3id.org/italia/onto/RO/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?agentLabel ?roleLabel
WHERE {
    ?survey    a chs:CulturalHeritageSurvey ;
               rdfs:label          ?surveyLabel ;
               core:hasAgentRole   ?agentRole .
    ?agentRole core:isRoleOf       ?agent ;
               core:withRole       ?role .
    ?agent     rdfs:label          ?agentLabel .
    ?role      rdfs:label          ?roleLabel .
}
ORDER BY ?surveyLabel ?agentLabel
```

---

## CQ5 — Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity?

**Question:** Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:  <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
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

## CQ6 — What interpretations or claims are supported by the observations produced during a survey?

**Question:** What interpretations or claims are supported by the observations produced during a survey?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:  <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?observationLabel ?interpretationLabel ?claimLabel
WHERE {
    ?interpretation a chs:Interpretation ;
                    rdfs:label          ?interpretationLabel ;
                    chs:basedOn         ?observation .
    ?observation    rdfs:label          ?observationLabel .

    OPTIONAL {
        ?interpretation chs:supports ?claim .
        ?claim          rdfs:label   ?claimLabel .
    }
}
ORDER BY ?observationLabel
```

---

## CQ7 — How are post-processed outputs (e.g., interactive images, spectra, datasets) related to the underlying acquisition or observation activities?

**Question:** How are post-processed outputs (e.g., interactive images, spectra, datasets) related to the underlying acquisition or observation activities?

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:   <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX dcat:  <http://www.w3.org/ns/dcat#>
PREFIX rdfs:  <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf:   <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?observationLabel ?outputLabel ?outputType
WHERE {
    ?observation a chs:Observation ;
                 rdfs:label     ?observationLabel ;
                 chs:produces   ?output .
    ?output      rdfs:label     ?outputLabel .

    OPTIONAL { ?output rdf:type ?outputType . }
}
ORDER BY ?observationLabel
```

---

## CQ8 — Which acquisition parameters (e.g., exposure time, ISO, aperture) characterised a specific photographic acquisition cycle within a survey? a-dd:MeasurementCollection (≡ chs:EquipmentConfiguration).

**Question:** Which acquisition parameters (e.g., exposure time, ISO, aperture) characterised a specific photographic acquisition cycle within a survey? a-dd:MeasurementCollection (≡ chs:EquipmentConfiguration).

**Status:** No results (run at 21/07/2026 09:57:33)

```sparql
PREFIX chs:    <http://ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX a-dd:   <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit: <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?configLabel ?paramType ?paramValue ?unitLabel
WHERE {
    ?config a chs:EquipmentConfiguration ;
            rdfs:label            ?configLabel ;
            a-dd:hasMeasurement   ?measurement .
    ?measurement a-dd:measurementType  ?paramType ;
                 a-dd:value            ?paramValue .

    OPTIONAL {
        ?measurement muapit:hasMeasurementUnit ?unit .
        ?unit        rdfs:label                ?unitLabel .
    }
}
ORDER BY ?configLabel ?paramType
```

---

