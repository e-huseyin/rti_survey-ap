# Iteration 1 — RTI Photographic Survey (worked test case)

[← Plan 1](README.md) · Milestone **M1** · Test case `T₁ = (MS, CQ, GoT, TBox, ABox, SQ)` + SHACL

The core modelet: the RTI acquisition **session** as an activity that uses a method
and an equipment configuration, is carried out by a photographer, happens in a
time-span, and observes a figure on a site. Addresses backlog
**A1–A5, A7, B4, B5, B6, D4, E1** ([backlog](correction-backlog.md)).

> This page is the template every other iteration follows. The Turtle below is a
> **modelet sketch**, not the final ontology — keep it small (SAMOD: ≤ ~7 entities).

---

## MS — Motivating Scenario

**Name:** *RTI photographic survey of a rock-art figure.*

**Description.** A photographer documents an engraved figure on the *Rupe Magna* site
by running a **Reflectance Transformation Imaging** session. In one session the
photographer, using a fixed equipment configuration (a 48-LED dome and a camera), takes
a series of photographs of a single figure over a short, continuous time-span. Each
session targets exactly one figure but is always also *about* the whole site. The
person's involvement is recorded as a role (Photographer). The session is identified by
a session code such as `RTI-05`.

**Example 1.** Session `RTI-05` was carried out by Hüseyin Erdoğan as Photographer on
2024-… , using equipment configuration `econf RTI-05`, applying the RTI method, and
observed *The Praying Figure with Spiral* (`F01`) on the Rupe Magna site. It produced an
observation collection of 48 photographs. (Quality: ✓✓ Gold — see
[Dataset Catalogue](../../docs/wiki/Dataset-Catalogue.md).)

**Example 2.** Session `RTI-24` was carried out by the same photographer and observed
*The Second Warrior Figure*; here the role link points at the wrong agent — a data
defect ([D4](correction-backlog.md)).

## CQ — Informal competency questions

| Id | Question | Expected outcome | Example answer | Depends on |
|---|---|---|---|---|
| **CQ1.1** | Which figure and which site did a given session observe? | figure + site | `RTI-05` → `F01`, `rupe-magna` | — |
| **CQ1.2** | Which method did a session use? | method label | `RTI-05` → "Reflectance Transformation Imaging" | — |
| **CQ1.3** | Who carried out a session, and in which role? | agent + role | `RTI-05` → Hüseyin Erdoğan, Photographer | — |
| **CQ1.4** | When did a session take place (start / end)? | two dates | `RTI-05` → start, end | — |
| **CQ1.5** | Which equipment configuration did a session use? | config | `RTI-05` → `econf RTI-05` | CQ-2.x |

CQ1.1–1.4 refine [CQ1, CQ2, CQ4](../../tests/competency-questions/) already in the repo.

## GoT — Glossary of terms

| Term | Definition |
|---|---|
| RTI session | A single Reflectance Transformation Imaging acquisition activity on one figure, identified by a session code. |
| method | The acquisition technique applied by a session; here always RTI. |
| photographer role | The role an agent plays when carrying out an RTI session. |
| time-span | The continuous period during which the session was carried out. |
| observed figure | The engraved figure that the session documents. |
| site | The rock-art surface the figure is part of; every session is also about the site. |

## TBox — modelet sketch

```turtle
@prefix rm:     <https://w3id.org/rupemagna/ontology/> .
@prefix chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#> .
@prefix core:   <https://w3id.org/arco/ontology/core/> .
@prefix arco:   <https://w3id.org/arco/ontology/arco/> .
@prefix time:   <http://www.w3.org/2006/time#> .
@prefix owl:    <http://www.w3.org/2002/07/owl#> .
@prefix rdfs:   <http://www.w3.org/2000/01/rdf-schema#> .

rm:RTISession a owl:Class ;
    rdfs:subClassOf chs:CulturalHeritageSurvey .          # local class, external NOT patched (A1)

# Reuse, do not redeclare, these object properties from chs/core:
#   chs:usesMethod, chs:usesEquipmentConfiguration, chs:isSurveyOf, core:hasAgentRole
# Add the correct survey→target property (B5): chs:isSurveyOf  (NOT chs:isSurveyOn)

rm:hasSessionTimeSpan a owl:ObjectProperty ;               # B4: time modelled explicitly
    rdfs:domain rm:RTISession ; rdfs:range time:Interval .

# Method individual (B6)
rm-method:rti a owl:NamedIndividual, chs:Method ;
    rdfs:label "Reflectance Transformation Imaging (RTI)"@en .
```

