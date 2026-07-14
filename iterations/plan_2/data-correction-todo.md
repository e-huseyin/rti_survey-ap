# Plan 2 — Dataset Correction TODO

**Status:** draft · **Date:** 2026-06-11 · **Audience:** RTI / data-entry colleagues
**Target file:** [`tests/data/rupe-magna-final.ttl`](../../tests/data/rupe-magna-final.ttl)
(the current, full graph — 83 091 lines, ~4.4 MB).
**Scope:** corrections to the **DATA** only. Ontology corrections are tracked separately in
[`plan_1_ontology_cleaning`](../plan_1_ontology_cleaning/README.md) and are **out of scope here**.

## How this list was built — and verified

This TODO carries forward the **unresolved data items** from Plan 1 (the data rows of the
[correction backlog](../plan_1_ontology_cleaning/correction-backlog.md) — section **D**, plus
**C2/C3**), the inline annotations in the marked-up copy
[`rupe-magna-final_annotated.ttl`](../../tests/data/rupe-magna-final_annotated.ttl) (its
`### TOCHECK : DELETE` notes), and the
[iteration-1 validation reports](../iter1/validation/).

> **Re-validated against the full file.** The `_annotated.ttl` is a **cropped, hand-marked
> copy**; the file colleagues actually edit is **`rupe-magna-final.ttl`**. Every item below
> was re-checked directly against that full file. Result: **all the completeness gaps are
> real** (they are not cropping artefacts), and the structural mess is in fact **larger** in
> the full file. Line numbers below refer to `rupe-magna-final.ttl`.

> **The SHACL report is partly stale.** Every failing focus node in
> [`shacl-report-2026-06-11(1).md`](../iter1/validation/shacl-report-2026-06-11(1).md) was
> checked against the full file. **6 of the 8 violations are already fixed in the data** (the
> report predates those edits). Tasks are tagged **🔴 LIVE** (still broken) or
> **🟢 RE-VERIFY** (already fixed in data; just confirm with a clean run).

> **Note on parsing.** The file *does* parse: the embedded `PREFIX …` blocks are SPARQL-style
> Turtle directives (valid Turtle 1.1) and `prov:` is declared (line 572) before its first use
> (line 603). So the items below are **cleanliness / completeness**, not a parse blocker.

---

## Priority 0 — File hygiene (do first; gives a clean, single-document graph)

The data file still carries **TBox (ontology) declarations** and **SPARQL-pipeline leftovers**
inside the instance data, and its tail is **~24 separate mini-documents glued together**, each
re-emitting a full prefix header. (The `_annotated` copy flags these with `### TOCHECK :
DELETE`; the full file carries the same content **unmarked**.)

| # | Task | Where (full file) | Source |
|---|---|---|---|
| **T1** | **Delete the embedded TBox block** — the `owl:Ontology` header + the *Object Properties* / *Data Properties* / *Classes* / *Individuals* declaration blocks (≈ **lines 60–180**, 71 `rdf:type owl:Class/ObjectProperty/DatatypeProperty .` lines). These re-declare ontology terms and belong in `src/ontology/`, not the data — and they re-introduce the OWL-2-DL punning Plan 1 just removed. | lines ~60–180 | annotations `### TOCHECK : DELETE` |
| **T2** | In the same pass, drop the **retired property** `chs:isSurveyOn` (line ~90). It was replaced by `chs:isSurveyOf` in Plan 1; the data already uses `chs:isSurveyOf` (25×), so this declaration is dead. | line ~90 | Plan 1 §S2 / B5 |
| **T3** | **Remove the embedded SPARQL `PREFIX …` blocks** (2 blocks, ≈ **lines 563–2573**) — CONSTRUCT-pipeline leftovers. ⚠️ **First move any *used* binding into the single `@prefix` header** (notably `prov:`). The facade-x prefixes `fx:` / `xyz:` are declared but **never used** (0 triples) — safe to drop outright. | lines ~563–2573 | annotations `### TOCHECK : DELETE` |
| **T4** | **Collapse the ~24 concatenated tail documents into one.** From line ~79527 to EOF the file is one repeated block (PTM distributions + GeoSPARQL geometry, one per session), each re-emitting a **complete `@prefix` header** (`@prefix owl:` appears **25×** in the file). Keep the per-session *data*, delete the **24 repeated headers**, and serve the whole thing under **one** prefix header at the top. | lines ~79527–EOF | structural review |
| **T5** | **Unify the `rm-unit:` prefix.** The top header binds `rm-unit:` → `…/resource/unit/` (line 43); every tail header re-binds it → `…/resource/measurement-unit/` (24×). The conflict is **currently latent** (the tail blocks don't actually reference `rm-unit:`, so no triple is mis-IRI'd today) — but it must be resolved to **one** IRI when you merge headers in T4, or a future edit in the tail will silently point at the wrong units. Also declare `geosparql:` and `prov:` **once** in the unified header. | line 43 vs 79547+ | structural review |

After T1–T5: re-serialise to a single clean Turtle document — one prefix header, **no**
`PREFIX` lines, **no** `owl:Class`/`owl:ObjectProperty` declarations, one `rm-unit:` binding.

---

## Priority 1 — Data completeness gaps (real holes — confirmed in the full file)

