# Remaining Iterations — Outlines (2, 3, 5, 6, 7)

[← Plan 1](README.md)

Each outline gives the motivating scenario, the headline CQs, the reuse targets, and the
key SHACL/backlog items. Expand each into a full test case (like
[iteration 1](iteration-1-rti-survey.md)) when the iteration starts.

---

## Iteration 2 — Equipment & Acquisition Parameters · **M2**

**MS.** Each session uses a fixed equipment configuration: a 48-LED RTI dome **and** a
camera (exactly two devices), with a measurement collection of the exposure parameters
(ISO, aperture, shutter speed, focal length). RelightLab is the processing software.

**CQs.** CQ2.1 which hardware did a config use? · CQ2.2 which exposure parameters
(type, value, unit) characterise a session? (→ [CQ5](../../tests/competency-questions/cq5.rq),
[CQ8](../../tests/competency-questions/cq8.rq)).

**Reuse.** `crmsci:S21 Measurement` / `crm:E16` + `crm:P40/P90/P91` → `E54 Dimension`,
`E58 Measurement Unit`; `crmdig:D8 Digital Device` (dome, camera), `crmdig:D14 Software`
(RelightLab); **AAT** terms for parameter types; keep `a-dd`/`muapit`.
([vocab map §2](vocabulary-mapping.md#2--equipment--acquisition-parameters-equipmentconfiguration-measurements))

**Backlog.** **B2** (`hasMeasurementType`), **B7** (drop `iso-sensitivity`/`f-stop`,
ISO↔EXIF), **C1** (`usesEquipment` maxCount → 2), **C3** (`isEquipmentConfigurationOf`),
**D3** (`RTI-38-aperture` data), **E4** (units decision).

**SHACL.** `usesEquipment` exactly 2 (`sh:qualifiedValueShape` ×2 for dome + camera);
`hasMeasurementCollection` exactly 1; per-type value datatype via `sh:or`
([Measurement](../../docs/wiki/Measurement.md)).

---

## Iteration 3 — Observation & Photographic Outputs · **M3**

**MS.** A session's observation collection has 48 observations (6 elevation tiers × 8
azimuths; sometimes 47). Each observation produces two photographs — a JPEG and a RAF
raw — sharing one feature of interest. JPEG carries 3 measurements (file size, width,
height), RAF carries 2.

**CQs.** CQ3.1 which photographs did an observation produce? · CQ3.2 how are JPEG/RAF/PTM
outputs related to the acquisition? (→ [CQ3](../../tests/competency-questions/cq3.rq),
[CQ7](../../tests/competency-questions/cq7.rq)).

**Reuse.** `crmsci:S4 Observation` / `crmdig:D11 Digital Measurement Event`; photographs
as `crmdig:D9 Data Object` / `D1 Digital Object`; JPEG↔RAF as `crmdig:D2 Digitization
Process` derivation *(verify L-properties)*; **f-entry** for photographic detail;
**PREMIS** for preservation.
([vocab map §3](vocabulary-mapping.md#3--observation--photographic-outputs-observation-photographicdocumentation))

**Backlog.** **A3** (`dct:created` datatype), **A6** (move 48/2 cardinalities to SHACL),
**C3** (`isMemberOf`, `usesMethod` on obs), **D1**/**D2** (RTI-07, RTI-40 gaps),
**E2** (PTM = digitisation vs interpretation).

**SHACL.** `hasMember` exactly 48; `hasResult` exactly 2 of `PhotographicDocumentation`;
conditional per-format measurement counts.

---

## Iteration 5 — Figure, Site & Geometry · **M5**

**MS.** Eleven engraved figures (`F01`–`F11`) are each part of the Rupe Magna site. The
site has a WKT point geometry and an address; each figure has a code and coordinates.

**CQs.** CQ5.1 which figures are part of the site? · CQ5.2 where is the site / a figure
located (geometry)?

**Reuse.** `crm:E25 Human-Made Feature` / `crmsci:S20 Physical Feature` (figure),
`crm:E27 Site` (site), `crm:P89 falls within`; **GeoSPARQL** geometry + `crmgeo:SP5`;
**CRMarchaeo** if stratigraphy is ever needed; keep `arco`.
([vocab map §5](vocabulary-mapping.md#5--figure-site--geometry-archaeologicalproperty))

**Backlog.** **B1** (add `geosparql:Geometry`/`asWKT` to ontology), **E3** (`cis:Archaeological
Park`?).

**SHACL.** `isPartOf` exactly 1 site (figure-level); `identifier` `sh:pattern "^F\\d{2}$"`;
`lat`/`long`/`alt` `xsd:decimal`.

---

## Iteration 6 — Dataset Publication & Rights · **M6**

**MS.** Each session is published as a dataset with ≥2 distributions (JPEG + RAF;
selected sessions add a PTM). Figures group datasets into 11 series. Every dataset has a
creator, a CC-BY licence, a spatial link to the site, an identifier (`RTI-09`), and an
issue date. The PTM output records what process generated it.

**CQs.** CQ6.1 which distributions does a dataset have? · CQ6.2 what licence/creator? ·
CQ6.3 what generated the PTM output?

**Reuse.** **DCAT** (keep) + `dcat:mediaType`; **DataCite** for identifiers;
**CC-REL**/**ODRL** for licence; **PROV-O**/**PAV** (`prov:wasGeneratedBy`) for PTM
provenance; `schema:width/height`.
([vocab map §6](vocabulary-mapping.md#6--dataset-publication--rights-dataset-distribution-datasetseries))

**Backlog.** **A5** (creator/licence to instance level), **A6** (≥2 distributions in
SHACL), **B3** (add `mediaType`/`wasGeneratedBy`/`width`/`height`), **C2** (validate full
KG, not CBD — fixes DatasetSeries false positives), **D1** (RTI-07 distribution).

**SHACL.** `distribution` `sh:minCount 2`; `numberOfItems` conditional (48 JPG/RAF, 1
PTM); `identifier` `sh:pattern "^RTI-\\d{2}$"`; `seriesMember` `sh:class dcat:Dataset`
(validate with type triples loaded).

---

## Iteration 7 — Interpretation & Iconography · **M7**

**MS.** An expert authors an interpretation of a figure — an iconographic reading
("praying figure", "warrior with shield") — supported by the observations, and possibly
a claim. Interpretations are beliefs held by an agent and may cite sources.

**CQs.** CQ7.1 what interpretations/claims does a figure's observations support?
(→ [CQ6](../../tests/competency-questions/cq6.rq)) · CQ7.2 what iconographic subject does a
figure represent?

**Reuse.** `crmsci:S5 Inference Making`, `crminf:I2 Belief` / `I4 Proposition Set`,
`crm:P138 represents` + **ICONCLASS** subjects; **VIR**/**ICON** for iconology; **HiCO**
for attribution of the interpretive act; `crm:P70 documents` / `P67 refers to` (from the
arXiv 2505.13276 notes).
([vocab map §7](vocabulary-mapping.md#7--interpretation--iconography-pending--hasinterpretation))

**Backlog.** **B6** (`chs:Interpretation` scaffolding), **D5** (author interpretation
data — manual), **E2** (PTM as interpretation?).

**SHACL.** `hasInterpretation` `sh:minCount 1` on selected surveys (the currently
[pending gap](../../docs/wiki/Validation.md#pending--hasinterpretation)); interpretation
must cite ≥1 observation and ≥1 ICONCLASS subject.

---

## After M7 — final consolidation

Run the XD **refactor** step across the whole merged model: re-apply
[A1–A7](correction-backlog.md), reload the full import closure, re-run **all** test cases
in the Bag of Tests + the complete SHACL suite, and confirm **OWL 2 DL** with a reasoner
([Refactor Checklist §6](../../docs/wiki/Ontology-Refactor-Checklist.md)). Then plan_2
can address anything deferred.
