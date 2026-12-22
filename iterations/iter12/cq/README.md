# Competency Questions — Index

33 SPARQL competency-question files (28 up to iter11, 5 added in iter12), grouped by topic and tagged by origin. All
were re-verified 2026-07-19 with rdflib against `../rupe-magna-knowledge-graph.ttl`
+ `../rupemagna-rti-1_5.2.ttl` (see per-file header comments for details, fixes,
and documented data gaps).

## Origin tags

| Tag | Meaning |
|---|---|
| `chsodp<N>` | One of the 8 canonical competency questions from the **CHS-ODP** pattern itself (Cappa et al., *"Cultural Heritage Survey: an Ontology Design Pattern"*, SemDH 2026, Table 1) — generic, not Rupe Magna-specific. |
| `<Letter><N>` (`A1`…`G4`) | The v1.4-specific evolution of a CHS-ODP CQ (or a new one), as defined in the Rupe Magna RTI Application Profile v1.4 CQ set. Supersedes the `chsodp` CQ of the same topic where one exists. |
| `rm<N>` | Rupe Magna-local addition, not part of the canonical CHS-ODP 8 and not in the v1.4 lettered set. |

## By group

### Group A — Survey, target, method/technique
| File | Origin | Status |
|---|---|---|
| [cq-chsodp1-survey-target.rq](cq-chsodp1-survey-target.rq) | chsodp1 | legacy — superseded by A1 |
| [cq-chsodp2-method-technique.rq](cq-chsodp2-method-technique.rq) | chsodp2 | legacy — superseded by A2 |
| [cq-A1-survey-figure.rq](cq-A1-survey-figure.rq) | A1 ⚙ | current |
| [cq-A2-method-technique.rq](cq-A2-method-technique.rq) | A2 | current |

### Group B — Observations & single-result semantics
| File | Origin | Status |
|---|---|---|
| [cq-chsodp3-observations.rq](cq-chsodp3-observations.rq) | chsodp3 | legacy — superseded by B1 |
| [cq-B1-observation-result.rq](cq-B1-observation-result.rq) | B1 | current |
| [cq-B2-jpeg-derivative.rq](cq-B2-jpeg-derivative.rq) | B2 ⚙ | **gap** — `chs:hasResult` never asserted on individual Observations |

### Group C — Reified agents & role classes
| File | Origin | Status |
|---|---|---|
| [cq-chsodp4-agent-roles.rq](cq-chsodp4-agent-roles.rq) | chsodp4 | legacy — superseded by C1 |
| [cq-C1-agent-role.rq](cq-C1-agent-role.rq) | C1 | current |
| [cq-C2-role-processing-stage.rq](cq-C2-role-processing-stage.rq) | C2 | **gap** — 0 rows expected, no D10 execution has an agent-role assignment |

### Group D — Equipment / software split & exposure parameters
| File | Origin | Status |
|---|---|---|
| [cq-chsodp5-equipment-configuration.rq](cq-chsodp5-equipment-configuration.rq) | chsodp5 | legacy — superseded by D1 |
| [cq-chsodp8-acquisition-parameters.rq](cq-chsodp8-acquisition-parameters.rq) | chsodp8 | legacy — superseded by D2 |
| [cq-D1-hardware-software.rq](cq-D1-hardware-software.rq) | D1 | current |
| [cq-D2-exposure-parameters.rq](cq-D2-exposure-parameters.rq) | D2 | current |

### Group E — Layered measurement model
| File | Origin | Status |
|---|---|---|
| [cq-E1-image-measurements.rq](cq-E1-image-measurements.rq) | E1 | current |
| [cq-E2-ptm-header-parameters.rq](cq-E2-ptm-header-parameters.rq) | E2 ⚠ | **gap noted** — `mtype-ptm-open` declared but unused in the KG |

### Group F — CHAD-AP process module & provenance
| File | Origin | Status |
|---|---|---|
| [cq-F1-processing-chain.rq](cq-F1-processing-chain.rq) | F1 | current |
| [cq-F2-derivation-lineage.rq](cq-F2-derivation-lineage.rq) | F2 ⚙ | current |
| [cq-F3-full-lineage.rq](cq-F3-full-lineage.rq) | F3 ⚙ | current |
| [cq-F4-activity-enumeration.rq](cq-F4-activity-enumeration.rq) | F4 | **caveat** — rdflib vs. production-engine discrepancy, unresolved |
| [cq-F5-time-spans.rq](cq-F5-time-spans.rq) | F5 | current |

### Group G — DCAT publication bridge & spatial structure
| File | Origin | Status |
|---|---|---|
| [cq-chsodp7-post-processed-outputs.rq](cq-chsodp7-post-processed-outputs.rq) | chsodp7 | legacy — superseded by G1 |
| [cq-rm1-file-format-counts.rq](cq-rm1-file-format-counts.rq) | rm1 | local extra |
| [cq-rm2-figure-file-counts.rq](cq-rm2-figure-file-counts.rq) | rm2 | local extra |
| [cq-G1-publication-distribution.rq](cq-G1-publication-distribution.rq) | G1 | current |
| [cq-G2-dataset-series.rq](cq-G2-dataset-series.rq) | G2 | current |
| [cq-G3-figure-geolocation.rq](cq-G3-figure-geolocation.rq) | G3 | current |

### Group H — Quality assessment (iter12, P5: the field register)
| File | Origin | Status |
|---|---|---|
| [cq-chsodp6-interpretation-claims.rq](cq-chsodp6-interpretation-claims.rq) | chsodp6 | current since iter12 — ontology 1.8 profiles `basedOn` / `supports` / `chs:Claim` |
| [cq-H1-quality-tier.rq](cq-H1-quality-tier.rq) | H1 | current — expected 40 rows |
| [cq-H2-rejected-surveys.rq](cq-H2-rejected-surveys.rq) | H2 | current — expected 64 rows (16 surveys × 4) |
| [cq-H3-tier-by-focus-mode.rq](cq-H3-tier-by-focus-mode.rq) | H3 | current — expected 8 rows |
| [cq-H4-best-survey-per-figure.rq](cq-H4-best-survey-per-figure.rq) | H4 | current — expected 17 rows |
| [cq-H5-assessment-basis.rq](cq-H5-assessment-basis.rq) | H5 | current — expected 24 rows, 1,149 observations |

Group H files state their **expected answer** in the header, so a run can be
checked against it, not only for being non-empty.

## Cross-cutting finding: KG completeness

Only `rpm-rti:survey-RTI-03` has a populated Survey/ObservationCollection/
Observation layer in the current iter4/iter5 KG. The other 23 sessions'
survey-level individuals are referenced (e.g. via `prov:wasGeneratedBy`,
`crmdig:L10_had_input`) but never declared as subjects — no type, no label, no
properties. This affects every survey-anchored query above (Groups A, most of
C/D, and the `chsodp1/2/4/5/8` legacy set): they correctly return RTI-03-only
results, not a 24-session summary. The processing/publication chain (Group F,
most of G) is populated for all 24 sessions and is unaffected. Full detail in
[cq-A1-survey-figure.rq](cq-A1-survey-figure.rq).

## Renaming history

These files were renamed 2026-07-19 from a flat `cq1.rq`…`cq29.rq` numbering
(preserved via `git mv`) to the scheme above, to make topic and origin visible
from the filename. See `git log --follow` on any file for its full history
under the old name.
