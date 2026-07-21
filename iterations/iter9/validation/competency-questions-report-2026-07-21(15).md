# Competency Questions Report

**Generated:** 21/07/2026 17:48:30  
**Last full run:** 21/07/2026 17:42:16

## Summary

| | Count |
|---|---|
| Total CQs | 29 |
| ✅ With results | 26 |
| ⚠️ No results / Error | 3 |
| ❌ No query | 0 |

---

## CQ1 — CQ-A1 — Which rock-art figure did a given RTI survey document? ⚙ Exercises §1/§9: survey→target via acd:isSurveyOn, with the D2 fallback crmdig:L1_digitized; target is the arco:ArchaeologicalProperty bridge (both CulturalProperty and FeatureOfInterest). Supersedes old CQ1. Entailment note: subclass entailment — instances typed rpm-rti:RTISurvey must be recognised as chs:CulturalHeritageSurvey / crmdig:D2_Digitization_Process. Run against a materialised graph (or an OWL-RL reasoner). Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): added DISTINCT — for RTI-03, both UNION branches (acd:isSurveyOn and crmdig:L1_digitized) point at fig-F01, producing a duplicate row without it. Verified with rdflib: 3 rows -> 2 (fig-F01, site). KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG (confirmed with rdflib: chs:CulturalHeritageSurvey has exactly 1 instance). The other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy, crmdig:L10_had_input) but never declared as subjects — no type, no label, no properties. Every survey-anchored CQ in this suite (A1/A2/C1/D1/D2/F3 — this file, cq12, cq4/cq15, cq5/cq17, cq8/cq18, cq23) is correctly returning RTI-03-only results; that reflects this KG-generation gap, not a query defect. Not fixed here per project decision to leave the KG/ontology alone.

**Question:** CQ-A1 — Which rock-art figure did a given RTI survey document? ⚙ Exercises §1/§9: survey→target via acd:isSurveyOn, with the D2 fallback crmdig:L1_digitized; target is the arco:ArchaeologicalProperty bridge (both CulturalProperty and FeatureOfInterest). Supersedes old CQ1. Entailment note: subclass entailment — instances typed rpm-rti:RTISurvey must be recognised as chs:CulturalHeritageSurvey / crmdig:D2_Digitization_Process. Run against a materialised graph (or an OWL-RL reasoner). Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): added DISTINCT — for RTI-03, both UNION branches (acd:isSurveyOn and crmdig:L1_digitized) point at fig-F01, producing a duplicate row without it. Verified with rdflib: 3 rows -> 2 (fig-F01, site). KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG (confirmed with rdflib: chs:CulturalHeritageSurvey has exactly 1 instance). The other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy, crmdig:L10_had_input) but never declared as subjects — no type, no label, no properties. Every survey-anchored CQ in this suite (A1/A2/C1/D1/D2/F3 — this file, cq12, cq4/cq15, cq5/cq17, cq8/cq18, cq23) is correctly returning RTI-03-only results; that reflects this KG-generation gap, not a query defect. Not fixed here per project decision to leave the KG/ontology alone.

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX acd:    <https://w3id.org/arco/ontology/context-description/>
PREFIX crmdig: <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX arco:   <https://w3id.org/arco/ontology/arco/>
PREFIX dct:    <http://purl.org/dc/terms/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?surveyLabel ?figureLabel ?figureId
WHERE {
  ?survey a chs:CulturalHeritageSurvey ; rdfs:label ?surveyLabel .
  { ?survey acd:isSurveyOn ?figure } UNION { ?survey crmdig:L1_digitized ?figure }
  ?figure a arco:ArchaeologicalProperty ; rdfs:label ?figureLabel .
  OPTIONAL { ?figure dct:identifier ?figureId }
}
ORDER BY ?surveyLabel
```

---

## CQ2 — CQ-B1 — Which observations belong to a session, and what single RAF result does each yield? Exercises §4: the survey->observation path now runs through the collection (hasObservationCollection -> hasMember), and each chs:Observation yields exactly one chs:hasResult. Supersedes old CQ3. Source:   iterations/iter4/cq/competency-questions-v1.4.md Data findings (verified 2026-07-19 with rdflib, not fixed per project decision to leave the KG/ontology alone): 1. Only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 48 rows, all from RTI-03. 2. chs:hasResult is asserted exactly ONCE in the whole KG, on the ObservationCollection itself (-> the Dataset), never on an individual chs:Observation — so ?rafResultLabel is unbound for all 48 rows. The "each Observation yields exactly one chs:hasResult" premise this CQ is built to exercise does not hold in this KG snapshot (see cq-B2-jpeg-derivative.rq / CQ-B2, which surfaces the same gap directly and returns 0 rows for it).

**Question:** CQ-B1 — Which observations belong to a session, and what single RAF result does each yield? Exercises §4: the survey->observation path now runs through the collection (hasObservationCollection -> hasMember), and each chs:Observation yields exactly one chs:hasResult. Supersedes old CQ3. Source:   iterations/iter4/cq/competency-questions-v1.4.md Data findings (verified 2026-07-19 with rdflib, not fixed per project decision to leave the KG/ontology alone): 1. Only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 48 rows, all from RTI-03. 2. chs:hasResult is asserted exactly ONCE in the whole KG, on the ObservationCollection itself (-> the Dataset), never on an individual chs:Observation — so ?rafResultLabel is unbound for all 48 rows. The "each Observation yields exactly one chs:hasResult" premise this CQ is built to exercise does not hold in this KG snapshot (see cq-B2-jpeg-derivative.rq / CQ-B2, which surfaces the same gap directly and returns 0 rows for it).

**Status:** 1221 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ3 — CQ-C1 — Which agent carried out each activity, in which typed role? Exercises §7: acore:hasAgentRole now sits on crm:E7_Activity (not just the survey), acore:hasAgent replaces roapit:isRoleOf, and roapit:withRole points at a roapit:Role class (PhotographerRole/AnalystRole) rather than a string literal. Supersedes old CQ4. Source:   iterations/iter4/cq/competency-questions-v1.4.md REVERTED (2026-07-21): the 2026-07-19 "FIX" below joined AgentRole->Agent via a second acore:hasAgentRole hop, working around an iter4-era KG where acore:hasAgent was declared but never asserted. As of iter8 the KG was regenerated to assert acore:hasAgent as designed (24 role-RTI-XX-photographer acore:hasAgent agent-huseyin-erdogan triples, one per session) — so that workaround now matches nothing and returns 0 rows. Reverted to the correct join predicate, acore:hasAgent. Verified with rdflib against iter8: 0 -> 24 rows (one per session, all Hüseyin Erdoğan / Photographer). Original 2026-07-19 note (kept for history, no longer applicable): "AgentRole ->Agent joined via acore:hasAgent, a property with 0 uses in the KG. The KG reuses acore:hasAgentRole for both survey->AgentRole and AgentRole->Agent."

**Question:** CQ-C1 — Which agent carried out each activity, in which typed role? Exercises §7: acore:hasAgentRole now sits on crm:E7_Activity (not just the survey), acore:hasAgent replaces roapit:isRoleOf, and roapit:withRole points at a roapit:Role class (PhotographerRole/AnalystRole) rather than a string literal. Supersedes old CQ4. Source:   iterations/iter4/cq/competency-questions-v1.4.md REVERTED (2026-07-21): the 2026-07-19 "FIX" below joined AgentRole->Agent via a second acore:hasAgentRole hop, working around an iter4-era KG where acore:hasAgent was declared but never asserted. As of iter8 the KG was regenerated to assert acore:hasAgent as designed (24 role-RTI-XX-photographer acore:hasAgent agent-huseyin-erdogan triples, one per session) — so that workaround now matches nothing and returns 0 rows. Reverted to the correct join predicate, acore:hasAgent. Verified with rdflib against iter8: 0 -> 24 rows (one per session, all Hüseyin Erdoğan / Photographer). Original 2026-07-19 note (kept for history, no longer applicable): "AgentRole ->Agent joined via acore:hasAgent, a property with 0 uses in the KG. The KG reuses acore:hasAgentRole for both survey->AgentRole and AgentRole->Agent."

**Status:** 24 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crm:     <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX acore:   <https://w3id.org/arco/ontology/core/>
PREFIX roapit:  <https://w3id.org/italia/onto/RO/>
PREFIX foaf:    <http://xmlns.com/foaf/0.1/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ4 — CQ-D1 — Which hardware and which software were used across a session's pipeline? Exercises §5: the new chs:Hardware / chs:Software split under chs:Equipment, plus the process-module distinction between hardware on the acquisition (crm:P16_used_specific_object / rpm-rti:usedDevice, a D8 device) and software on each execution (crmdig:L23_used_software_or_firmware / rpm-rti:usedSoftware, a D14). A hardware-only ontology (iter2) cannot populate the software column. Supersedes old CQ5. Source:   iterations/iter4/cq/competency-questions-v1.4.md KG-completeness note (verified 2026-07-19 with rdflib): the software rows are fully populated (48 = 24 sessions x {RAWDevelopment: darktable, RTIFitting: RelightLab}), but the hardware rows are not — crm:P16_used_specific_object is asserted only once in the whole KG, on rpm-rti:survey-RTI-03 (2 items: camera + dome). The other 23 sessions' Survey individuals are unpopulated (see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq), so this query correctly returns 50 rows (48 software + 2 hardware), not the 96 you'd get if every session had recorded hardware use.

**Question:** CQ-D1 — Which hardware and which software were used across a session's pipeline? Exercises §5: the new chs:Hardware / chs:Software split under chs:Equipment, plus the process-module distinction between hardware on the acquisition (crm:P16_used_specific_object / rpm-rti:usedDevice, a D8 device) and software on each execution (crmdig:L23_used_software_or_firmware / rpm-rti:usedSoftware, a D14). A hardware-only ontology (iter2) cannot populate the software column. Supersedes old CQ5. Source:   iterations/iter4/cq/competency-questions-v1.4.md KG-completeness note (verified 2026-07-19 with rdflib): the software rows are fully populated (48 = 24 sessions x {RAWDevelopment: darktable, RTIFitting: RelightLab}), but the hardware rows are not — crm:P16_used_specific_object is asserted only once in the whole KG, on rpm-rti:survey-RTI-03 (2 items: camera + dome). The other 23 sessions' Survey individuals are unpopulated (see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq), so this query correctly returns 50 rows (48 software + 2 hardware), not the 96 you'd get if every session had recorded hardware use.

**Status:** 96 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crm:     <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX chs:     <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ5 — CQ-E1 — Which per-image measurements (file size, width, height) does a given photograph carry? Exercises §5: add:hasMeasurementCollection is now narrowed to acd:PhotographicDocumentation — this is the image-level tier, distinct from the session-level exposure tier of CQ-D2. Distinguishing the two tiers is a v1.4-specific test. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-E1 — Which per-image measurements (file size, width, height) does a given photograph carry? Exercises §5: add:hasMeasurementCollection is now narrowed to acd:PhotographicDocumentation — this is the image-level tier, distinct from the session-level exposure tier of CQ-D2. Distinguishing the two tiers is a v1.4-specific test. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 5271 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX acd:    <https://w3id.org/arco/ontology/context-description/>
PREFIX add:    <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit: <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ6 — CQ-F1 — What is the processing chain of a session: which execution produced which data object from which input? Exercises §3: the L10_had_input / L11_had_output spine over crmdig:D10_Software_Execution. This is the core new structure iter2 had no equivalent of. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-F1 — What is the processing chain of a session: which execution produced which data object from which input? Exercises §3: the L10_had_input / L11_had_output spine over crmdig:D10_Software_Execution. This is the core new structure iter2 had no equivalent of. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crmdig: <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ7 — CQ-G1 — How is each data object published — which distribution, format, and item count? Exercises §8 and the DCAT layer: rpm-rti:isDistributedAs (D9->Distribution), dct:format, schema:numberOfItems. Reformulates old CQ7's intent ("relate outputs to acquisition") onto the actual v1.4 publication path. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-G1 — How is each data object published — which distribution, format, and item count? Exercises §8 and the DCAT layer: rpm-rti:isDistributedAs (D9->Distribution), dct:format, schema:numberOfItems. Reformulates old CQ7's intent ("relate outputs to acquisition") onto the actual v1.4 publication path. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 24 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX dct:     <http://purl.org/dc/terms/>
PREFIX schema:  <https://schema.org/>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ8 — Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest? v1.4 notes: - survey→target link is acd:isSurveyOn (context-description ns), NOT chs:isSurveyOn. - RTISurvey ⊑ crmdig:D2_Digitization_Process, so the acquisition also exposes the target via crmdig:L1_digitized; both paths are unioned for robustness. - the target is always an arco:ArchaeologicalProperty, itself ⊑ chs:CulturalProperty AND ⊑ chs:FeatureOfInterest (the profile's central bridge). FIX (2026-07-19): added DISTINCT — for RTI-03, both UNION branches (acd:isSurveyOn and crmdig:L1_digitized) point at fig-F01, producing a duplicate row without it. Verified with rdflib: 3 rows -> 2 (fig-F01, site). KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG (confirmed with rdflib: chs:CulturalHeritageSurvey has exactly 1 instance). The other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy, crmdig:L10_had_input) but never declared as subjects — no type, no label, no properties. Every survey-anchored CQ in this suite (A1/A2/C1/D1/D2/F3, i.e. this file, cq2, cq4/cq15, cq5/cq17, cq8/cq18, cq23) is correctly returning RTI-03-only results; that reflects this KG-generation gap, not a query defect. Not fixed here per project decision to leave the KG/ontology alone.

**Question:** Which survey or investigation activities were performed on a given cultural property or on a specific feature of interest? v1.4 notes: - survey→target link is acd:isSurveyOn (context-description ns), NOT chs:isSurveyOn. - RTISurvey ⊑ crmdig:D2_Digitization_Process, so the acquisition also exposes the target via crmdig:L1_digitized; both paths are unioned for robustness. - the target is always an arco:ArchaeologicalProperty, itself ⊑ chs:CulturalProperty AND ⊑ chs:FeatureOfInterest (the profile's central bridge). FIX (2026-07-19): added DISTINCT — for RTI-03, both UNION branches (acd:isSurveyOn and crmdig:L1_digitized) point at fig-F01, producing a duplicate row without it. Verified with rdflib: 3 rows -> 2 (fig-F01, site). KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG (confirmed with rdflib: chs:CulturalHeritageSurvey has exactly 1 instance). The other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy, crmdig:L10_had_input) but never declared as subjects — no type, no label, no properties. Every survey-anchored CQ in this suite (A1/A2/C1/D1/D2/F3, i.e. this file, cq2, cq4/cq15, cq5/cq17, cq8/cq18, cq23) is correctly returning RTI-03-only results; that reflects this KG-generation gap, not a query defect. Not fixed here per project decision to leave the KG/ontology alone.

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX acd:    <https://w3id.org/arco/ontology/context-description/>
PREFIX crmdig: <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?surveyLabel ?targetLabel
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

## CQ9 — CQ1 How many files are there for each file format in the dataset?"

**Question:** CQ1 How many files are there for each file format in the dataset?"

**Status:** 3 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX dct: <http://purl.org/dc/terms/>

SELECT ?format (COUNT(?file) AS ?count)
WHERE {
  ?file dct:format ?format .
}
GROUP BY ?format
```

