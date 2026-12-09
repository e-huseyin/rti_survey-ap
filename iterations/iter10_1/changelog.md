# Changelog — Validation re-run: iter10 → iter10_1

Comparing `iterations/iter10` against `iterations/iter10_1`. No modelling or data
change: ontology (1.7), knowledge graph (21/07/2026), SHACL shapes and CQs are
identical copies of iter10. Only the validation reports were regenerated.

## 1. Why this iteration exists

- iter10's SHACL report ("Triples validated (full CBD)", 32/42) was produced by a
  validator version that no longer exists in X-DigCheck, so it cannot be compared
  with any new validation.
- iter10_1 re-validates the same snapshot with the current X-DigCheck portal
  (commit cdb2061), the same method used for iter11.

## 2. Results (X-DigCheck portal, 08/12/2026)

| | iter10 (original) | iter10_1 |
|---|---|---|
| CQs with results | 26/28 | 26/28 |
| SHACL shapes passing | 32/42 (full CBD) | 32/54 (sampled, 50 triples/class) |
| Ontology analysis | 75 classes · 92 properties | unchanged |

The SHACL totals differ (42 vs 54) because the current portal counts the 42 shapes
of the automatic export plus the 12 manual shapes.
