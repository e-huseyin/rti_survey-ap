# Plan 2 — Dataset Correction

**Status:** draft · **Date:** 2026-06-11

Plan 1 ([`plan_1_ontology_cleaning`](../plan_1_ontology_cleaning/README.md)) corrected the
**ontology**: it stripped validation cardinalities into SHACL, fixed the OWL-2-DL punning,
and made the file parse. Plan 2 turns to the **data**: the actual instance graph in
[`tests/data/rupe-magna-final.ttl`](../../tests/data/rupe-magna-final.ttl) — the current full
graph (83 091 lines). The `…_annotated.ttl` file is a **cropped, hand-marked copy** used only
for its `### TOCHECK : DELETE` notes; **edit the full file.**

## The deliverable

➡️ **[data-correction-todo.md](data-correction-todo.md)** — a prioritised, assignable TODO
list for the data-entry colleagues.

It is built from three inputs, cross-checked against each other:

| Input | What it contributes |
|---|---|
| [Plan 1 correction backlog](../plan_1_ontology_cleaning/correction-backlog.md) (section **D** + **C2/C3**) | the data gaps left unresolved when Plan 1 closed |
| `### TOCHECK : DELETE` annotations in `…_annotated.ttl` | the file-hygiene items (embedded TBox + SPARQL leftovers) |
| [iter1 validation reports](../iter1/validation/) | the SHACL violations and the ontology-vs-KG usage analysis |

Every item was then **re-checked directly against the full `rupe-magna-final.ttl`** so the
list reflects the version colleagues actually edit (not the cropped annotated copy).

## Headline findings

- **File hygiene (P0):** the data file embeds ontology declarations and SPARQL `PREFIX`
  blocks, and its tail is **~24 concatenated mini-documents**, each re-emitting a full prefix
  header (with a latent `rm-unit:` prefix conflict). Consolidate to one clean document. *(The
  file still parses — this is cleanliness, not a blocker.)*
- **Scope gap (P1):** the dataset series reference **40** sessions but only **24** datasets
  exist — **16 are undefined**. Decide 24-vs-40 with the domain expert.
- **`RTI-40` is short one observation** (47 of 48; `DSCF6430`/`DSCF6440` absent).
- **No interpretation data** exists yet for any survey.
- **6 of the 8 iter1 SHACL violations are already fixed** in the full file — they only need a
  clean re-run to confirm (see the *Re-verify* section of the TODO).