---

## CQ10 — CQ-A2 — Which procedure (E29) and which technique (E55) characterise an acquisition? Exercises §3 dual method typing: the changelog's headline claim that chs:useMethod -> rpm-rti:RTIMethod (P33/E29) is paralleled by crm:P32_used_general_technique -> rpm-rti:tech-rti (E55). A survey ontology without the CHAD-AP dual typing returns only one column. Supersedes old CQ2. Source:   iterations/iter4/cq/competency-questions-v1.4.md KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 1 row.

**Question:** CQ-A2 — Which procedure (E29) and which technique (E55) characterise an acquisition? Exercises §3 dual method typing: the changelog's headline claim that chs:useMethod -> rpm-rti:RTIMethod (P33/E29) is paralleled by crm:P32_used_general_technique -> rpm-rti:tech-rti (E55). A survey ontology without the CHAD-AP dual typing returns only one column. Supersedes old CQ2. Source:   iterations/iter4/cq/competency-questions-v1.4.md KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 1 row.

**Status:** 24 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX crm:  <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?surveyLabel ?methodLabel ?techniqueLabel
WHERE {
  ?survey a chs:CulturalHeritageSurvey ; rdfs:label ?surveyLabel .
  OPTIONAL { ?survey chs:useMethod ?m .                 ?m rdfs:label ?methodLabel }
  OPTIONAL { ?survey crm:P32_used_general_technique ?t . ?t rdfs:label ?techniqueLabel }
}
ORDER BY ?surveyLabel
```

---

## CQ11 — CQ-B2 — Confirm the JPEG is a derivative, not a sibling result of the exposure. ⚙ Exercises §4 directly: the model's correctness hinges on the RAF being the observation's result while the JPEG is the output of rpm-rti:RAWDevelopment. This CQ should return, per observation, its RAF result AND the developed image that derivedFrom it — and the developed image must NOT appear as a chs:hasResult of the observation. Entailment note: relies on the rpm-rti:derivedFrom property chain (L11i_was_output_of o L10_had_input). Run against a materialised graph (or an OWL-RL reasoner). Source:   iterations/iter4/cq/competency-questions-v1.4.md Verified 2026-07-19 with rdflib against rupe-magna-knowledge-graph.ttl + rupemagna-rti-1_5.2.ttl: 0 rows. This is not a query bug — it is exactly the diagnostic this CQ is designed to run, and it fails the test. chs:hasResult is asserted exactly ONCE in the whole KG, on the ObservationCollection itself (rpm-rti:ocoll-RTI-03 chs:hasResult rpm-rti:data-RTI-03), never on an individual chs:Observation. So the mandatory `?obs ... chs:hasResult ?raf` pattern never matches, and the query correctly reports that the "each Observation yields exactly one chs:hasResult" premise (Group B's stated design intent) does not hold in this KG snapshot. Left unchanged per project decision: fix broken queries, but don't weaken a query's semantics just to force a non-empty result, and don't touch the KG/ontology. See also cq-chsodp3-observations.rq / cq-B1-observation-result.rq, which surface the same gap less directly (their OPTIONAL hasResult always comes back unbound).

**Question:** CQ-B2 — Confirm the JPEG is a derivative, not a sibling result of the exposure. ⚙ Exercises §4 directly: the model's correctness hinges on the RAF being the observation's result while the JPEG is the output of rpm-rti:RAWDevelopment. This CQ should return, per observation, its RAF result AND the developed image that derivedFrom it — and the developed image must NOT appear as a chs:hasResult of the observation. Entailment note: relies on the rpm-rti:derivedFrom property chain (L11i_was_output_of o L10_had_input). Run against a materialised graph (or an OWL-RL reasoner). Source:   iterations/iter4/cq/competency-questions-v1.4.md Verified 2026-07-19 with rdflib against rupe-magna-knowledge-graph.ttl + rupemagna-rti-1_5.2.ttl: 0 rows. This is not a query bug — it is exactly the diagnostic this CQ is designed to run, and it fails the test. chs:hasResult is asserted exactly ONCE in the whole KG, on the ObservationCollection itself (rpm-rti:ocoll-RTI-03 chs:hasResult rpm-rti:data-RTI-03), never on an individual chs:Observation. So the mandatory `?obs ... chs:hasResult ?raf` pattern never matches, and the query correctly reports that the "each Observation yields exactly one chs:hasResult" premise (Group B's stated design intent) does not hold in this KG snapshot. Left unchanged per project decision: fix broken queries, but don't weaken a query's semantics just to force a non-empty result, and don't touch the KG/ontology. See also cq-chsodp3-observations.rq / cq-B1-observation-result.rq, which surface the same gap less directly (their OPTIONAL hasResult always comes back unbound).

**Status:** 933 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:     <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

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

## CQ12 — CQ-C2 — Does role assignment reach the processing stages, not just acquisition? Exercises the §7 domain broadening specifically: retrieve roles attached to crmdig:D10_Software_Execution activities. Empty result here means the broadening from survey->E7_Activity is not being used by the data. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): AgentRole->Agent joined via acore:hasAgent (0 uses in KG, same bug as CQ4/CQ-C1) — corrected to acore:hasAgentRole, the predicate the KG actually uses for that hop. Verified 2026-07-19 (rdflib): still 0 rows after the fix, and that is the CORRECT, expected answer for the current KG — not a residual bug. There are zero acore:hasAgentRole triples on any crmdig:D10_Software_Execution anywhere in the KG (the only agent-role assignment in the whole graph is on survey-RTI-03 itself). This is exactly the diagnostic this CQ was designed to run: it confirms the §7 domain broadening (role assignment reaching processing steps, not just acquisition) is not yet exercised by the data.

**Question:** CQ-C2 — Does role assignment reach the processing stages, not just acquisition? Exercises the §7 domain broadening specifically: retrieve roles attached to crmdig:D10_Software_Execution activities. Empty result here means the broadening from survey->E7_Activity is not being used by the data. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): AgentRole->Agent joined via acore:hasAgent (0 uses in KG, same bug as CQ4/CQ-C1) — corrected to acore:hasAgentRole, the predicate the KG actually uses for that hop. Verified 2026-07-19 (rdflib): still 0 rows after the fix, and that is the CORRECT, expected answer for the current KG — not a residual bug. There are zero acore:hasAgentRole triples on any crmdig:D10_Software_Execution anywhere in the KG (the only agent-role assignment in the whole graph is on survey-RTI-03 itself). This is exactly the diagnostic this CQ was designed to run: it confirms the §7 domain broadening (role assignment reaching processing steps, not just acquisition) is not yet exercised by the data.

**Status:** No results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crmdig: <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX acore:  <https://w3id.org/arco/ontology/core/>
PREFIX roapit: <https://w3id.org/italia/onto/RO/>
PREFIX foaf:   <http://xmlns.com/foaf/0.1/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?executionLabel ?roleLabel ?agentName
WHERE {
  ?exec a crmdig:D10_Software_Execution ; rdfs:label ?executionLabel ;
        acore:hasAgentRole ?ar .
  ?ar roapit:withRole ?role ; acore:hasAgentRole ?agent .
  ?role rdfs:label ?roleLabel .
  ?agent foaf:name ?agentName .
}
ORDER BY ?executionLabel
```

