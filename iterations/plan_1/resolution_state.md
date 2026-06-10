# Plan 1 — Resolution State Log

Running, issue-by-issue log of corrections applied to
[`ontology/rupemagna-rti-ontology.owl`](../../ontology/rupemagna-rti-ontology.owl),
following [plan_1](README.md) and
[ontology-annotations-resolutions.md](ontology-annotations-resolutions.md).

Each entry records: **the issue → the decision taken with the user → the change applied
(with the comment added to the OWL) → status.**

**Status legend:** ⬜ awaiting decision · 🔧 applied · ✅ verified (parses / reasoner) · ⏭️ deferred

| Issue | Title | Backlog | Status |
|---|---|---|---|
| S1 | Undeclared `skos:` prefix | S1 | ✅ |
| S2 | 6 unclosed `owl:ObjectProperty` stubs | S2 | ✅ |
| §1 | Imports — keep CHS / drop ArCo root | A7 | ✅ |
| §2 | Authorship — add all members | A5 | ⏭️ deferred |
| §3 | OWL 2 DL punning (DC/schema properties) | A2, A3 | ✅ |
| §4 | Survey restrictions → SHACL + strip hard-coded values | A6, A5, B5 | ✅ |
| §5 | `REPLACE BY` measurement object properties | A2/B2 | ✅ |
| §6 | Measurement unit / file-size SKOS matches | B7/E4 | ✅ |

---

## Iteration 0 — Structural pre-flight (make the file parse)

### S1 — Undeclared `skos:` prefix ✅
- **Issue:** `skos:exactMatch/closeMatch/notation` used (lines 103–105, 120–122, 148, …)
  but no `xmlns:skos` in the root → XML parse failed (*unbound prefix, line 148*). A
  duplicate SKOS annotation-property block also existed.
- **Decision (user):** *Declare + dedupe* — add the namespace to the root and remove the
  duplicate block.
- **Change applied:**
  - Added `xmlns:skos="http://www.w3.org/2004/02/skos/core#"` to the `<rdf:RDF …>` root.
  - Removed the duplicate `<!-- ADDED -->` SKOS block; kept the single set in the
    "SKOS mappings" section.
  - OWL comments added: `ITERATION 0 (S1): xmlns:skos declared …` and
    `ITERATION 0 (S1): duplicate SKOS annotation-property declarations removed …`.
- **Status:** ✅ verified — `xml.dom.minidom` parses the file; SKOS declarations now = 3.

### S2 — 6 unclosed `owl:ObjectProperty` stubs ✅
- **Issue:** `hasSurvey`, `isSurveyOn`, `usesEquipmentConfiguration`, `usesEquipment`,
  `hasObservationCollection`, `hasMember` opened but never closed → 24 opens vs 18 closes,
  breaking the XML.
- **Decision (user):** *Minimal self-close, defer* — self-close as bare references now;
  full specialization into local `rm:` sub-properties deferred to iteration 1. Use the
  correct `chs:isSurveyOf`.
- **Change applied:**
  - Replaced the 6 unclosed stubs with self-closed `<owl:ObjectProperty rdf:about="…"/>`
    bare references, preserving the descriptive comments.
  - The former `chs:isSurveyOn` stub is now declared as **`chs:isSurveyOf`** (B5 / Fix A).
  - OWL comment added: `ITERATION 0 (S2): … self-closed … specialization DEFERRED to
    iteration 1 … isSurveyOn → isSurveyOf …`.
- **Carry-over (iteration 1):** the cardinality restriction on `CulturalHeritageSurvey`
  still references `chs:isSurveyOn` (line ~535) — to be reconciled when that restriction
  moves to SHACL (A6 / B5).
- **Status:** ✅ verified — file parses; ObjectProperty tags balanced (18 open + 9
  self-closed = 18 closes).

> **Iteration 0 complete** — the ontology is well-formed XML again. A full DL-reasoner /
> `rdflib` check is recommended in your own environment (rdflib was not installed here).

---

## Iteration 1 — RTI Survey corrections

### §1 — Imports: keep CHS-ODP, slim ArCo ✅
- **Issue:** annotations *"WE may keep it"* (CHS import) and *"We may delete it"* (ArCo
  root import). Importing the full ArCo network closure is heavy and largely redundant.
- **Decision (user):** *Drop ArCo root only* — keep CHS-ODP, the 3 ArCo modules
  (a-cd/a-dd/core), dcat/dct/foaf/geo, and muapit/roapit/tiapit.
- **Change applied:** removed `<owl:imports …/arco/ontology/arco/>`; replaced both
  TOCHECK comments with `ITERATION 1 (§1)` notes explaining the keep/remove rationale.
  Imports reduced 12 → 11.
- **Status:** ✅ verified — file parses; remaining imports confirmed.

### §2 — Authorship: add all members ⏭️
- **Issue:** annotation *"WE HAVE TO ADD IT ALL THE MEMBERS WHO HELPS US"* (on
  `dct:creator`). Two ORCIDs present: `…0918` (Hüseyin Erdoğan), `…9037` (?).
- **Decision (user):** *Defer* — keep the two existing `dct:creator` ORCIDs; revisit once
  the full team list is finalised.
- **Change:** none (OWL left as-is).
- **Status:** ⏭️ deferred — **TODO:** collect contributor names/ORCIDs/roles, then model
  (recommended: `foaf:Person` individuals + `dct:creator`/`dct:contributor`).

### §3 — OWL 2 DL punning (DC / schema properties) ✅
- **Issue:** seven IRIs declared **both** as `owl:AnnotationProperty` and as an
  object/datatype property → OWL 2 DL violation; plus the `dct:created` header `xsd:date`
  vs range `xsd:dateTime` clash (A3).
