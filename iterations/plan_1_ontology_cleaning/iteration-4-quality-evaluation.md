# Iteration 4 — Quality Evaluation & Selection (worked test case)

[← Plan 1](README.md) · Milestone **M4** · Test case `T₄` + SHACL

The **headline use case**: *some RTI datasets are refuted after human quality analysis*
([Competency Questions](../../docs/wiki/Competency-Questions.md)). This modelet adds the
quality-analysis act, the quality tier, the refutation justification, and the analyst —
none of which exist in the current model. Addresses backlog **A1, A7, E5** and
introduces a new modelet built on **CRMsci `S6 Data Evaluation`** + **CRMinf**
([vocab map §4](vocabulary-mapping.md#4--quality-evaluation--selection--the-refutation-use-case)).

---

## MS — Motivating Scenario

**Name:** *Quality analysis and selection of an RTI dataset.*

**Description.** After acquisition, an analyst evaluates each RTI dataset and assigns it
a **quality tier** — *Gold*, *Silver*, *Usable*, or *Rejected*. A rejected dataset
carries a **justification** stating why (e.g. out-of-focus sphere, light infiltration,
incomplete set, inconsistent resolution). The evaluation is an act carried out by an
agent (the analyst), targets one dataset, and yields both the tier and the justification.
Only non-rejected datasets are *selected* for downstream RTI output. Of 40 sessions, 24
are selected.

**Example 1.** `RTI-05` is evaluated as **Gold** ("Set di dati ottimale"); selected.

**Example 2.** `RTI-01` is evaluated as **Rejected**, justified by "out-of-focus sphere,
incomplete set (47 images), double light"; not selected.

**Example 3.** `RTI-04` is **Rejected** ("light infiltration"), even though acquired
with otherwise good parameters — showing the tier is an analyst's belief, not a function
of the parameters alone.

## CQ — Informal competency questions

| Id | Question | Expected outcome | Example | Depends on |
|---|---|---|---|---|
| **CQ4.1** | Which datasets were **refuted** after human analysis? | list of datasets | `RTI-01`, `RTI-02`, `RTI-04`, … | — |
| **CQ4.2** | **Why** was a dataset refuted? | justification text/entity | `RTI-01` → "out-of-focus sphere; 47 imgs; double light" | CQ4.1 |
| **CQ4.3** | **Who** analysed a dataset? | analyst | `RTI-01` → analyst | — |
| **CQ4.4** | Under which **quality tier** was a dataset captured? | tier concept | `RTI-05` → Gold | — |
| **CQ4.5** | Which datasets were **selected**? | list | the 24 non-rejected | CQ4.4 |

These formalise the four derived questions of the refutation use case in
[Competency Questions](../../docs/wiki/Competency-Questions.md).

## GoT — Glossary of terms

| Term | Definition |
|---|---|
| quality evaluation | An act in which an analyst judges the quality of an acquired RTI dataset. |
| quality tier | The graded outcome of a quality evaluation: Gold, Silver, Usable, or Rejected. |
| refutation justification | The reason a dataset was judged Rejected, as text and/or a typed cause. |
| analyst | The agent who carries out a quality evaluation (distinct from the photographer). |
| selected dataset | A dataset whose tier is not Rejected and which proceeds to RTI output. |

## TBox — modelet sketch (CRMsci S6 + CRMinf)

```turtle
@prefix rm:     <https://w3id.org/rupemagna/ontology/> .
@prefix crmsci: <http://www.cidoc-crm.org/extensions/crmsci/> .
@prefix crminf: <http://www.cidoc-crm.org/extensions/crminf/> .
@prefix crm:    <http://www.cidoc-crm.org/cidoc-crm/> .
@prefix skos:   <http://www.w3.org/2004/02/skos/core#> .
@prefix dcat:   <http://www.w3.org/ns/dcat#> .

rm:QualityEvaluation a owl:Class ;
    rdfs:subClassOf crmsci:S6_Data_Evaluation .            # reuse CRMsci

rm:evaluatesDataset a owl:ObjectProperty ;
    rdfs:domain rm:QualityEvaluation ; rdfs:range dcat:Dataset .
rm:assignsTier a owl:ObjectProperty ;
    rdfs:domain rm:QualityEvaluation ; rdfs:range skos:Concept .  # tier ∈ rm-quality scheme
rm:hasJustification a owl:ObjectProperty ;
    rdfs:domain rm:QualityEvaluation ; rdfs:range crminf:I4_Proposition_Set .
# analyst: crm:P14 carried out by + P14.1 in the role of  (alignment module)

# Controlled tier scheme (SKOS)
rm-quality:scheme a skos:ConceptScheme .
rm-quality:gold , rm-quality:silver , rm-quality:usable , rm-quality:rejected
    a skos:Concept ; skos:inScheme rm-quality:scheme .
```

## ABox — exemplar dataset

```turtle
rm-eval:RTI-01 a rm:QualityEvaluation ;
    rm:evaluatesDataset rm-data:RTI-01 ;
    rm:assignsTier      rm-quality:rejected ;
    crm:P14_carried_out_by rm-role:analyst-1 ;
    rm:hasJustification [ a crminf:I4_Proposition_Set ;
        crm:P3_has_note "Out-of-focus sphere; incomplete set (47 images); double light."@it ;
        crm:P2_has_type rm-cause:out-of-focus , rm-cause:incomplete-set , rm-cause:double-light ] .

rm-eval:RTI-05 a rm:QualityEvaluation ;
    rm:evaluatesDataset rm-data:RTI-05 ;
    rm:assignsTier      rm-quality:gold ;
    crm:P14_carried_out_by rm-role:analyst-1 .
```

Encode at least one of each tier so CQ4.1/4.4/4.5 have non-empty results.

## SQ — SPARQL

```sparql
# CQ4.1 — datasets refuted after analysis
PREFIX rm: <https://w3id.org/rupemagna/ontology/>
PREFIX rm-quality: <https://w3id.org/rupemagna/resource/quality/>
SELECT ?dataset WHERE {
  ?eval a rm:QualityEvaluation ;
        rm:evaluatesDataset ?dataset ;
        rm:assignsTier rm-quality:rejected .
} ORDER BY ?dataset
```

```sparql
# CQ4.2 — why refuted (justification + typed causes)
PREFIX rm: <https://w3id.org/rupemagna/ontology/>
PREFIX crm: <http://www.cidoc-crm.org/cidoc-crm/>
SELECT ?dataset ?note ?cause WHERE {
  ?eval rm:evaluatesDataset ?dataset ;
        rm:assignsTier <https://w3id.org/rupemagna/resource/quality/rejected> ;
        rm:hasJustification ?j .
  OPTIONAL { ?j crm:P3_has_note ?note }
  OPTIONAL { ?j crm:P2_has_type ?cause }
}
```

```sparql
# CQ4.5 — selected datasets (tier ≠ rejected)
PREFIX rm: <https://w3id.org/rupemagna/ontology/>
PREFIX rm-quality: <https://w3id.org/rupemagna/resource/quality/>
SELECT ?dataset ?tier WHERE {
  ?eval rm:evaluatesDataset ?dataset ; rm:assignsTier ?tier .
  FILTER (?tier != rm-quality:rejected)
} ORDER BY ?dataset
```

## SHACL — data-test shape

```turtle
rm:QualityEvaluationShape a sh:NodeShape ;
    sh:targetClass rm:QualityEvaluation ;
    sh:property [ sh:path rm:evaluatesDataset ;
                  sh:class dcat:Dataset ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path rm:assignsTier ;
                  sh:in ( rm-quality:gold rm-quality:silver rm-quality:usable rm-quality:rejected ) ;
                  sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path crm:P14_carried_out_by ; sh:minCount 1 ] ;
    # If rejected, a justification is required:
    sh:sparql [ sh:message "A rejected dataset must carry a justification." ;
        sh:select """
          SELECT $this WHERE {
            $this <https://w3id.org/rupemagna/ontology/assignsTier>
                  <https://w3id.org/rupemagna/resource/quality/rejected> .
            FILTER NOT EXISTS { $this <https://w3id.org/rupemagna/ontology/hasJustification> ?j }
          }""" ] .
```

## Test report (the M4 gate)

| Test | Pass criterion |
|---|---|
| Model test | `rm:QualityEvaluation ⊑ crmsci:S6` consistent; CRMinf justification covers MS examples 1–3. |
| Data test | tiers + justifications validate; the rejected-without-justification SPARQL shape fires only on bad data. |
| Query test | CQ4.1–4.5 return the catalogue's refuted/selected partition ([Dataset Catalogue](../../docs/wiki/Dataset-Catalogue.md)). |

**Decision needed (E5):** confirm a distinct *analyst* role vs. reusing the
photographer. This is the one open requirement gating M4.