---

## CQ13 — CQ-D2 — Which exposure parameters (ISO, aperture, shutter, focal length) characterise a session, with value and unit? Exercises §5/§6: chs:EquipmentConfiguration is itself an add:MeasurementCollection grouping the four exposure measurements directly via add:hasMeasurement; value is muapit:value (MU ns), unit via muapit:hasMeasurementUnit. Supersedes old CQ8. Source:   iterations/iter4/cq/competency-questions-v1.4.md also loaded (measurement-type/unit rdfs:label live in the TBox, not the instance data). REVERTED (2026-07-21): the 2026-07-19 "FIX" below inserted an intermediate add:hasMeasurementCollection hop to a separate MeasurementCollection individual, working around an iter4-era KG shape. As of iter8 the KG was regenerated to match the ontology's actual design (changelog.md §5: "chs:EquipmentConfiguration is ... rdfs:subClassOf add:MeasurementCollection, so it directly groups the 4 exposure measurements via add:hasMeasurement" — no separate collection individual). The inserted hop now matches nothing and returns 0 rows. Reverted to the direct join. Verified with rdflib against iter8: 0 -> 97 rows (24 sessions x 4 parameters, except RTI-26 which has 5 — a real double focal-length measurement in the data, not a query artifact). Original 2026-07-19 note (kept for history, no longer applicable): "EquipmentConfiguration does not carry add:hasMeasurement directly — it points via add:hasMeasurementCollection to a separate MeasurementCollection individual."

**Question:** CQ-D2 — Which exposure parameters (ISO, aperture, shutter, focal length) characterise a session, with value and unit? Exercises §5/§6: chs:EquipmentConfiguration is itself an add:MeasurementCollection grouping the four exposure measurements directly via add:hasMeasurement; value is muapit:value (MU ns), unit via muapit:hasMeasurementUnit. Supersedes old CQ8. Source:   iterations/iter4/cq/competency-questions-v1.4.md also loaded (measurement-type/unit rdfs:label live in the TBox, not the instance data). REVERTED (2026-07-21): the 2026-07-19 "FIX" below inserted an intermediate add:hasMeasurementCollection hop to a separate MeasurementCollection individual, working around an iter4-era KG shape. As of iter8 the KG was regenerated to match the ontology's actual design (changelog.md §5: "chs:EquipmentConfiguration is ... rdfs:subClassOf add:MeasurementCollection, so it directly groups the 4 exposure measurements via add:hasMeasurement" — no separate collection individual). The inserted hop now matches nothing and returns 0 rows. Reverted to the direct join. Verified with rdflib against iter8: 0 -> 97 rows (24 sessions x 4 parameters, except RTI-26 which has 5 — a real double focal-length measurement in the data, not a query artifact). Original 2026-07-19 note (kept for history, no longer applicable): "EquipmentConfiguration does not carry add:hasMeasurement directly — it points via add:hasMeasurementCollection to a separate MeasurementCollection individual."

