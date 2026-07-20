# Iterations Summary — Ontology/KG Evolution via SHACL & X-DigCheck

**Tooling provenance:** the reports throughout `iterations/` are produced by three
scripts in the sibling repo **X-DigCheck** (`PycharmProjects/X-DigCheck`), the
D3ARCHEO pilot's ontology-QA toolkit:

- `owl2shacl.py` — auto-generates SHACL shapes from the ontology's OWL axioms
- `validate_shapes.py` — runs pySHACL per shape against a KG sample → the
  `shacl-report-*.md` files
- `analyze_ontology.py` — diffs ontology vs. KG (unused ontology terms vs.
  undeclared KG terms) → the `ontology-analysis-*.md` files

This is step 6 ("generate + validate shapes") of the eXtreme Design (XD)
methodology cycle, applied to the **Rupe Magna** rock-art RTI survey dataset
(CHS-ODP pattern).

## The loop, iteration by iteration

| Iter | Ontology/KG change | X-DigCheck coverage diff | SHACL result | Fixes made |
|---|---|---|---|---|
| **iter0** (baseline) | — | 14 undeclared KG classes, 49 undeclared properties, 18 unused classes, 29 unused properties | 8/14 shapes failing | — |
| **iter1** | Pipeline (SPARQL construct) fixes A–G: `isSurveyOn`→`isSurveyOf`, added `usesMethod`, inverse properties `isEquipmentConfigurationOf`/`isMemberOf`, shape bug fix (maxCount 1→2) | Coverage **collapsed**: 14→3, 49→11, 18→0, 29→3 | Loose auto-shapes: 8→2 failing. A second, hand-tightened shape set intentionally re-exposed 8 **real data gaps** (RTI-38 aperture, RTI-34 equipment, RTI-40 missing observation, RTI-07 missing distribution, RTI-24 role) | Pipeline-level construct fixes |
| **iter2** | No ontology/KG change for 2 weeks — coverage numbers identical to iter1 | unchanged | Two parallel shape tracks emerge: loose auto-shapes (2/11 failing) vs. strict manual shapes (7/8 failing, same 5 data gaps) | — |
| **iter3** | **Architectural rewrite** v1.0 OWL/XML → v1.4 Turtle: dropped `owl:imports`, consolidated namespaces into `rpm-rti:`, added full **CIDOC-CRM/CRMdig alignment**, built an activity chain (Survey→RAWDevelopment→RTIFitting→Export), split Equipment into Hardware/Software, reified AgentRole, moved all cardinality out of OWL into SHACL-only | Ontology classes jumped 18→61 (then 57 on rerun); unused classes spiked to **84%** — expected, since the KG hadn't been regenerated against the new TBox yet | 13 of 22 shapes "no data" (new CRM classes have nothing to validate); new genuine violation (rock-art figures not typed under new class) | TBox-only iteration — deliberately shows the tooling catching a TBox/ABox mismatch |
| **iter4** (latest) | KG regenerated with new `rpm-rti:`/CRM prefixes — confirms alignment with v1.4/1.5 ontology | **Run 2026-07-19**: 60 ontology classes / 85 properties vs. 67 KG classes / 87 properties. Unused classes **84%→15%** (9/60), unused properties **60%→14%** (12/85) — the KG has largely caught up to the v1.4 TBox. 16 undeclared KG classes / 14 undeclared properties remain, almost all raw CIDOC-CRM/CRMsci/DUL terms (`crm:E54_Dimension`, `dul:Collection`, `crmsci:S4_Observation`, `crm:E36_Visual_Item`…) used in the data but not in the loaded ontology module — the same "validator doesn't load the full import closure" false-positive pattern flagged in `docs/wiki/Validation.md` | **Run 2026-07-19**: 26 shapes — **19 passing, 6 failing, 1 no-data** (`CulturalInstituteOrSite`, unused concept). Failures cluster on one session, **RTI-03**: `Measurement` (6× — `add:measurementType` values untyped as `add:MeasurementType`), `CulturalHeritageSurvey`/`Dataset`/`Distribution` (`acd:isSurveyOn`/`dct:spatial` pointing at the site individual without it typed `arco:ArchaeologicalProperty`), `Dataset`'s `prov:wasGeneratedBy` (not typed `crm:E7_Activity`), and one `D10_Software_Execution` input-typing gap | Ontology-side fixes done implicitly by the KG regeneration; remaining 6 violations are real, narrow data-typing gaps concentrated on RTI-03 and the site individual |

> **Note on iter3/iter4 numbers:** both validation runs were executed against a **sample of the data**, not the full production KG (see the small "Triples sampled" counts per shape, e.g. 34–57). Read the iter3 84%-unused / iter4 15%-unused figures as directionally reliable but not exhaustive — a full-graph run would give the definitive count, and is the natural next step now that the loop has restarted.

## The parallel track: `plan_1_ontology_cleaning` + `plan_2`

These aren't more numbered snapshots — they're a slower, more disciplined
correction process applied directly to the *shipped* ontology
(`src/ontology/rupemagna-rti-ontology.owl`), combining **SAMOD** (test-driven
iteration) with **XD** (pattern reuse), where SHACL is folded in as a formal 7th
SAMOD artifact — every modelling change must ship a passing shape.

- **plan_1** (ontology side): fixed two blocking XML parse bugs, then
  systematically stripped every `owl:qualifiedCardinality`/`owl:hasValue`
  restriction out of the OWL into 8 shapes (`tests/shapes/shacl_from_onto/`),
  fixed OWL-2-DL punning on Dublin Core properties, corrected
  `isSurveyOn`→`isSurveyOf`. Iterations 4/5/7 (quality evaluation, geometry,
  interpretation data) are planned but not yet built.
- **plan_2** (data side): explicitly framed as "plan_1 fixed the ontology, plan_2
  fixes the data" — built from the plan_1 backlog, `TOCHECK: DELETE`
  annotations, and **iter1's SHACL/coverage reports** directly. Findings: 16 of
  40 referenced dataset-series sessions don't exist as datasets, RTI-40 is
  missing 1/48 observations, no interpretation data exists for any survey. It
  notes 6 of iter1's 8 SHACL violations are already fixed in the full data file,
  pending a clean re-run.

## Overall trajectory

The X-DigCheck loop (SHACL + coverage analysis) is doing exactly its job: it
drove a sharp, well-documented cleanup in iter0→iter1, then iter3's ambitious
CRM-alignment rewrite immediately showed up as a coverage regression because the
ABox lagged the TBox — which is the tool working as designed, not a failure.
iter4 closes that loop: the regenerated KG now passes 19/26 SHACL shapes and has
cut unused-ontology-term rates from 84%→15% (classes) and 60%→14% (properties).
What's left is narrow and concrete rather than structural — six violations, all
tracing back to one session (**RTI-03**) and its site-typing link, plus a set of
raw CIDOC-CRM/DUL terms the analysis tool flags as "undeclared" only because it
doesn't load the full import closure (a known, previously-documented false-positive
pattern, not a real gap). The `plan_1`/`plan_2` track is the more rigorous parallel
effort and has resolved most of the structural/OWL-2-DL debt already; RTI-03's
typing gap is now the most concrete open item across both tracks.
