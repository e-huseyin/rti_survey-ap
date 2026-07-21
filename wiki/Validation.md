# SHACL Validation — Report & Resolution

[← Home](Home.md) · [Shapes Overview](Shapes-Overview.md)

SHACL validation of `tests/data/rupe-magna-final_annotated.ttl` against the shapes in
`tests/shapes/shacl_to_owl/V0/`. **Generated: 2026-05-26 16:46:41.**

## Summary

| Count | |
|---|---|
| Total shapes | 23 |
| ✅ Passing | 7 |
| ❌ Failing | 8 |
| — No data | 8 |

✅ Passing: `CulturalHeritageProject`, `Result`, `PhotographicDocumentation`,
`MeasurementCollection`, `ArchaeologicalProperty`, `Distribution`, `Person`.
— No data: `Claim`, `CulturalProperty`, `Equipment`, `FeatureOfInterest`,
`Interpretation`, `Sample`, `Sampling`, `ObservableProperty`.

## Failing shapes & violations

### CulturalHeritageSurvey — ❌ 15 (60 triples sampled)

Focus nodes: `rm-survey:RTI-35/37/38/40`.

| Path | Message |
|---|---|
| `chs:isSurveyOf` | < 1 value (RTI-35, -37, -38, -40) |
| `chs:usesEquipmentConfiguration` | < 1 value (RTI-35) |
| `chs:hasInterpretation` | < 1 value (RTI-35, -37, -38, -40) |
| `chs:usesMethod` | < 1 value (RTI-35, -37, -38, -40) |
| `chs:isSurveyOn` | < 2 values (RTI-35) |
| `core:hasAgentRole` | < 1 value (RTI-35) |