**Status:** 97 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX add:    <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit: <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?configLabel ?paramTypeLabel ?paramValue ?unitLabel
WHERE {
  ?config a chs:EquipmentConfiguration ; rdfs:label ?configLabel ;
          add:hasMeasurement ?meas .
  ?meas add:measurementType ?ptype ; muapit:value ?paramValue .
  ?ptype rdfs:label ?paramTypeLabel .
  OPTIONAL {
    ?meas muapit:hasMeasurementUnit ?u . ?u rdfs:label ?unitLabel .
    FILTER (LANG(?unitLabel) = "en")
  }
}
ORDER BY ?configLabel ?paramTypeLabel
```

---

## CQ14 — CQ-E2 — Which PTM/RTI header parameters (crop origin, n-planes, open flag) are recorded, and on what? ⚠ Exercises §6's three new mtype-ptm-* types. Surfaces a gap (see "Gaps" in competency-questions-v1.4.md) — the profile narrows add:hasMeasurementCollection to PhotographicDocumentation, so there is no profiled path attaching these header measurements to the rpm-rti:RTIModel / -ptm distribution. The query is written attachment-agnostically and will bind only if the data (or a fixed TBox) provides a link. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): the carrier path `(add:hasMeasurementCollection|^rpm-rti:isDistributedAs)?` used a trailing `?` (zero-or-one) on the whole alternation. Since the group is already inside an OPTIONAL{}, the extra `?` let the zero-length match bind ?carrier to the MeasurementCollection itself (which also carries an rdfs:label) IN ADDITION TO the real 1-hop carrier (the distribution) — doubling every row (48->96 for 2 param types x 24 hits x 2 carrier bindings). Removed the `?`; the outer OPTIONAL{} already handles "no carrier found" gracefully. Verified with rdflib: 96 rows -> 48. Two genuine, unrelated data findings surfaced (not fixed, per project decision to leave the KG/ontology alone): 1. rpm-rti:mtype-ptm-open is declared in the ontology (comment at rupemagna-rti-1_5.2.ttl line ~156, "PTM header (3): ...crop-origin, nplanes, open") but has 0 uses anywhere in the KG. The closest data analog — the "OpenLime viewer" boolean flag — is typed rpm-rti:mtype-rti-openlime instead. Left the VALUES clause as originally specified (matching the ontology's own documented PTM-header triad) rather than silently swapping in a differently-scoped type. 2. Same KG-completeness gap as elsewhere: PTM header measurements exist for all 24 sessions, but distributions only carry a label for the small subset with a-dd:hasMeasurementCollection asserted; verified counts are per-session-correct (24 hits per populated param type), not per-CQ-doc's illustrative "how many total" framing.

**Question:** CQ-E2 — Which PTM/RTI header parameters (crop origin, n-planes, open flag) are recorded, and on what? ⚠ Exercises §6's three new mtype-ptm-* types. Surfaces a gap (see "Gaps" in competency-questions-v1.4.md) — the profile narrows add:hasMeasurementCollection to PhotographicDocumentation, so there is no profiled path attaching these header measurements to the rpm-rti:RTIModel / -ptm distribution. The query is written attachment-agnostically and will bind only if the data (or a fixed TBox) provides a link. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): the carrier path `(add:hasMeasurementCollection|^rpm-rti:isDistributedAs)?` used a trailing `?` (zero-or-one) on the whole alternation. Since the group is already inside an OPTIONAL{}, the extra `?` let the zero-length match bind ?carrier to the MeasurementCollection itself (which also carries an rdfs:label) IN ADDITION TO the real 1-hop carrier (the distribution) — doubling every row (48->96 for 2 param types x 24 hits x 2 carrier bindings). Removed the `?`; the outer OPTIONAL{} already handles "no carrier found" gracefully. Verified with rdflib: 96 rows -> 48. Two genuine, unrelated data findings surfaced (not fixed, per project decision to leave the KG/ontology alone): 1. rpm-rti:mtype-ptm-open is declared in the ontology (comment at rupemagna-rti-1_5.2.ttl line ~156, "PTM header (3): ...crop-origin, nplanes, open") but has 0 uses anywhere in the KG. The closest data analog — the "OpenLime viewer" boolean flag — is typed rpm-rti:mtype-rti-openlime instead. Left the VALUES clause as originally specified (matching the ontology's own documented PTM-header triad) rather than silently swapping in a differently-scoped type. 2. Same KG-completeness gap as elsewhere: PTM header measurements exist for all 24 sessions, but distributions only carry a label for the small subset with a-dd:hasMeasurementCollection asserted; verified counts are per-session-correct (24 hits per populated param type), not per-CQ-doc's illustrative "how many total" framing.

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX add:     <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit:  <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?carrierLabel ?paramTypeLabel ?value
WHERE {
  VALUES ?ptype { rpm-rti:mtype-ptm-crop-origin
                  rpm-rti:mtype-ptm-nplanes
                  rpm-rti:mtype-ptm-open }
  ?meas add:measurementType ?ptype ; muapit:value ?value .
  ?ptype rdfs:label ?paramTypeLabel .
  OPTIONAL {
    ?coll add:hasMeasurement ?meas .
    ?carrier add:hasMeasurementCollection|^rpm-rti:isDistributedAs ?coll .
    ?carrier rdfs:label ?carrierLabel .
  }
}
ORDER BY ?carrierLabel ?paramTypeLabel
```

---

## CQ15 — CQ-F2 — From which raw capture set is a given RTI model derived (transitively)? ⚙ Exercises §3's property-chain inference directly: rpm-rti:derivedFrom should chain RTIModel -> DevelopedImageSet -> RawCaptureSet. If the reasoner (or materialisation) is off, this returns nothing — which is itself the test that the chain axiom is doing work. Reasoner-free variant: replace rpm-rti:derivedFrom+ with the explicit walk (crmdig:L11i_was_output_of/crmdig:L10_had_input)+ Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-F2 — From which raw capture set is a given RTI model derived (transitively)? ⚙ Exercises §3's property-chain inference directly: rpm-rti:derivedFrom should chain RTIModel -> DevelopedImageSet -> RawCaptureSet. If the reasoner (or materialisation) is off, this returns nothing — which is itself the test that the chain axiom is doing work. Reasoner-free variant: replace rpm-rti:derivedFrom+ with the explicit walk (crmdig:L11i_was_output_of/crmdig:L10_had_input)+ Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?modelLabel ?ancestorLabel ?ancestorType
WHERE {
  ?model a rpm-rti:RTIModel ; rdfs:label ?modelLabel ;
         rpm-rti:derivedFrom+ ?ancestor .
  ?ancestor rdfs:label ?ancestorLabel ; a ?ancestorType .
  FILTER (?ancestorType IN (rpm-rti:DevelopedImageSet, rpm-rti:RawCaptureSet))
}
ORDER BY ?modelLabel ?ancestorLabel
```

---

## CQ16 — CQ-G2 — Which acquisition datasets make up a figure's series, and how many files does each distribution hold? Exercises the DCAT dataset/series structure: dcat:DatasetSeries (F01-F11), dcat:inSeries/seriesMember, dcat:distribution, schema:numberOfItems (48 for jpg/raf, 1 for ptm). Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): dcat:DatasetSeries individuals in the KG carry dct:title but no rdfs:label (e.g. rpm-rti:series-F01); the same is true of the member dataset itself (rpm-rti:data-RTI-03 has dct:title only) and of some distributions (e.g. the JPEG distribution) — a plain `rdfs:label` join on any of the three silently dropped them, returning 0 rows. Fixed with COALESCE(rdfs:label, dct:title) for the series, dataset, and distribution labels (same pattern as CQ7's fix). Verified with rdflib: 0 rows -> 1 row (series-F01 / RTI-03 / both distributions). KG-completeness note: rpm-rti:series-F01 is the only dcat:DatasetSeries whose member dataset (data-RTI-03) is fully populated in the current iter4 KG — see the master finding in cq-A1-survey-figure.rq / cq-D1-hardware-software.rq. 1 row is the correct, complete answer.

**Question:** CQ-G2 — Which acquisition datasets make up a figure's series, and how many files does each distribution hold? Exercises the DCAT dataset/series structure: dcat:DatasetSeries (F01-F11), dcat:inSeries/seriesMember, dcat:distribution, schema:numberOfItems (48 for jpg/raf, 1 for ptm). Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): dcat:DatasetSeries individuals in the KG carry dct:title but no rdfs:label (e.g. rpm-rti:series-F01); the same is true of the member dataset itself (rpm-rti:data-RTI-03 has dct:title only) and of some distributions (e.g. the JPEG distribution) — a plain `rdfs:label` join on any of the three silently dropped them, returning 0 rows. Fixed with COALESCE(rdfs:label, dct:title) for the series, dataset, and distribution labels (same pattern as CQ7's fix). Verified with rdflib: 0 rows -> 1 row (series-F01 / RTI-03 / both distributions). KG-completeness note: rpm-rti:series-F01 is the only dcat:DatasetSeries whose member dataset (data-RTI-03) is fully populated in the current iter4 KG — see the master finding in cq-A1-survey-figure.rq / cq-D1-hardware-software.rq. 1 row is the correct, complete answer.

**Status:** 67 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX dcat:   <http://www.w3.org/ns/dcat#>
PREFIX dct:    <http://purl.org/dc/terms/>
PREFIX schema: <https://schema.org/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?seriesLabel ?datasetLabel ?distLabel ?nItems
WHERE {
  ?series a dcat:DatasetSeries .
  OPTIONAL { ?series rdfs:label ?sLabel1 }
  OPTIONAL { ?series dct:title  ?sLabel2 }
  BIND (COALESCE(?sLabel1, ?sLabel2) AS ?seriesLabel)

  ?dataset dcat:inSeries ?series .
  OPTIONAL { ?dataset rdfs:label ?dsLabel1 }
  OPTIONAL { ?dataset dct:title  ?dsLabel2 }
  BIND (COALESCE(?dsLabel1, ?dsLabel2) AS ?datasetLabel)
  OPTIONAL {
    ?dataset dcat:distribution ?dist .
    OPTIONAL { ?dist rdfs:label ?dLabel1 }
    OPTIONAL { ?dist dct:title  ?dLabel2 }
    BIND (COALESCE(?dLabel1, ?dLabel2) AS ?distLabel)
    OPTIONAL { ?dist schema:numberOfItems ?nItems }
  }
}
ORDER BY ?seriesLabel ?datasetLabel
```

