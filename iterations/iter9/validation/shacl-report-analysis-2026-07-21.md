# SHACL Report Analysis — 2026-07-21

Analysis of `shacl-report-2026-07-21(16).md` (13 failing shapes / 42 total). Each
failing shape's focus nodes were checked directly against
`iterations/iter9/rupe-magna-knowledge-graph.ttl` and against the shape
definitions in `shapes_set/manual_validated/` and `shapes_set/shapes-export-2026-07-21(15).ttl`.

**Verdict: most of these 13 failures are validator artifacts, not real
ontology/KG problems.** This is the same tooling bug the project already
diagnosed once before — see `docs/wiki/Validation.md`: *"validate_shapes.py
uses only the CBD of the target node and doesn't resolve rdf:type for
referenced resources → false positive"* and *"validate against the full KG,
not CBD-only."* That fix evidently never made it into whatever produced the
iter9 report (the "Triples sampled: NN" counts are far smaller than the
actual population of most target classes, which is consistent with a
sampling/truncation cap rather than a full per-node Concise Bounded
Description).

## Shape-by-shape findings

| Shape | Reported violations | What the KG actually contains | Verdict |
|---|---|---|---|
| **PhotographicDocumentation** (Manual) | 8 (dct:rights / dct:creator / dct:format / dct:isPartOf "missing" on photo-DSCF4954-jpg, photo-DSCF4955-jpg) | All four properties present and correct (KG lines ~104744–104794); measurement collections (mcoll-DSCF4954-jpg, mcoll-DSCF4955-jpg) each have exactly 3 measurements (file-size, width, height) as required | **False positive** |
| **Measurement** (Manual) | 8 (add:measurementType / muapit:value "missing" on 7 `meas-RTI-03-ptm-*` individuals) | Every one has both `a-dd:measurementType` and `muapit:value` set (KG lines 99473–99534) | **False positive** |
| **CulturalHeritageSurvey** (Manual) | 1 (survey-RTI-03 needs ≥2 arco:ArchaeologicalProperty via acd:isSurveyOn) | Has 3 values incl. fig-F01 and site-rupe-magna, both typed `arco:ArchaeologicalProperty` elsewhere in the KG | **False positive** — check needs the type of the *referenced* nodes, which the validator isn't resolving |
| **EquipmentConfiguration** (Manual) | 4 (ISO / exposure-time / f-number / focal-length "missing") | econf-RTI-03 has all 4 measurements, each with the correct `add:measurementType` | **False positive** — same nested `sh:qualifiedValueShape` resolution gap |
| **ObservationCollection** (Manual) | 1 (ocoll-RTI-03 needs exactly 48 `chs:hasMember`) | Has exactly 48 (counted directly against the KG) | **False positive** |
| **Observation** (Manual) | 1 (obs-DSCF4954 needs a `chs:hasResult`) | Confirmed genuinely absent | ✅ **Real gap** — matches the already-known finding from the CQ report: `chs:hasResult` is asserted only on the ObservationCollection, never on individual Observations. Project decision was already made to leave this alone. |
| AgentRole, DatasetSeries | — | Conform | n/a |
| **Dataset** (Manual) | 2 (dct:spatial "missing"; needs ≥2 dcat:Distribution) | data-RTI-03 has `dct:spatial rpm-rti:site-rupe-magna` directly, and 2 correctly-typed distributions (dist-RTI-03-jpg, dist-RTI-03-ptm) | **False positive** — same nested-resolution gap (sh:class on referenced Distribution/site nodes) |
| **Distribution** (Manual) | 2 (dist-RTI-03-ptm missing schema:numberOfItems; sh:or format branch fails) | `schema:numberOfItems` is genuinely absent on dist-RTI-03-ptm. The sh:or check also failed because the shape expected `dct:format "image/x-ptm"` for the PTM branch, but the KG/pipeline consistently uses `dct:format "RTI (WEB)"` instead | ✅ **Real gap** (numberOfItems, still open) + 🔧 **fixed 2026-07-21** — updated `dcat__Distribution_shape.ttl` to expect `"RTI (WEB)"`, matching the pipeline's actual convention |
| **PhotographicDocumentation** (Auto-generated) | 2 (acd:hasCaption / acd:digitalFileName "not class xsd:string") | The generated shape uses `sh:class xsd:string` where it should use `sh:datatype xsd:string` (`shapes-export-2026-07-21(15).ttl` lines ~538–549) — `sh:class` can never match a literal, since literals carry no `rdf:type` triple | 🔧 **Shape-generator bug**, not a KG/ontology defect |
| **Measurement** (Auto-generated) | 6 (add:measurementType "not class add:MeasurementType") | The referenced `mtype-*` individuals (e.g. `mtype-ptm-crop-origin`, `mtype-rti-color-profile-mode`) ARE typed `add:MeasurementType` — but only in the ontology file (`rupemagna-rti-1_7.ttl`), not in the KG data file | **False positive** — validator ran against the KG without merging the ontology (TBox) graph |
| **Dataset / Distribution** (Auto-generated) | 1 each (dct:spatial "not class arco:ArchaeologicalProperty") | `rpm-rti:site-rupe-magna` is typed `arco:ArchaeologicalProperty` right there in the same KG file | **False positive** — same nested-resolution gap |
| **RockArtFigure** (Manual) | 1 (fig-F02 dct:identifier doesn't match "FNN") | `dct:identifier "F02"` matches `sh:pattern "^F\\d{2}$"` exactly | **False positive** |

## Root causes identified

1. **Triple sampling/truncation cap.** The "Triples sampled: NN" figures reported
   per shape are far smaller than the real population of most target classes
   (e.g. 50 triples sampled for a `Measurement` class with likely hundreds of
   instances). This looks like a hard cap on how many triples get pulled into
   the validation subgraph, rather than a full description per focus node —
   explaining why complete, correctly-populated individuals still show up
   with "missing property" violations.
2. **Referenced-node `rdf:type` not resolved.** Several shapes use
   `sh:class` / `sh:qualifiedValueShape` to check the *type* of a node reached
   via a property (e.g. `dct:spatial → arco:ArchaeologicalProperty`,
   `add:hasMeasurement → add:measurementType`). If the validator only loads
   the Concise Bounded Description (direct triples) of the focus node itself,
   it never sees the referenced node's own `rdf:type` triples, and the check
   fails even though the data is correct. This is the exact bug already
   logged in `docs/wiki/Validation.md` for an earlier iteration
   ("DatasetSeries `seriesMember`" false positive), with the recommendation
   *"validate against the full KG, not CBD-only."*
3. **Ontology (TBox) not merged with the KG (ABox) for validation.** The
   auto-generated `Measurement` shape's failures trace to `add:MeasurementType`
   class assertions that live only in the ontology file, not the KG file —
   if the two aren't loaded into the same graph for validation, any check
   that depends on TBox-declared typing of shared vocabulary individuals will
   spuriously fail.

## Real, actionable items

- **Fix in the KG (still open):** add `schema:numberOfItems` (value `1`) to
  PTM distributions — confirmed genuinely missing (checked `dist-RTI-03-ptm`).
  Not a shape fix; needs a change to the KG-generation pipeline.
- **Already-known, already-decided gap:** `chs:Observation` individuals never
  carry `chs:hasResult`. No action per prior project decision — just don't
  mistake it for a new problem.
- **Fixed 2026-07-21:** `dcat__Distribution_shape.ttl`'s PTM sh:or branch
  expected `dct:format "image/x-ptm"`; updated to `"RTI (WEB)"` to match the
  value the pipeline actually produces everywhere (KG data, cq-rm1, CQ18).
- **Fix in the shapes:** the auto-generated `acd__PhotographicDocumentation.shape.ttl`
  uses `sh:class xsd:string` for `acd:hasCaption` / `acd:digitalFileName` —
  should be `sh:datatype xsd:string`. This is a bug in whatever generates
  `shapes_set/shapes-export-*.ttl` / `generated/*.shape.ttl`, not something to
  chase in the ontology.
- **Fix in the validation tooling (not this repo's ontology/KG at all):**
  re-run (or fix) the SHACL validator so it (a) doesn't truncate/sample the
  graph per shape, and (b) validates against the full merged KG + ontology
  graph rather than a per-node CBD. Until that's done, this SHACL report
  should not be treated as reliable evidence of new ontology/KG defects.