→ Resolved by **[Fix A](#fix-a--issurveyof-property-name)** & **[Fix B](#fix-b--usesmethod-on-survey)**;
`hasInterpretation` is **[pending](#pending--hasinterpretation)**. See
[CulturalHeritageSurvey](CulturalHeritageSurvey.md).

### EquipmentConfiguration — ❌ 13 (48 triples)

| Path | Message |
|---|---|
| `chs:usesEquipment` | **More than 1** value (RTI-34, -35, -37, -38, -40) |
| `chs:isEquipmentConfigurationOf` | < 1 value (RTI-33, -34, -35, -37, -38, -40) |
| `chs:usesEquipment` | < 2 values (RTI-33) |
| `a-dd:hasMeasurementCollection` | < 1 value (RTI-33) |

→ Resolved by **[Fix C](#fix-c--isequipmentconfigurationof)**; the *MaxCount* errors
are a **[shape bug — Fix G](#fix-g--usesequipment-maxcount-should-be-2)** (KG is
correct). See [EquipmentConfiguration](EquipmentConfiguration.md).

### Observation — ❌ 12 (56 triples)

Focus nodes: `rm-obs:DSCF6438/6439/6441/6442/6443`.

| Path | Message |
|---|---|
| `chs:hasResult` | Value not of class `a-cd:PhotographicDocumentation` (DSCF6443) |
| `chs:hasResult` | < 2 values (DSCF6443) |
| `chs:usesMethod` | < 1 value (DSCF6438–6443) |
| `chs:isMemberOf` | < 1 value (DSCF6438–6443) |

→ Resolved by **[Fix E](#fix-e--ismemberof-on-observation)** &
**[Fix F](#fix-f--usesmethod-on-observation)**; DSCF6443 `hasResult` is
**[pending](#pending--dscf6443-hasresult-rti-07)**. See [Observation](Observation.md).

### ObservationCollection — ❌ 1 (74 triples)

| Focus | Path | Message |
|---|---|---|
| `rm-ocoll:RTI-40` | `chs:hasMember` | < 48 values |

→ **[Pending](#pending--rti-40-hasmember--48)** — incomplete session. See
[ObservationCollection](ObservationCollection.md).

### Measurement — ❌ 2 (54 triples)

| Focus | Path | Message |
|---|---|---|
| `rm-meas:RTI-38-aperture` | `a-dd:measurementType` | < 1 value |
| `rm-meas:RTI-38-aperture` | `muapit:hasMeasurementUnit` | < 1 value |

→ **Data fix** — RTI-38 aperture measurement missing its type + unit. See
[Measurement](Measurement.md).

### AgentRole — ❌ 1 (37 triples)

| Focus | Path | Message |
|---|---|---|
| `rm-role:RTI-24-photographer` | `roapit:isRoleOf` | value not in set `{ rm-agent:huseyin-erdogan }` |

→ **Data fix.** See [AgentRole](AgentRole.md).

### Dataset — ❌ 1 (53 triples)

| Focus | Path | Message |
|---|---|---|
| `rm-data:RTI-07` | `dcat:distribution` | < 2 values |

→ **[Pending](#pending--rti-07-distribution--2)** — linked to DSCF6443. See
[Dataset](Dataset.md).

### DatasetSeries — ❌ 7 (58 triples)

`rm-series:F01` (×4), `F02`, `F03` (×2): `dcat:seriesMember` — *value does not have
class `dcat:Dataset`*.

→ **[Validator limitation](#shape-issue--datasetseries-seriesmember)** (false
positive). See [DatasetSeries](DatasetSeries.md).

---

## Resolution log

The pipeline produces the KG; the fixes below were applied to the SPARQL
construct templates and shared static triples.

### Fix A — `isSurveyOf` property name

- **Change** (`construct-dataset.sparql`, line 127): `chs:isSurveyOn` → `chs:isSurveyOf`.
- **Reason:** `chs:isSurveyOf` is the correct CHS-ODP property (Survey →
  CulturalProperty). The pipeline used the non-existent `chs:isSurveyOn`, so all 24
  surveys had 0 values on `isSurveyOf`.
- **Result:** 24 × MinCount → **0** ✅. (A residual `rm-fig:FXX not typed as
  chs:CulturalProperty` warning is a false positive — the validator doesn't load
  `rupemagna-rti-module.ttl`.)

### Fix B — `usesMethod` on Survey

- **Change** (`construct-dataset.sparql`): add `chs:usesMethod rm-method:rti` to the
  Survey CONSTRUCT; **(`shared.ttl`)** add the individual + prefix:
  ```turtle
  @prefix rm-method: <https://w3id.org/rupemagna/resource/method/> .
  rm-method:rti a owl:NamedIndividual, chs:Method ;
      rdfs:label "Reflectance Transformation Imaging (RTI)"@en .
  ```
- **Result:** 4 × MinCount → **0** ✅.

### Fix C — `isEquipmentConfigurationOf`

- **Change** (`construct-dataset.sparql`): add `chs:isEquipmentConfigurationOf ?surveyURI`.
- **Reason:** declared inverse of `chs:usesEquipmentConfiguration`; shape needs
  minCount 1. Pipeline only asserted the forward direction.
- **Result:** EquipConfig violations 96 → 72 (−24) ✅.

### Fix E — `isMemberOf` on Observation

- **Change** (`construct-photos.sparql`): after `?ocollURI chs:hasMember ?obsURI .`
  add `?obsURI chs:isMemberOf ?ocollURI .`
- **Reason:** declared inverse of `chs:hasMember`; shape needs minCount 1.
- **Result:** ~1,137 × MinCount → **0** ✅.

### Fix F — `usesMethod` on Observation

- **Change** (`construct-photos.sparql`): add `chs:usesMethod rm-method:rti` to the
  Observation CONSTRUCT (individual shared with Survey via Fix B).
- **Result:** ~1,137 × MinCount → **0** ✅. Observation violations 3,415 → 1,140
  (−2,275).

### Fix G — `usesEquipment` maxCount should be 2

- **Shape bug** (`owl2shacl.py` generated `sh:maxCount 1`). Each config correctly
  links **2** items: `rm-equip:rti-dome` + `rm-equip:fujifilm-xs20`.
- **Action:** update shape to `sh:maxCount 2` and run validation with
  `rupemagna-rti-module.ttl` loaded (the `rm:RTIEquipment ⊑ chs:Equipment` chain is
  otherwise invisible → false `ClassConstraint` positives). **KG is correct; shape
  fix pending.**

> No "Fix D" is recorded in the source notes.

---

## Pending data gaps (not pipeline fixes)

### Pending — `hasInterpretation`

`chs:hasInterpretation` (minCount 1) — no interpretation data exists yet for any of
the 24 surveys. Requires **manual authoring** (iconographic readings, figure
identifications). Full KG: 24 × MinCount, unchanged.

### Pending — DSCF6443 `hasResult` (RTI-07)

`rm-obs:DSCF6443` has < 2 results and the existing one isn't typed
`a-cd:PhotographicDocumentation`. RTI-07 is missing a processed output (PTM/HSH).
**Action:** verify the RTI-07 raw dataset; ensure both PTM + HSH sidecar `.ttl`
files are present and correctly typed.

### Pending — RTI-40 `hasMember` < 48

`rm-ocoll:RTI-40` has < 48 members (48 LEDs × 1 photo = 48 expected). **Action:**
re-examine the RTI-40 raw dataset; if genuinely incomplete, document as a known gap.

### Pending — RTI-07 `distribution` < 2

`rm-data:RTI-07` has only 1 distribution (expected ≥ 2). Structurally linked to the
DSCF6443 gap. **Action:** add the missing distribution once RTI-07 sidecar files are
recovered.

### Shape issue — DatasetSeries `seriesMember`

The shape requires every `seriesMember` to carry `rdf:type dcat:Dataset`. The type
**is** asserted in the KG (static triples in `shared.ttl`), but `validate_shapes.py`
uses only the **CBD** of the target node and doesn't resolve `rdf:type` for
referenced resources → **false positive (7×)**. **Action (Celian):** validate
against the full KG, not CBD-only.

## Related pages

- [Shapes Overview](Shapes-Overview.md) · [Gap Analysis](Gap-Analysis.md)
  · [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md)