---

## CQ17 — Which method or investigation technique was adopted in a specific survey or investigation activity? v1.4 notes: - property is chs:useMethod (⊑ crm:P33), NOT chs:usesMethod. - the RTI procedure individual is an rpm-rti:RTIMethod (⊑ chs:Method). - an E55 technique (rpm-rti:tech-rti) is also available via crm:P32; add a UNION on P32 if you also want the technique typing. KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 1 row.

**Question:** Which method or investigation technique was adopted in a specific survey or investigation activity? v1.4 notes: - property is chs:useMethod (⊑ crm:P33), NOT chs:usesMethod. - the RTI procedure individual is an rpm-rti:RTIMethod (⊑ chs:Method). - an E55 technique (rpm-rti:tech-rti) is also available via crm:P32; add a UNION on P32 if you also want the technique typing. KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 1 row.

**Status:** 24 results (run at 21/07/2026 17:42:16)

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

## CQ18 — CQ10 (originally labelled "CQ2" in this file) — For each figure, how many JPEG / RAW / RTI files document it? (JPEG + RAW summed from numberOfItems; RTI counted as distributions). Traverses survey->figure via a-cd:isSurveyOn, filtering to actual rock-art figures (not the co-asserted site). FIX (2026-07-19): two bugs. 1. `chs:isSurveyOn` does not exist in v1.4 — the survey->target predicate is `a-cd:isSurveyOn` (context-description namespace). chs:isSurveyOn has 0 KG uses. 2. The site-exclusion filter `CONTAINS(STR(?figure), "/figure/")` never matched anything — v1.4 URIs are `rpm-rti:fig-F01` etc. (a "#fig-" fragment, not a "/figure/" path segment), so the filter silently discarded every row, including genuine figures. Replaced with a type check (`?figure a rpm-rti:RockArtFigure`), which is exactly what distinguishes a figure from the co-asserted rpm-rti:RockArtSite / external Wikidata link on the same isSurveyOn triple. Verified with rdflib against rupe-magna-knowledge-graph.ttl: now returns 1 row (fig-F01: 48 JPEG, 0 RAW, 1 RTI). RAW is genuinely 0 — the DCAT layer currently publishes only a JPEG and a PTM/RTI(WEB) distribution per session, no separate RAF distribution; this is a real data/profile gap, not a query bug.

**Question:** CQ10 (originally labelled "CQ2" in this file) — For each figure, how many JPEG / RAW / RTI files document it? (JPEG + RAW summed from numberOfItems; RTI counted as distributions). Traverses survey->figure via a-cd:isSurveyOn, filtering to actual rock-art figures (not the co-asserted site). FIX (2026-07-19): two bugs. 1. `chs:isSurveyOn` does not exist in v1.4 — the survey->target predicate is `a-cd:isSurveyOn` (context-description namespace). chs:isSurveyOn has 0 KG uses. 2. The site-exclusion filter `CONTAINS(STR(?figure), "/figure/")` never matched anything — v1.4 URIs are `rpm-rti:fig-F01` etc. (a "#fig-" fragment, not a "/figure/" path segment), so the filter silently discarded every row, including genuine figures. Replaced with a type check (`?figure a rpm-rti:RockArtFigure`), which is exactly what distinguishes a figure from the co-asserted rpm-rti:RockArtSite / external Wikidata link on the same isSurveyOn triple. Verified with rdflib against rupe-magna-knowledge-graph.ttl: now returns 1 row (fig-F01: 48 JPEG, 0 RAW, 1 RTI). RAW is genuinely 0 — the DCAT layer currently publishes only a JPEG and a PTM/RTI(WEB) distribution per session, no separate RAF distribution; this is a real data/profile gap, not a query bug.

**Status:** 11 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX dct:     <http://purl.org/dc/terms/>
PREFIX dcat:    <http://www.w3.org/ns/dcat#>
PREFIX schema:  <https://schema.org/>
PREFIX acd:     <https://w3id.org/arco/ontology/context-description/>
PREFIX prov:    <http://www.w3.org/ns/prov#>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>

SELECT ?figure
  (SUM(IF(?fmt = "image/jpeg",            ?n, 0)) AS ?jpeg)
  (SUM(IF(?fmt = "image/x-fujifilm-raf",  ?n, 0)) AS ?raw)
  (SUM(IF(?fmt = "RTI (WEB)",             1,  0)) AS ?rti)