Cardinality lives in **SHACL**, not OWL ([A6](correction-backlog.md)). Alignment to
`crmsci:S4` / `crm:E7` goes in the **separate** alignment module
([vocab map](vocabulary-mapping.md#alignment-module-kept-separate)), resolving **E1**.

## ABox — exemplar dataset (RTI-05)

```turtle
@prefix rm-survey: <https://w3id.org/rupemagna/resource/survey/> .
@prefix rm-econf:  <https://w3id.org/rupemagna/resource/equipment-config/> .
@prefix rm-role:   <https://w3id.org/rupemagna/resource/role/> .
@prefix rm-agent:  <https://w3id.org/rupemagna/resource/agent/> .
@prefix rm-fig:    <https://w3id.org/rupemagna/resource/figure/> .
@prefix rm-site:   <https://w3id.org/rupemagna/resource/site/> .

rm-survey:RTI-05 a rm:RTISession ;
    chs:usesMethod                  rm-method:rti ;
    chs:usesEquipmentConfiguration  rm-econf:RTI-05 ;
    chs:isSurveyOf                  rm-fig:F01 , rm-site:rupe-magna ;   # figure + site
    core:hasAgentRole               rm-role:RTI-05-photographer ;
    rm:hasSessionTimeSpan [ a time:Interval ;
        time:hasBeginning [ time:inXSDDate "2024-09-01"^^xsd:date ] ;
        time:hasEnd       [ time:inXSDDate "2024-09-01"^^xsd:date ] ] .

rm-role:RTI-05-photographer a core:AgentRole ;
    roapit:isRoleOf  rm-agent:huseyin-erdogan ;   # instance-level, not owl:hasValue (A5)
    roapit:withRole  "Photographer" .
```

The ABox must encode **both** MS examples — include the `RTI-24` defect case so the
SHACL data test *fails red* on `D4` until the data is corrected (negative test).

## SQ — SPARQL (one per CQ)

```sparql
# CQ1.1 — figure + site observed by a session
PREFIX chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?session ?target ?targetLabel WHERE {
  ?session a/rdfs:subClassOf* chs:CulturalHeritageSurvey ;
           chs:isSurveyOf ?target .
  OPTIONAL { ?target rdfs:label ?targetLabel }
} ORDER BY ?session
```

```sparql
# CQ1.3 — agent + role carrying out a session
PREFIX chs:    <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#>
PREFIX core:   <https://w3id.org/arco/ontology/core/>
PREFIX roapit: <http://www.ontologydesignpatterns.org/ont/ro/roapit.owl#>
SELECT ?session ?agent ?role WHERE {
  ?session chs:usesMethod ?m ; core:hasAgentRole ?ar .
  ?ar roapit:isRoleOf ?agent ; roapit:withRole ?role .
} ORDER BY ?session
```

Provide `cq1_1.rq … cq1_5.rq`; the **query test** passes when each returns the MS
expected outcome.

## SHACL — data-test shape (the seventh artifact)

```turtle
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix rm:   <https://w3id.org/rupemagna/ontology/> .
@prefix chs:  <http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#> .
@prefix core: <https://w3id.org/arco/ontology/core/> .

rm:RTISessionShape a sh:NodeShape ;
    sh:targetClass rm:RTISession ;
    sh:property [ sh:path chs:usesMethod ;
                  sh:hasValue rm-method:rti ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path chs:usesEquipmentConfiguration ;
                  sh:class chs:EquipmentConfiguration ; sh:qualifiedMinCount 1 ; sh:qualifiedMaxCount 1 ;
                  sh:qualifiedValueShape [ sh:class chs:EquipmentConfiguration ] ] ;
    sh:property [ sh:path chs:isSurveyOf ;            # figure
                  sh:class arco:ArchaeologicalProperty ; sh:minCount 2 ] ;
    sh:property [ sh:path chs:isSurveyOf ;            # site (fixed value)
                  sh:hasValue rm-site:rupe-magna ] ;
    sh:property [ sh:path core:hasAgentRole ;
                  sh:qualifiedValueShape [ sh:path roapit:withRole ; sh:hasValue "Photographer" ] ;
                  sh:qualifiedMinCount 1 ; sh:qualifiedMaxCount 1 ] .
```

This replaces the OWL cardinality restrictions ([A6](correction-backlog.md)) and
encodes the `SurveyShape` constraints from
[CulturalHeritageSurvey](../../docs/wiki/CulturalHeritageSurvey.md), already corrected
for [Fix A](../../docs/wiki/Validation.md#fix-a--issurveyof-property-name).

## Test report (the M1 gate)

| Test | Pass criterion |
|---|---|
| Model test | `rm:RTISession` modelet consistent under HermiT; covers MS; IRIs self-explanatory. |
| Data test | RTI-05 ABox consistent; **SHACL green**; RTI-24 negative case flags D4. |
| Query test | `cq1_1`…`cq1_5` run on TBox+ABox; results = MS expected outcomes. |

On green → release **M1**, then SAMOD step 2 (merge into current model) and step 3
(refactor, applying [A1–A7](correction-backlog.md)).
