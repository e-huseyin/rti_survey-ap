

TO ADD IN DATA :
- **`acd:PhotoInterpretationRendering`** — a survey type for interpretive
  tracings/drawings, distinct from RTI acquisition itself (the ontology's
  own comment says as much). No such interpretive-rendering survey has
  happened at Rupe Magna — only RTI acquisition sessions exist so far.
- **`rpm-rti:RTIRendering`** — a rendered snapshot *produced from* an
  RTIModel (distinct from the model). None have been generated/catalogued
  for any of the 24 sessions yet — this is a downstream deliverable,
  matching `cq-G4`'s documented gap.

**Need to add?** Only once that work actually happens (interpretation claims
get written, renderings get exported) — these are legitimate "not yet
populated" placeholders, not ontology defects.

TO DELETE IN ONTOLOGY:

- **`rpm-rti:RTIExport`** (and by extension its superclass
  **`crmdig:D3_Formal_Derivation`**, which only that class uses) — a third
  D10 execution stage for "export to PTM/HSH," alongside `RAWDevelopment`/
  `RTIFitting` which both have 24 instances. The KG folds the export step
  into `RTIFitting`/the `Distribution`'s format rather than logging it as
  its own activity. Worth adding only if the export step ever has
  independent provenance worth recording (different tool, date, operator) —
  otherwise it's a redundant third stage.
- **`rpm-rti:RTIProcessing`** — a separate `D3_Formal_Derivation` subclass
  that's disconnected from the actual `RAWDevelopment`/`RTIFitting`/
  `RTIExport` chain and referenced by nothing. This reads as a superseded
  earlier design, not a data gap — lean toward deprecating it rather than
  populating it.
- **`rpm-rti:usedDevice`** (+ its target
  **`crmdig:L12_happened_on_device`**) — an alternative shortcut to
  `crm:P16_used_specific_object`, which is already used 48 times for exactly
  the same "acquisition → hardware used" fact. Adding `usedDevice` data too
  would just duplicate what `P16_used_specific_object` already states, not
  add information.
- **`acore:hasLocation`** — a generic agent/entity→Location link. The site's
  actual location is already captured more precisely via
  `geosparql:hasGeometry`/`geo:lat`/`geo:long`. Redundant unless a
  non-coordinate place reference is needed (e.g. a GeoNames URI).
- **`cis:hasSite`** — links a `CulturalInstituteOrSite` to sub-sites.
  There's exactly one site in this whole dataset (Rupe Magna itself), so
  there's nothing to link — only relevant if the project expands to
  multiple related sites.
- **`crm:P82a_begin_of_the_begin` / `P82b_end_of_the_end`** — CRM's
  *fuzzy*-interval properties, for uncertain dating ("sometime between X and
  Y"). The project's real dates (acquisition session start/end) are known
  exactly, so it uses `tiapit:startTime`/`endTime` instead. These would only
  become useful if the rock art's *own* (archaeologically uncertain) age
  were modeled — not the acquisition dates.