- **Decision (user):** *Keep data properties, drop annotation dups* — one type per IRI;
  remove the redundant annotation declarations and the patched `rdfs:domain/range`.
- **Change applied:**
  - Removed the `owl:AnnotationProperty` declarations for `dct:creator/license/created/
    issued/identifier/format` and `schema:identifier`; kept `dct:title`/`dct:description`
    as annotations.
  - Removed `rdfs:range foaf:Person` from `dct:creator`; removed domain/range from
    `dct:created` (A3) and `dct:issued`. Datatypes now enforced in SHACL.
  - `ITERATION 1 (§3 …)` comments added at each change.
- **Status:** ✅ verified — script confirms each of the 7 IRIs has exactly one
  declaration type; no annotation↔object/datatype punning remains; file parses.

### §4 — Survey restrictions → SHACL + strip hard-coded values ✅
- **Issue:** the "TO MOVE IN SHACL" `owl:qualifiedCardinality` restrictions and the
  "TO THE DATA?" `owl:hasValue` restrictions embed validation/data in the OWL classes
  (A6/A5); the `CulturalHeritageSurvey` restriction still used the wrong `chs:isSurveyOn` (B5).
- **Decision (user):** *Iteration-1 scope* — strip the `CulturalHeritageSurvey`
  cardinalities and the `core:AgentRole` `owl:hasValue`; **and generate the matching SHACL
  in a new `shapes/shacl_from_onto/` folder at the same time** (user request). Other
  classes' restrictions left for iterations 2/3/6.
- **Change applied:**
  - OWL: removed the 4 cardinality restrictions on `chs:CulturalHeritageSurvey` and the
    `owl:hasValue` on `core:AgentRole`; added `ITERATION 1 (§4)` comments pointing to the
    new shapes; retired `chs:isSurveyOn` (now only `chs:isSurveyOf`); refreshed the header
    diagram + S2 NOTE so no stale `isSurveyOn` remains.
  - SHACL **generated**: `shapes/shacl_from_onto/chs__CulturalHeritageSurvey.shape.ttl`
    (4 constraints, `isSurveyOf` + site `sh:hasValue`) and
    `shapes/shacl_from_onto/core__AgentRole.shape.ttl` (`isRoleOf` + `withRole`).
- **Status:** ✅ verified — OWL parses; 0 functional `isSurveyOn` axioms remain.
  *(Turtle shapes not machine-validated here — rdflib unavailable; please run your SHACL
  tool to confirm.)*
- **Deferred (later iterations):** cardinality restrictions on EquipmentConfiguration,
  ObservationCollection, Observation, PhotographicDocumentation, Dataset, Measurement
  (A6 — iter 2/3/6) and `owl:hasValue` on PhotographicDocumentation + Dataset
  (A5 — iter 3/6).

### §5 — `REPLACE BY` measurement object properties ✅
- **Issue:** stale `REPLACE BY` comments on `a-dd:hasMeasurement`, `a-dd:measurementType`,
  `muapit:hasMeasurementUnit`; the muapit one had a copy-paste error (pointed at
  `a-dd:measurementType`).
- **Decision (user):** *Keep domain/range, tidy comments only.*
- **Change applied:** removed the 3 `REPLACE BY` directives (domain/range kept); the
  muapit copy-paste is resolved by removal; added `ITERATION 1 §5` notes.
- **Status:** ✅ verified — parses; no `REPLACE BY` directives remain (only explanatory notes).

### §6 — Measurement unit / file-size SKOS matches ✅
- **Issue:** `iso-sensitivity` and `f-stop` flagged *"not sure of it"*; `file-size`
  `skos:exactMatch` to Getty AAT 300265863 flagged *"maybe better one"*.
- **Decision (user):** *Keep both units, confirm `skos:closeMatch`* (they were already
  `closeMatch` to `qudt:UNITLESS`); *downgrade file-size `exactMatch` → `closeMatch`.*
- **Change applied:** removed the two `TO CHECK : not sure of it` comments (added confirmed
  notes); changed `file-size` `skos:exactMatch` → `skos:closeMatch`; `ITERATION 1 §6` notes.
- **Status:** ✅ verified — parses; `TO CHECK`/`TOCHECK: maybe` markers cleared.

---

## Progress summary

| ✅ Done this session | ⏭️ Deferred / remaining |
|---|---|
| **S1, S2** (file parses) · **§1** imports · **§3** punning (OWL 2 DL) · **§4** survey→SHACL + AgentRole (new shapes) · **§5** measurement props · **§6** units / file-size | **§2** authorship (need team list) · cardinality restrictions on EquipConfig/ObsColl/Observation/Photo/Dataset/Measurement → SHACL (iter 2/3/6) · `owl:hasValue` on Photo + Dataset → data/SHACL (iter 3/6) |

**Iteration 1 ontology corrections are complete.** The remaining items are scoped to
iterations 2/3/6 (other classes' restrictions) or blocked on input (§2 team list).

### New artifacts
- `shapes/shacl_from_onto/chs__CulturalHeritageSurvey.shape.ttl`
- `shapes/shacl_from_onto/core__AgentRole.shape.ttl`

### Verification note
All checks here are XML well-formedness + structural greps. **Recommended before commit:**
run an OWL 2 DL reasoner (HermiT/Pellet/ELK in Protégé) on the ontology and a SHACL engine
(pySHACL/TopBraid) on the new shapes against `test_data/rupe-magna-final_annotated.ttl`.