WHERE {
  ?ds a dcat:Dataset ; prov:wasGeneratedBy ?survey ; dcat:distribution ?d .
  ?survey acd:isSurveyOn ?figure .
  ?figure a rpm-rti:RockArtFigure .
  ?d dct:format ?fmt .
  OPTIONAL { ?d schema:numberOfItems ?n }
}
GROUP BY ?figure
ORDER BY ?figure
```

---

## CQ19 — CQ-F3 — Full lineage of an RTI model back to the physical figure, with actors and software. ⚙ Integrative provenance CQ spanning §2/§3/§7: figure -> digitised-by acquisition -> raw set -> derivation chain -> model, annotated with who carried out the acquisition and which software fitted the model. This is the flagship "does the whole CHAD-AP spine connect end to end?" question. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): the photographer OPTIONAL joined AgentRole->Agent via acore:hasAgent, a property with 0 uses in the KG (same bug as CQ4/CQ-C1) — the KG reuses acore:hasAgentRole for both survey->AgentRole and AgentRole->Agent. Verified with rdflib: photographerName now binds ("Hüseyin Erdoğan") instead of coming back unbound. KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — the other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy) but never declared as subjects (no type, no properties). So this query — correctly — returns exactly 1 row (RTI-03's full lineage), not 24. That is a KG-generation gap, not a query defect.

**Question:** CQ-F3 — Full lineage of an RTI model back to the physical figure, with actors and software. ⚙ Integrative provenance CQ spanning §2/§3/§7: figure -> digitised-by acquisition -> raw set -> derivation chain -> model, annotated with who carried out the acquisition and which software fitted the model. This is the flagship "does the whole CHAD-AP spine connect end to end?" question. Source:   iterations/iter4/cq/competency-questions-v1.4.md FIX (2026-07-19): the photographer OPTIONAL joined AgentRole->Agent via acore:hasAgent, a property with 0 uses in the KG (same bug as CQ4/CQ-C1) — the KG reuses acore:hasAgentRole for both survey->AgentRole and AgentRole->Agent. Verified with rdflib: photographerName now binds ("Hüseyin Erdoğan") instead of coming back unbound. KG-completeness note (verified 2026-07-19): only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — the other 23 sessions' survey-RTI-XX individuals are referenced (e.g. via prov:wasGeneratedBy) but never declared as subjects (no type, no properties). So this query — correctly — returns exactly 1 row (RTI-03's full lineage), not 24. That is a KG-generation gap, not a query defect.

**Status:** 24 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX acore:   <https://w3id.org/arco/ontology/core/>
PREFIX foaf:    <http://xmlns.com/foaf/0.1/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?figureLabel ?acquisitionLabel ?photographerName ?modelLabel ?fittingSoftwareLabel
WHERE {
  ?acq a crmdig:D2_Digitization_Process ; rdfs:label ?acquisitionLabel ;
       crmdig:L1_digitized ?figure ;
       crmdig:L11_had_output ?raw .
  ?figure rdfs:label ?figureLabel .
  OPTIONAL {
    ?acq acore:hasAgentRole ?ar . ?ar acore:hasAgentRole ?ag . ?ag foaf:name ?photographerName .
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

---

## CQ20 — CQ-G3 — Where is a rock-art figure located, and which site is it part of? Exercises §9: the new CRM-typed rpm-rti:RockArtFigure / rpm-rti:RockArtSite, geo:lat/long/alt on the figure, and arco:isPartOf to the park/site. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-G3 — Where is a rock-art figure located, and which site is it part of? Exercises §9: the new CRM-typed rpm-rti:RockArtFigure / rpm-rti:RockArtSite, geo:lat/long/alt on the figure, and arco:isPartOf to the park/site. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 12 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX arco: <https://w3id.org/arco/ontology/arco/>
PREFIX geo:  <http://www.w3.org/2003/01/geo/wgs84_pos#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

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

---

## CQ21 — Which observations were produced during a given survey or investigation activity? v1.4 notes: - there is no chs:hasObservation. A survey reaches its 48 Observations through the ObservationCollection: chs:hasObservationCollection → chs:hasMember. - an Observation yields ONE result via chs:hasResult (the RAF acd:PhotographicDocumentation); the JPEG is a downstream derivative of rpm-rti:RAWDevelopment, not a sibling result. Data findings (verified 2026-07-19 with rdflib, not fixed per project decision to leave the KG/ontology alone): 1. Only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 48 rows, all from RTI-03. 2. chs:hasResult is asserted exactly ONCE in the whole KG — on the ObservationCollection itself, pointing to the Dataset (rpm-rti:ocoll-RTI-03 chs:hasResult rpm-rti:data-RTI-03), never on an individual chs:Observation. So ?resultLabel is unbound for all 48 rows; the "one result per observation" premise in the v1.4 notes above does not hold in this KG snapshot (see also cq-B2-jpeg-derivative.rq / CQ-B2, which surfaces the same gap directly).

**Question:** Which observations were produced during a given survey or investigation activity? v1.4 notes: - there is no chs:hasObservation. A survey reaches its 48 Observations through the ObservationCollection: chs:hasObservationCollection → chs:hasMember. - an Observation yields ONE result via chs:hasResult (the RAF acd:PhotographicDocumentation); the JPEG is a downstream derivative of rpm-rti:RAWDevelopment, not a sibling result. Data findings (verified 2026-07-19 with rdflib, not fixed per project decision to leave the KG/ontology alone): 1. Only rpm-rti:survey-RTI-03 has a populated Survey/ObservationCollection layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq for the full finding. This query correctly returns 48 rows, all from RTI-03. 2. chs:hasResult is asserted exactly ONCE in the whole KG — on the ObservationCollection itself, pointing to the Dataset (rpm-rti:ocoll-RTI-03 chs:hasResult rpm-rti:data-RTI-03), never on an individual chs:Observation. So ?resultLabel is unbound for all 48 rows; the "one result per observation" premise in the v1.4 notes above does not hold in this KG snapshot (see also cq-B2-jpeg-derivative.rq / CQ-B2, which surfaces the same gap directly).

**Status:** 1221 results (run at 21/07/2026 17:42:16)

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

## CQ22 — CQ-F4 — Can every activity of one acquisition session be enumerated uniformly as crm:E7_Activity, with its aat type? Exercises §2 (the point of the CRM alignment) together with §3. Acquisition (D2) and all processing steps (D10) should be reachable as E7_Activity and carry a crm:P2_has_type AAT code (data processing / modelling / saving). Tests whether the alignment actually enables cross-stage abstraction. Executions are gathered through the shared data-object chain, since there is no direct session->step link (see Gaps). Source:   iterations/iter4/cq/competency-questions-v1.4.md SIMPLIFIED (2026-07-21): the report recorded this as "Query error", which on inspection was a timeout (it never returned), caused by two compounding issues in the original query below — neither is a real ontology/data gap: 1. `?acq a crmdig:D2_Digitization_Process` matched far more than the 24 RTISurvey acquisitions it was meant to seed from. The iter8 KG mistakenly also types every individual chs:Observation (one per photo exposure — 1,137 of them) as crmdig:D2_Digitization_Process. Checked with rdflib: 24 real RTISurvey instances vs. 1,161 total D2_Digitization_Process instances. That's a KG data-quality bug worth fixing at the source eventually, but per project convention this file only works around it: the seed pattern now types `?acq` as rpm-rti:RTISurvey specifically (RTISurvey ⊑ D2_Digitization_Process, so this loses no legitimate rows). 2. The old UNION branch used `?obj rpm-rti:derivedFrom* ?seed`, a zero-or-more property path with an unbound start. Restricting issue #1 alone did not fix the timeout (confirmed: still 117s+ with rdflib) — the Kleene-star itself is the remaining cost. Replaced with fully explicit, depth-bounded joins over the known 2-3-stage pipeline (raw capture set -> RAWDevelopment -> developed set -> RTIFitting -> model [-> RTIExport]), since the process module's depth is fixed and small — no property path needed at all. Verified with rdflib against iter8: now terminates (vs. never returning before) with the correct 72 rows (24 sessions x {RTISurvey, RAWDevelopment, RTIFitting}; no RTIExport instances in this KG). Still ~117s in pure-Python rdflib against the 148k-triple graph — expect this to be far faster on the actual production endpoint (Jena/Fuseki), which is the recommended place to re-time it; the goal here was correctness and termination, not a fast local benchmark.

**Question:** CQ-F4 — Can every activity of one acquisition session be enumerated uniformly as crm:E7_Activity, with its aat type? Exercises §2 (the point of the CRM alignment) together with §3. Acquisition (D2) and all processing steps (D10) should be reachable as E7_Activity and carry a crm:P2_has_type AAT code (data processing / modelling / saving). Tests whether the alignment actually enables cross-stage abstraction. Executions are gathered through the shared data-object chain, since there is no direct session->step link (see Gaps). Source:   iterations/iter4/cq/competency-questions-v1.4.md SIMPLIFIED (2026-07-21): the report recorded this as "Query error", which on inspection was a timeout (it never returned), caused by two compounding issues in the original query below — neither is a real ontology/data gap: 1. `?acq a crmdig:D2_Digitization_Process` matched far more than the 24 RTISurvey acquisitions it was meant to seed from. The iter8 KG mistakenly also types every individual chs:Observation (one per photo exposure — 1,137 of them) as crmdig:D2_Digitization_Process. Checked with rdflib: 24 real RTISurvey instances vs. 1,161 total D2_Digitization_Process instances. That's a KG data-quality bug worth fixing at the source eventually, but per project convention this file only works around it: the seed pattern now types `?acq` as rpm-rti:RTISurvey specifically (RTISurvey ⊑ D2_Digitization_Process, so this loses no legitimate rows). 2. The old UNION branch used `?obj rpm-rti:derivedFrom* ?seed`, a zero-or-more property path with an unbound start. Restricting issue #1 alone did not fix the timeout (confirmed: still 117s+ with rdflib) — the Kleene-star itself is the remaining cost. Replaced with fully explicit, depth-bounded joins over the known 2-3-stage pipeline (raw capture set -> RAWDevelopment -> developed set -> RTIFitting -> model [-> RTIExport]), since the process module's depth is fixed and small — no property path needed at all. Verified with rdflib against iter8: now terminates (vs. never returning before) with the correct 72 rows (24 sessions x {RTISurvey, RAWDevelopment, RTIFitting}; no RTIExport instances in this KG). Still ~117s in pure-Python rdflib against the 148k-triple graph — expect this to be far faster on the actual production endpoint (Jena/Fuseki), which is the recommended place to re-time it; the goal here was correctness and termination, not a fast local benchmark.

**Status:** 72 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX crm:     <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?activityLabel ?activityClass ?aatType
WHERE {
  ?acq a rpm-rti:RTISurvey ; crmdig:L11_had_output ?raw .
  {
    BIND(?acq AS ?activity)
  } UNION {
    ?activity crmdig:L10_had_input ?raw ; a crmdig:D10_Software_Execution .
  } UNION {
    ?stage1 crmdig:L10_had_input ?raw ; crmdig:L11_had_output ?developed .
    ?activity crmdig:L10_had_input ?developed ; a crmdig:D10_Software_Execution .
  } UNION {
    ?stage1 crmdig:L10_had_input ?raw ; crmdig:L11_had_output ?developed .
    ?stage2 crmdig:L10_had_input ?developed ; crmdig:L11_had_output ?model .
    ?activity crmdig:L10_had_input ?model ; a crmdig:D10_Software_Execution .
  }
  ?activity a ?activityClass ; rdfs:label ?activityLabel .
  FILTER (?activityClass IN (rpm-rti:RTISurvey, rpm-rti:RAWDevelopment,
                             rpm-rti:RTIFitting, rpm-rti:RTIExport))
  OPTIONAL { ?activity crm:P2_has_type ?aatType }
}
ORDER BY ?activityLabel
```

---

## CQ23 — CQ-G4 — Which renderings were produced from a given RTI model? ⚠ Exercises §3's explicit model-vs-rendering distinction (rpm-rti:RTIRendering != rpm-rti:RTIModel). Surfaces a gap: the TBox provides no dedicated renderedFrom property, so this only works if a rendering is the L11_had_output of a D10 that took the model as L10_had_input (hence derivedFrom). If your data has renderings, decide whether an explicit link is warranted. Source:   iterations/iter4/cq/competency-questions-v1.4.md Verified 2026-07-19 with rdflib: 0 rows, confirmed — not a query bug. There are zero rpm-rti:RTIRendering individuals anywhere in the KG, exactly the gap already flagged with ⚠ above. Left unchanged per project decision: don't add example data or ontology terms to force a result.

