# SHACL failures: ontology or data?

Source: `shacl-report-2026-07-21(15).md` (44 shapes run — many classes are
checked twice, once by a hand-written "Manual" shape and once by an
`owl2shacl.py`-generated "Auto-generated" shape; 31 passing, 13 failing).

## Bottom line

**This is entirely a data-completeness issue, not an ontology problem.**
Every single violation traces back to one of two things:

1. **Session RTI-03 is incompletely populated** — 11 of the 13 failing
   shapes are all about RTI-03's own individuals (its survey, its equipment
   configuration, its observation collection, one of its observations, two
   of its photographs, six of its PTM-header measurements, its dataset, its
   PTM distribution). This is the exact same "problem session" pattern
   already documented across earlier iterations of this project (iter1's
   RTI-38/RTI-34/RTI-40/RTI-07/RTI-24 gaps, iter4's RTI-03 cluster) — a
   long-running, still-unfixed data-generation gap for this one session,
   not a new or ontology-driven issue.
2. **One isolated data typo** — figure `F02`'s `dct:identifier` doesn't
   match the `F`+2-digit pattern every other figure follows.

No shape's *constraint* looks wrong, and no class is missing a property it
should have. The fix is filling in the missing RTI-03 triples and correcting
F02's identifier — not touching the ontology.

## Per-shape breakdown

| Shape | Violation | Root cause | Fix in |
|---|---|---|---|
| `a-cd__PhotographicDocumentation` (Manual) | `photo-DSCF4954/4955-jpg` missing `dct:rights`, `dct:creator`, `dct:format`, `dct:isPartOf`, and failing the JPEG/RAF qualified-shape choice | These 2 RTI-03 photos are missing standard metadata every other photo in the KG has (2034/2034 other photos have `dct:rights`; these don't) | **Data** |
| `a-dd__Measurement` (Manual) | `meas-RTI-03-ptm-{cpm,croporigin,nplanes,openlime,quality,type}` missing `add:measurementType`; `ptm-weblayout` missing `muapit:value` | RTI-03's PTM/RTI-processing header measurements (crop origin, plane count, quality, basis type, colour-profile-mode, web layout) never got their type/value asserted — looks like one code path in the KG generator silently skipped this one session's PTM-header block | **Data** |
| `chs__CulturalHeritageSurvey` (Manual) | `survey-RTI-03` has fewer than the required 2 `acd:isSurveyOn` targets (figure + site) | RTI-03 is missing one of its two `isSurveyOn` links (other 23 sessions each have both) | **Data** |
| `chs__EquipmentConfiguration` (Manual) | `econf-RTI-03` missing all 4 exposure measurements (ISO, exposure-time, f-number, focal-length) | RTI-03's whole exposure-parameter block is absent | **Data** |
| `chs__ObservationCollection` (Manual) | `ocoll-RTI-03` doesn't have exactly 48 `chs:Observation` members | RTI-03 is short at least one observation | **Data** |
| `chs__Observation` (Manual) | `obs-DSCF4954` missing its RAF `acd:PhotographicDocumentation` result | Same broken RTI-03 record as row 1 — the RAF counterpart/link is missing | **Data** |
| `dcat__Dataset` (Manual + Auto) | `data-RTI-03` missing `dct:spatial` (→ `site-rupe-magna`) and missing the required 2 `dcat:distribution`s | RTI-03's dataset-level publication links are incomplete | **Data** |
| `dcat__Distribution` (Manual + Auto) | `dist-RTI-03-ptm` missing `schema:numberOfItems` and (auto shape) missing `dct:spatial` | Same RTI-03 PTM distribution record, incomplete | **Data** |
| `acd__PhotographicDocumentation` (Auto) | `photo-DSCF4954-jpg`'s `acd:hasCaption`/`digitalFileName` "not xsd:string" | Same broken DSCF4954 record — value is malformed/absent, not a datatype mismatch introduced by the ontology | **Data** |
| `add__Measurement` (Auto) | Same 6 RTI-03 PTM measurements, reported as "value does not have class add:MeasurementType" | Same root cause as the Manual Measurement row above, reported by the auto-generated shape's `sh:class` check instead of a cardinality check. (Ruled out a validator/import-scope artifact: only 6 of ~5470 measurements fail this, so the validator does resolve `add:MeasurementType` individuals correctly in general — these 6 specifically reference something wrong.) | **Data** |
| `rpm-rti__RockArtFigure` (Manual) | `fig-F02`'s `dct:identifier` fails the `FNN` pattern | A single figure's identifier is formatted inconsistently with all the others (e.g. wrong padding/prefix) | **Data** |

`CulturalHeritageProject`, `AgentRole`, `DatasetSeries`, and every other
class listed as "✅ Conforms" (including both the manual and auto-generated
copies where both exist) confirm the *ontology's* constraints are
consistently satisfiable by 23 of the 24 sessions — RTI-03 is the outlier,
not the shape.

## One secondary, non-blocking observation (tooling, not ontology or data)

8 classes (`PhotographicDocumentation`, `Measurement`, `AgentRole`,
`CulturalHeritageProject`, `CulturalHeritageSurvey`, `ObservationCollection`,
`Observation`, `Dataset`, `Distribution`) are each validated **twice** — once
by a hand-written "Manual" shape and once by an `owl2shacl.py`
"Auto-generated" shape. That's why the summary says "13 failing" rather than
the ~8 actually-distinct data problems above (RTI-03's several gaps count
once per shape variant, e.g. `Dataset` and `Distribution` each fail under
both their Manual and Auto shape). Not a defect — just worth knowing the
failing-shape count overstates the number of distinct real-world problems
by roughly 1.5×.