| # | Task | Status | Source |
|---|---|---|---|
| **T6** | **16 datasets are referenced but never defined.** The `dcat:DatasetSeries` entries (F01–F11) list **40** `dcat:seriesMember` datasets (one per session RTI-01…RTI-40), but only **24** `dcat:Dataset` individuals exist (also 24 surveys, 24 observation collections). The missing 16 cause the `DatasetSeries — Value does not have class dcat:Dataset` SHACL violations. **Decide with the DE and act:** either (a) build the full session entities for the 16, or (b) trim the dangling `dcat:seriesMember` references. The project text claims **40 sessions**; only **24** are modelled. | 🔴 LIVE | SHACL `DatasetSeries` · backlog C2 |
| **T7** | **`rm-ocoll:RTI-40` has 47 observations, not 48.** Members span `DSCF6406–DSCF6454` with **`DSCF6430` and `DSCF6440` absent** (47 present). Add the missing observation (2 results + measurements) to reach 48, **or** confirm the session captured fewer frames and adjust the expected count. | 🔴 LIVE | SHACL `ObservationCollection` · backlog D2 |
| **T8** | **No interpretation data exists.** Zero `chs:Interpretation` / `hasInterpretation` in the full file. If interpretation is in scope for the release, author the entities; otherwise log it explicitly deferred. | 🔴 LIVE | backlog D5 |

### The 16 missing datasets (T6)

```
RTI-01  RTI-02  RTI-04  RTI-06  RTI-11  RTI-13  RTI-14  RTI-19
RTI-25  RTI-27  RTI-29  RTI-30  RTI-31  RTI-32  RTI-36  RTI-39
```

(Defined today: RTI-03, 05, 07, 08, 09, 10, 12, 15, 16, 17, 18, 20, 21, 22, 23, 24, 26, 28,
33, 34, 35, 37, 38, 40 = 24 datasets.)

---

## Priority 1 — Re-verify (already fixed in the full file; confirm with a clean SHACL run)

The iteration-1 SHACL report flagged these, but the **full file already contains the fixes**.
Do **not** re-edit — re-run SHACL after the P0 pass and confirm each goes green. Listed so
nothing is silently assumed.

| # | Report violation | Current state in `rupe-magna-final.ttl` | Backlog |
|---|---|---|---|
| **V1** | `rm-meas:RTI-38-aperture` — missing value / type / unit | ✅ `muapit:value 10.0`, `a-dd:measurementType rm-mtype:f-number`, `muapit:hasMeasurementUnit rm-unit:f-stop` | D3 |
| **V2** | `rm-survey:RTI-37` — `hasAgentRole` value not an `AgentRole` | ✅ one `core:hasAgentRole → rm-role:RTI-37-photographer` | — |
| **V3** | `rm-role:RTI-24-photographer` — missing `withRole` / `isRoleOf` | ✅ `isRoleOf rm-agent:huseyin-erdogan`, `withRole "Photographer"` | D4 |
| **V4** | `rm-econf:RTI-34` — missing camera / measurement collection | ✅ `usesEquipment fujifilm-xs20 + rti-dome`, `hasMeasurementCollection rm-mcoll:RTI-34` | C1 |
| **V5** | `rm-obs:DSCF6442` — must have 2 results | ✅ `hasResult DSCF6442-raw + DSCF6442-jpg` | D1 |
| **V6** | `rm-data:RTI-07` — must have ≥2 distributions | ✅ `dcat:distribution RTI-07-raw + RTI-07-jpg` | D1 |

> If any of V1–V6 still fails after the merge, it is most likely a **CBD/sampling artefact** of
> the validator (backlog **C2**): validate against the **full** KG, not a per-node sample, so
> the `rdf:type` of referenced nodes resolves.

---

## Priority 2 — Consistency checks (sweep all 24 sessions)

| # | Task | Source |
|---|---|---|
| **T9** | Confirm the pipeline-added inverse properties are present **uniformly** on all 24 sessions: `chs:isMemberOf` (obs→coll), `chs:isEquipmentConfigurationOf` (econf→survey), `chs:usesMethod` (obs→method). | backlog C3 |
| **T10** | Confirm every figure / site that should carry geometry has its `geosparql:Geometry` + `geo:asWKT` (from the tail blocks), and that the WGS84 `geo:lat/long/alt` on `rm-site:rupe-magna` agrees with the WKT. | analysis report (undeclared `geo:asWKT`) |
| **T11** | After T6, re-check that the `schema:numberOfItems` / “48 JPG and 48 RAF” description claims match the actual `chs:hasMember` and `dcat:distribution` counts per session. | data review |

---

## Definition of done (Plan 2)

1. `rupe-magna-final.ttl` is **one** Turtle document, single prefix header, **one** `rm-unit:`
   binding, **no** embedded TBox, **no** SPARQL `PREFIX` lines.
2. SHACL against the **full** KG (`tests/shapes/shacl_from_onto/`) reports **0 violations** — T6 & T7
   resolved, V1–V6 confirmed green.
3. Dataset scope explicitly decided: **24 sessions** (series trimmed to match) **or** **40
   sessions** (the 16 missing ones built).
4. Interpretation (T8) authored or explicitly logged as deferred.

## Quick map: Plan 1 backlog → Plan 2 task

| Plan 1 item | Plan 2 |
|---|---|
| D1 (2nd result / 2nd distribution) | V5, V6 (verify) |
| D2 (RTI-40 < 48) | **T7** |
| D3 (RTI-38 measurement) | V1 (verify) |
| D4 (RTI-24 role) | V3 (verify) |
| D5 (no interpretation) | **T8** |
| C1 (usesEquipment = 2) | V4 (verify) |
| C2 (validate full KG / DatasetSeries) | **T6** + verify note |
| C3 (inverse assertions) | T9 |
| annotations `TOCHECK : DELETE` | **T1–T5** |
