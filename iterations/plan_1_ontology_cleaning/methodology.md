# Methodology — SAMOD + XD applied to the correction

[← Plan 1](README.md)

We combine two agile, test-driven, pattern-based ontology methodologies from
[`docs/methods/`](../../docs/methods/):

- <a id="samod"></a>**SAMOD** — *Simplified Agile Methodology for Ontology Development*
  (Peroni 2016, `samod-1.pdf`). Iterative, data-first, test-driven. Each iteration
  produces a **test case** and releases a **milestone**.
- <a id="xd"></a>**eXtreme Design (XD)** — *eXtreme Design with Content ODPs*
  (Presutti, Daga, Gangemi, Blomqvist, `pap21.pdf`). Pattern-based: competency
  questions are **Local Use Cases (LUC)** matched against the **Generic Use Cases
  (GUC)** of Content ODPs, which are then specialised and reused.

The synthesis: **SAMOD gives the loop and the tests; XD gives the pattern-matching
discipline for choosing what to reuse** (see [vocabulary-mapping.md](vocabulary-mapping.md)).

## The SAMOD test case (sextuple + SHACL)

Each iteration `n` produces a test case `Tₙ = (MS, CQ, GoT, TBox, ABox, SQ)`:

| Symbol | Artifact | Here |
|---|---|---|
| **MS** | Motivating Scenario — a named story with ≥1 worked example | drawn from the [Dataset Catalogue](../../docs/wiki/Dataset-Catalogue.md) & [Competency Questions](../../docs/wiki/Competency-Questions.md) |
| **CQ** | Informal competency questions (id, question, expected outcome, example, depends-on) | extend the 8 in [`tests/competency-questions/`](../../tests/competency-questions/) |
| **GoT** | Glossary of terms (term → natural-language definition) | domain language, close to the DE's wording |
| **TBox** | The **modelet** — a small stand-alone OWL 2 model | `rm:` local classes, aligned to externals |
| **ABox** | Exemplar dataset implementing every MS example | one real session, e.g. `RTI-05` |
| **SQ** | SPARQL 1.1 queries, one per CQ | runnable on TBox+ABox |

**Extension for this project — SHACL as the validation layer.** SAMOD checks data with
*unit tests*; we already maintain SHACL shapes, so each test case gains a **seventh
artifact, a SHACL shape graph**, and the SAMOD *data test* is executed **as a SHACL
run** (green = pass). This is the only deviation from vanilla SAMOD and it is
deliberate — it keeps validation cardinalities in SHACL, exactly as the
[Refactor Checklist §4](../../docs/wiki/Ontology-Refactor-Checklist.md) demands.

## The three tests (the gate for every milestone)

| Test | Inputs | Formal check | Rhetorical check |
|---|---|---|---|
| **Model test** | MS, TBox, GoT | TBox is consistent (HermiT/Pellet/ELK); passes unit tests | covers the MS; vocabulary is appropriate |
| **Data test** | MS, TBox, ABox | TBox stays consistent with ABox; **SHACL validates green** | ABox describes every MS example; model is self-explanatory |
| **Query test** | TBox, ABox, CQ, SQ | each SPARQL query is well-formed and runs on TBox+ABox | each CQ maps to an appropriate query whose result matches the expected outcome |

<a id="definition-of-done"></a>
### Definition of done (per iteration)

- [ ] MS written in the DE's language, with ≥1 worked example from a real session.
- [ ] Every CQ has an id, expected outcome, example answer, and depends-on list.
- [ ] GoT covers every term that becomes a class/property/individual.
- [ ] Modelet built **middle-out**, **small** (Miller 7±2 entities), reusing patterns.
- [ ] **Model test** passes (reasoner clean).
- [ ] ABox encodes every MS example; **data test** passes; **SHACL green**.
- [ ] One SPARQL query per CQ; **query test** passes with expected outcomes.
- [ ] Test case committed under `iterations/<milestone>/` and added to the Bag of Tests.

## SAMOD's three iterative steps (applied per modelet)

1. **Define a new test case** — collect requirements with the DE, build the modelet,
   run model→data→query tests, add `Tₙ` to the Bag of Tests. → milestone.
2. **Merge** the new modelet into the current model; update every test case in the Bag
   of Tests to point at the new merged TBox; re-run all tests (formal requirements
   only). → milestone.
3. **Refactor** the merged model (focus on the part just added) per good practice;
   re-run all tests. → milestone. If another scenario remains, iterate; else stop.

## Modelling principles (SAMOD §3.1, enforced in code review)

- **Keep it small** — ≤ ~7 classes / individuals / data props / object props per modelet.
- **Use patterns** — prefer documented Content ODPs and widely-adopted vocabularies
  ([vocabulary-mapping.md](vocabulary-mapping.md)); match CQs (LUC) to ODP GUCs (XD).
- **Middle-out** — define the basic concepts first, then super/sub-classes as needed.
- **Keep it simple** — model the scenario, *not* inference, at first; no premature axioms.
- **Self-explanatory entities** — non-opaque IRIs; **no** reliance on labels to convey meaning.

### Naming conventions (SAMOD)

| Kind | Convention | Example |
|---|---|---|
| Class | Capitalised, CamelCase | `RTIPhotographicSurvey` |
| Object property | verb-first, camelCase | `usesEquipmentConfiguration` |
| Data property | verb-first + object name | `hasDigitalFileName` |
| Individual | lower-case, dash-separated | `rti-05`, `quantitative-vagueness` |

> Local `rm:` classes are minted in the project namespace and declared
> `rdfs:subClassOf` / `owl:equivalentClass` of the external class, per
> [Refactor Checklist §1](../../docs/wiki/Ontology-Refactor-Checklist.md). Standard
> classes (`dcat:Dataset`, `foaf:Person`, CRM `E*`) are **never** patched directly.

## Target repository layout for iteration artifacts

```
iterations/
  plan_1/                     ← this plan
  M1-rti-survey/
    motivating-scenario.md    ← MS
    competency-questions.md   ← CQ (informal)
    glossary.md               ← GoT
    modelet.ttl               ← TBox (OWL 2)
    abox.ttl                  ← ABox (exemplar: RTI-05)
    queries/cq*.rq            ← SQ (SPARQL)
    shapes.ttl                ← SHACL (data test)
    test-report.md            ← model/data/query + SHACL results
  M2-equipment/  …
```

Milestone folders (`M1`…`M7`) hold the released snapshot of each iteration; the merged
model accumulates in `src/ontology/` as the *current model*.
