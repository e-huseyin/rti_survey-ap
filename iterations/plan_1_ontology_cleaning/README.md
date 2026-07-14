# Plan 1 — Test-Driven Correction of the Rupe Magna RTI Ontology

**Status:** draft · **Author:** OE team · **Date:** 2026-06-10
**Methodology:** [SAMOD](methodology.md#samod) (Peroni 2016) + [eXtreme Design / XD](methodology.md#xd) (Presutti et al.)
**Source material:** [`docs/methods/`](../../docs/methods/) (the two method papers) · the
[wiki](../../docs/wiki/Home.md) · the vocabulary inventory
([infinity-survey-inventory](https://aschimmenti.codeberg.page/infinity-survey-inventory/)).

This plan turns the loose findings in the wiki ([Gap Analysis](../../docs/wiki/Gap-Analysis.md),
[Validation](../../docs/wiki/Validation.md), [Ontology Refactor Checklist](../../docs/wiki/Ontology-Refactor-Checklist.md))
into a **test-driven, iterative correction process**. Each correction is delivered as a
SAMOD **test case** — a sextuple `(MS, CQ, GoT, TBox, ABox, SQ)` — extended with a
**SHACL** shape as the data-validation layer.

## Pages in this plan

| Page | Purpose |
|---|---|
| [methodology.md](methodology.md) | How we apply SAMOD + XD here; the three test types; how SHACL plugs in; naming & repo conventions. |
| [vocabulary-mapping.md](vocabulary-mapping.md) | Each domain concept → candidate CIDOC CRM / external vocabulary, with reuse decisions. |
| [correction-backlog.md](correction-backlog.md) | The concrete defects (from the wiki) turned into a prioritised backlog, each assigned to an iteration. |
| [ontology-annotations-resolutions.md](ontology-annotations-resolutions.md) | Every inline annotation in `rupemagna-rti-ontology.owl` (`TOCHECK`, `REPLACE BY`, `TO MOVE IN SHACL`, …) with its resolution — **including two blocking structural bugs that stop the file parsing.** |
| [iteration-1-rti-survey.md](iteration-1-rti-survey.md) | **Fully worked** test case: the core RTI survey modelet (MS, CQs, GoT, TBox, ABox, SPARQL, SHACL). |
| [iteration-4-quality-evaluation.md](iteration-4-quality-evaluation.md) | **Fully worked** test case for the headline *refutation / quality-analysis* use case. |
| [remaining-iterations.md](remaining-iterations.md) | Outlines for iterations 2, 3, 5, 6, 7. |

## Why test-driven, and why now

The ontology currently **patches imported standard classes**, **double-types Dublin
Core properties** (breaking OWL 2 DL), **hard-codes data** in `owl:hasValue`
restrictions, and mixes **validation cardinalities into OWL** instead of SHACL — see
[Ontology Refactor Checklist](../../docs/wiki/Ontology-Refactor-Checklist.md). SAMOD's
small-step, data-first loop is the right antidote: every change is justified by a
motivating scenario, exercised by exemplar data, and checked by a query + a SHACL run
before it is merged.

## The iteration roadmap

The domain decomposes into **7 modelets**, each its own SAMOD iteration and milestone.
Iterations are ordered middle-out: the core activity first, then the things it depends
on, then publication and interpretation.

| It. | Modelet (motivating scenario) | Headline concepts | Primary external vocabularies | Milestone |
|---|---|---|---|---|
| **1** | [RTI Photographic Survey](iteration-1-rti-survey.md) | Survey activity, method, agent role, time-span | CRM `E7`/`S4`, CHS-ODP, `core:AgentRole`, OWL-Time / `ti` | **M1** |
| **2** | Equipment & Acquisition Parameters | Equipment config, dome+camera, EXIF measurements | CRM `S21`/`E16`, CRMdig `D8`/`D14`, `a-dd`, `muapit`, AAT | **M2** |
| **3** | Observation & Photographic Outputs | 48 observations, JPEG/RAF, digitisation | CRMdig `D1`/`D2`/`D9`, `a-cd`, `f-entry`, PREMIS | **M3** |
| **4** | [Quality Evaluation & Selection](iteration-4-quality-evaluation.md) | Quality tier, refutation, who/why | CRMsci `S6`, CRMinf `I2`/`I4`, HiCO, ORCA | **M4** |
| **5** | Figure, Site & Geometry | Archaeological property, figure⊑site, WKT | CRM `E25`/`E27`/`E53`, CRMgeo, GeoSPARQL, `arco` | **M5** |
| **6** | Dataset Publication & Rights | Dataset, series, distribution, licence, provenance | DCAT, DataCite, CC-REL / ODRL, PROV-O / PAV | **M6** |
| **7** | Interpretation & Iconography | Iconographic reading of figures | CRMinf, VIR, ICON, ICONCLASS, CRMsci `S5` | **M7** |

After M7, run a final consolidation pass (XD *refactor* step): merge all modelets,
re-run the full test suite + SHACL, and confirm OWL 2 DL with a reasoner.

## Definition of done (per iteration)

An iteration's milestone is released only when **all three SAMOD tests pass** plus the
SHACL layer:

1. **Model test** — modelet is consistent (reasoner) and covers its motivating scenario.
2. **Data test** — exemplar ABox is consistent against the modelet **and validates
   green** against the iteration's SHACL shapes.
3. **Query test** — every informal CQ has a SPARQL query that runs on TBox+ABox and
   returns the expected outcome.

See [methodology.md](methodology.md#definition-of-done) for the full checklist and the
target repository layout for iteration artifacts.

## Relationship to the existing repo

- The **CHS-ODP backbone stays** — it is the chosen content ODP and already drives the
  [competency questions](../../tests/competency-questions/). We *align* to CIDOC CRM and *reuse*
  targeted external vocabularies for the gaps, rather than rewriting from scratch — see
  [vocabulary-mapping.md](vocabulary-mapping.md).
- Existing SHACL shapes in `tests/shapes/shacl_to_owl/V0/` become the starting point for each
  iteration's data test; defects logged in [Validation](../../docs/wiki/Validation.md)
  (Fix A–G + pending gaps) are scheduled in [correction-backlog.md](correction-backlog.md).