**Question:** CQ-G4 — Which renderings were produced from a given RTI model? ⚠ Exercises §3's explicit model-vs-rendering distinction (rpm-rti:RTIRendering != rpm-rti:RTIModel). Surfaces a gap: the TBox provides no dedicated renderedFrom property, so this only works if a rendering is the L11_had_output of a D10 that took the model as L10_had_input (hence derivedFrom). If your data has renderings, decide whether an explicit link is warranted. Source:   iterations/iter4/cq/competency-questions-v1.4.md Verified 2026-07-19 with rdflib: 0 rows, confirmed — not a query bug. There are zero rpm-rti:RTIRendering individuals anywhere in the KG, exactly the gap already flagged with ⚠ above. Left unchanged per project decision: don't add example data or ontology terms to force a result.

**Status:** No results (run at 21/07/2026 17:42:16)

```sparql
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?modelLabel ?renderingLabel
WHERE {
  ?model a rpm-rti:RTIModel ; rdfs:label ?modelLabel .
  ?rendering a rpm-rti:RTIRendering ; rpm-rti:derivedFrom+ ?model ;
             rdfs:label ?renderingLabel .
}
ORDER BY ?modelLabel
```

---

## CQ24 — Which experts participated in the survey or investigation activity, and with which roles? v1.4 notes: - the AgentRole vocabulary is ArCo core (acore: = https://w3id.org/arco/ontology/core/), NOT the italia core namespace. - AgentRole -> person is acore:hasAgentRole (NOT acore:hasAgent — the KG reuses the same predicate for both survey->AgentRole and AgentRole->Agent; acore:hasAgent has 0 uses in the data). AgentRole -> role class is roapit:withRole. - acore:hasAgentRole is declared on crm:E7_Activity, so the RTISurvey (a D2 acquisition) and the D10 executions can each carry a role; querying the survey covers the acquisition. - person name is exposed via foaf:name (declared as annotation property in the profile). REVERTED (2026-07-21): the 2026-07-19 "FIX" below joined AgentRole->Agent via a second acore:hasAgentRole hop, working around an iter4-era KG where acore:hasAgent was declared but never asserted. As of iter8 the KG was regenerated to assert acore:hasAgent as designed (24 triples, one per session), so that workaround now matches nothing and returns 0 rows. Reverted to the correct join predicate, acore:hasAgent. Verified with rdflib against iter8: 0 -> 24 rows. Original 2026-07-19 note (kept for history, no longer applicable): "was joining via acore:hasAgent, an unused property (0 KG uses) — the query returned 0 rows."

**Question:** Which experts participated in the survey or investigation activity, and with which roles? v1.4 notes: - the AgentRole vocabulary is ArCo core (acore: = https://w3id.org/arco/ontology/core/), NOT the italia core namespace. - AgentRole -> person is acore:hasAgentRole (NOT acore:hasAgent — the KG reuses the same predicate for both survey->AgentRole and AgentRole->Agent; acore:hasAgent has 0 uses in the data). AgentRole -> role class is roapit:withRole. - acore:hasAgentRole is declared on crm:E7_Activity, so the RTISurvey (a D2 acquisition) and the D10 executions can each carry a role; querying the survey covers the acquisition. - person name is exposed via foaf:name (declared as annotation property in the profile). REVERTED (2026-07-21): the 2026-07-19 "FIX" below joined AgentRole->Agent via a second acore:hasAgentRole hop, working around an iter4-era KG where acore:hasAgent was declared but never asserted. As of iter8 the KG was regenerated to assert acore:hasAgent as designed (24 triples, one per session), so that workaround now matches nothing and returns 0 rows. Reverted to the correct join predicate, acore:hasAgent. Verified with rdflib against iter8: 0 -> 24 rows. Original 2026-07-19 note (kept for history, no longer applicable): "was joining via acore:hasAgent, an unused property (0 KG uses) — the query returned 0 rows."

**Status:** 24 results (run at 21/07/2026 17:42:16)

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
    ?agentRole acore:hasAgent    ?agent ;
               roapit:withRole    ?role .
    ?agent     foaf:name          ?agentName .
    ?role      rdfs:label         ?roleLabel .
}
ORDER BY ?surveyLabel ?agentName
```

---

## CQ25 — CQ-F5 — When did each pipeline activity run (time-spans)? Exercises the process-module temporal axes: crm:P4_has_time-span -> E52 with P82a/P82b, and the survey's own chs:hasTemporalScope -> tiapit:TimeInterval (start/end). Tests that the CHAD-AP time-span carrier is populated on activities, not only on the survey scope. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Question:** CQ-F5 — When did each pipeline activity run (time-spans)? Exercises the process-module temporal axes: crm:P4_has_time-span -> E52 with P82a/P82b, and the survey's own chs:hasTemporalScope -> tiapit:TimeInterval (start/end). Tests that the CHAD-AP time-span carrier is populated on activities, not only on the survey scope. Source:   iterations/iter4/cq/competency-questions-v1.4.md

**Status:** 48 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX crm:    <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX tiapit: <https://w3id.org/italia/onto/TI/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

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

## CQ26 — Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity? v1.4 notes: - property names unchanged (chs:usesEquipmentConfiguration, chs:usesEquipment); only the chs: namespace was corrected. - the EquipmentConfiguration is also an add:MeasurementCollection carrying the 4 exposure measurements (see CQ8); its Hardware is linked via chs:usesEquipment. KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq. This query correctly returns 2 rows (the 2 hardware items on RTI-03's EquipmentConfiguration).

**Question:** Which hardware, software, and technical configurations were used to conduct a specific survey or investigation activity? v1.4 notes: - property names unchanged (chs:usesEquipmentConfiguration, chs:usesEquipment); only the chs: namespace was corrected. - the EquipmentConfiguration is also an add:MeasurementCollection carrying the 4 exposure measurements (see CQ8); its Hardware is linked via chs:usesEquipment. KG-completeness note (verified 2026-07-19 with rdflib): only rpm-rti:survey-RTI-03 has a populated Survey layer in the current iter4 KG — see cq-chsodp1-survey-target.rq / cq-A1-survey-figure.rq. This query correctly returns 2 rows (the 2 hardware items on RTI-03's EquipmentConfiguration).

**Status:** 48 results (run at 21/07/2026 17:42:16)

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

## CQ27 — What interpretations or claims are supported by the observations produced during a survey? !!! NOT COVERED BY rupemagna-rti 1.4 !!! The profile declares chs:Interpretation (⊑ crmsci:S6_Data_Evaluation) but does NOT profile any interpretation→observation link (no chs:basedOn) nor an interpretation→claim link (no chs:supports). RTI acquisition is modelled directly as a survey/digitisation pipeline, not as interpretation (see the comment on acd:PhotoInterpretationRendering). To restore this CQ you must first add to the ontology, e.g.: rpm-rti:basedOn  a owl:ObjectProperty ; rdfs:subPropertyOf crmsci:O8_observed ;   # or a suitable S6→S4 link rdfs:domain chs:Interpretation ; rdfs:range chs:Observation . rpm-rti:supports a owl:ObjectProperty ; rdfs:domain chs:Interpretation ; rdfs:range crm:E13_Attribute_Assignment . Best-effort placeholder: enumerate any Interpretation individuals currently present. (Returns empty against the standard v1.4 example data.) Re-verified 2026-07-19 with rdflib against iterations/iter4/rupe-magna-knowledge-graph.ttl + rupemagna-rti-1_5.2.ttl (ontology + data merged): 0 rows, confirmed. This is not a query bug — there are zero chs:Interpretation individuals in the KG, and the ontology still declares no basedOn/supports property. Left unchanged per project decision: fix the other broken CQs' queries, but don't add speculative ontology terms or fabricated example data for the interpretation layer.

**Question:** What interpretations or claims are supported by the observations produced during a survey? !!! NOT COVERED BY rupemagna-rti 1.4 !!! The profile declares chs:Interpretation (⊑ crmsci:S6_Data_Evaluation) but does NOT profile any interpretation→observation link (no chs:basedOn) nor an interpretation→claim link (no chs:supports). RTI acquisition is modelled directly as a survey/digitisation pipeline, not as interpretation (see the comment on acd:PhotoInterpretationRendering). To restore this CQ you must first add to the ontology, e.g.: rpm-rti:basedOn  a owl:ObjectProperty ; rdfs:subPropertyOf crmsci:O8_observed ;   # or a suitable S6→S4 link rdfs:domain chs:Interpretation ; rdfs:range chs:Observation . rpm-rti:supports a owl:ObjectProperty ; rdfs:domain chs:Interpretation ; rdfs:range crm:E13_Attribute_Assignment . Best-effort placeholder: enumerate any Interpretation individuals currently present. (Returns empty against the standard v1.4 example data.) Re-verified 2026-07-19 with rdflib against iterations/iter4/rupe-magna-knowledge-graph.ttl + rupemagna-rti-1_5.2.ttl (ontology + data merged): 0 rows, confirmed. This is not a query bug — there are zero chs:Interpretation individuals in the KG, and the ontology still declares no basedOn/supports property. Left unchanged per project decision: fix the other broken CQs' queries, but don't add speculative ontology terms or fabricated example data for the interpretation layer.

**Status:** No results (run at 21/07/2026 17:42:16)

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

## CQ28 — How are post-processed outputs (developed image sets, RTI models, renderings, published distributions) related to the underlying acquisition activity? v1.4 notes: - chs:Observation / chs:produces are the wrong spine here. The processing chain lives in the Process Module: a crmdig:D2 acquisition L11_had_output the RawCaptureSet, then D10 software executions (RAWDevelopment, RTIFitting, RTIExport) chain via L10/L11. - rpm-rti:derivedFrom is the shortcut over (L11i_was_output_of ∘ L10_had_input); the KG asserts it explicitly at every step (RTIModel -> DevelopedImageSet -> RawCaptureSet), so this works without a reasoner. - each data object is published through rpm-rti:isDistributedAs -> dcat:Distribution. FIX (2026-07-19): the original query returned 15 noisy rows — one per rdf:type of each output (including blank-node types and owl:NamedIndividual), because ?outputType was unconstrained. Also, distributions in the KG are inconsistently labelled: some carry rdfs:label (e.g. the PTM distribution), others only dct:title (e.g. the JPEG export) — a plain rdfs:label join silently dropped the latter. Fixed by: (1) restricting ?outputType to the four v1.4 process-module classes with a FILTER, (2) DISTINCT, (3) COALESCE(rdfs:label, dct:title) for the distribution label. Verified with rdflib against iterations/iter4/rupe-magna-knowledge-graph.ttl: now returns exactly 3 clean rows (RawCaptureSet -> DevelopedImageSet -> RTIModel) for RTI-03.

**Question:** How are post-processed outputs (developed image sets, RTI models, renderings, published distributions) related to the underlying acquisition activity? v1.4 notes: - chs:Observation / chs:produces are the wrong spine here. The processing chain lives in the Process Module: a crmdig:D2 acquisition L11_had_output the RawCaptureSet, then D10 software executions (RAWDevelopment, RTIFitting, RTIExport) chain via L10/L11. - rpm-rti:derivedFrom is the shortcut over (L11i_was_output_of ∘ L10_had_input); the KG asserts it explicitly at every step (RTIModel -> DevelopedImageSet -> RawCaptureSet), so this works without a reasoner. - each data object is published through rpm-rti:isDistributedAs -> dcat:Distribution. FIX (2026-07-19): the original query returned 15 noisy rows — one per rdf:type of each output (including blank-node types and owl:NamedIndividual), because ?outputType was unconstrained. Also, distributions in the KG are inconsistently labelled: some carry rdfs:label (e.g. the PTM distribution), others only dct:title (e.g. the JPEG export) — a plain rdfs:label join silently dropped the latter. Fixed by: (1) restricting ?outputType to the four v1.4 process-module classes with a FILTER, (2) DISTINCT, (3) COALESCE(rdfs:label, dct:title) for the distribution label. Verified with rdflib against iterations/iter4/rupe-magna-knowledge-graph.ttl: now returns exactly 3 clean rows (RawCaptureSet -> DevelopedImageSet -> RTIModel) for RTI-03.

**Status:** 1005 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:     <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX crmdig:  <http://www.cidoc-crm.org/extensions/CRMdig/>
PREFIX rpm-rti: <https://w3id.org/rupemagna-rti/ontology#>
PREFIX dct:     <http://purl.org/dc/terms/>
PREFIX dcat:    <http://www.w3.org/ns/dcat#>
PREFIX rdfs:    <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?acquisitionLabel ?outputLabel ?outputType ?distributionLabel
WHERE {
    ?acquisition a crmdig:D2_Digitization_Process ;
                 rdfs:label            ?acquisitionLabel ;
                 crmdig:L11_had_output ?rawSet .

    # the raw set itself plus everything derived from it downstream
    ?output rpm-rti:derivedFrom* ?rawSet ;
            rdfs:label           ?outputLabel .

    OPTIONAL {
        ?output a ?outputType .
        FILTER (?outputType IN (rpm-rti:RawCaptureSet, rpm-rti:DevelopedImageSet,
                                 rpm-rti:RTIModel, rpm-rti:RTIRendering))
    }

    OPTIONAL {
        ?output rpm-rti:isDistributedAs ?distribution .
        OPTIONAL { ?distribution rdfs:label ?distLabel1 }
        OPTIONAL { ?distribution dct:title  ?distLabel2 }
        BIND (COALESCE(?distLabel1, ?distLabel2) AS ?distributionLabel)
    }
}
ORDER BY ?acquisitionLabel ?outputLabel
```

---

## CQ29 — Which acquisition parameters (exposure time, ISO, aperture, focal length) characterised a specific photographic acquisition cycle within a survey? Session-level parameters are add:Measurement instances grouped by the chs:EquipmentConfiguration (which IS an add:MeasurementCollection). v1.4 notes: - the numeric value property is muapit:value (MU namespace), NOT add:value. - add:hasMeasurement / add:measurementType are the a-dd properties (same URIs, add: prefix). - EquipmentConfiguration does NOT carry add:hasMeasurement directly: it points via add:hasMeasurementCollection to a separate MeasurementCollection individual, and the 4 exposure measurements hang off THAT collection. - measurement-type and unit individuals (rdfs:label) are declared in the ontology (TBox), not in the instance data — the query needs both graphs loaded (Fuseki's default/union graph, or `g.parse()` both files) or the type/unit labels won't bind. - measurement units carry both @en and @it rdfs:label — filtered to @en to avoid duplicate rows per language. REVERTED (2026-07-21): the 2026-07-19 "FIX" below inserted an intermediate add:hasMeasurementCollection hop, working around an iter4-era KG shape. As of iter8 the KG matches the ontology's actual design (changelog.md §5: EquipmentConfiguration is itself an add:MeasurementCollection and carries add:hasMeasurement directly, no separate collection individual), so that hop now matches nothing and returns 0 rows. Reverted to the direct join. Verified with rdflib against iter8: 0 -> 97 rows (24 sessions x 4 params, except RTI-26 which has 5 — a real double focal-length measurement in the data, not a query artifact). Original 2026-07-19 note (kept for history, no longer applicable): "the original query joined chs:EquipmentConfiguration directly to add:hasMeasurement, skipping the intermediate add:hasMeasurementCollection hop — it returned 0 rows."

**Question:** Which acquisition parameters (exposure time, ISO, aperture, focal length) characterised a specific photographic acquisition cycle within a survey? Session-level parameters are add:Measurement instances grouped by the chs:EquipmentConfiguration (which IS an add:MeasurementCollection). v1.4 notes: - the numeric value property is muapit:value (MU namespace), NOT add:value. - add:hasMeasurement / add:measurementType are the a-dd properties (same URIs, add: prefix). - EquipmentConfiguration does NOT carry add:hasMeasurement directly: it points via add:hasMeasurementCollection to a separate MeasurementCollection individual, and the 4 exposure measurements hang off THAT collection. - measurement-type and unit individuals (rdfs:label) are declared in the ontology (TBox), not in the instance data — the query needs both graphs loaded (Fuseki's default/union graph, or `g.parse()` both files) or the type/unit labels won't bind. - measurement units carry both @en and @it rdfs:label — filtered to @en to avoid duplicate rows per language. REVERTED (2026-07-21): the 2026-07-19 "FIX" below inserted an intermediate add:hasMeasurementCollection hop, working around an iter4-era KG shape. As of iter8 the KG matches the ontology's actual design (changelog.md §5: EquipmentConfiguration is itself an add:MeasurementCollection and carries add:hasMeasurement directly, no separate collection individual), so that hop now matches nothing and returns 0 rows. Reverted to the direct join. Verified with rdflib against iter8: 0 -> 97 rows (24 sessions x 4 params, except RTI-26 which has 5 — a real double focal-length measurement in the data, not a query artifact). Original 2026-07-19 note (kept for history, no longer applicable): "the original query joined chs:EquipmentConfiguration directly to add:hasMeasurement, skipping the intermediate add:hasMeasurementCollection hop — it returned 0 rows."

**Status:** 97 results (run at 21/07/2026 17:42:16)

```sparql
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX add:    <https://w3id.org/arco/ontology/denotative-description/>
PREFIX muapit: <https://w3id.org/italia/onto/MU/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?configLabel ?paramTypeLabel ?paramValue ?unitLabel
WHERE {
    ?config a chs:EquipmentConfiguration ;
            rdfs:label                    ?configLabel ;
            add:hasMeasurement  ?measurement .
    ?measurement add:measurementType ?paramType ;
                 muapit:value        ?paramValue .
    ?paramType rdfs:label ?paramTypeLabel .

    OPTIONAL {
        ?measurement muapit:hasMeasurementUnit ?unit .
        ?unit        rdfs:label                ?unitLabel .
        FILTER (LANG(?unitLabel) = "en")
    }
}
ORDER BY ?configLabel ?paramTypeLabel
```

---

