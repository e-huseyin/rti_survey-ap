# Competency Questions Report

**Run at:** 22/12/2026  
**Method:** rdflib 7.6.0 on the KG + the 1.8 global ontology (the ontology is loaded because labels of measurement types and of the E55 types live in it).

## Summary

| | Count |
|---|---|
| Total CQs | 33 |
| ✅ With results | 32 |
| ⚠️ No results | 1 |
| With an empty column | 4 |
| iter11 CQs on the same KG | 27/28 |

## Results

| CQ | Rows | iter11 CQ, same KG | Empty columns | Expected (Group H) |
|---|---|---|---|---|
| cq-A1-survey-figure | 80 | 80 | — |  |
| cq-A2-method-technique | 40 | 40 | — |  |
| cq-B1-observation-result | 1149 | 1149 | — |  |
| cq-B2-jpeg-derivative | 909 | 909 | developedLabel |  |
| cq-C1-agent-role | 128 | 128 | — |  |
| cq-C2-role-processing-stage | 0 | 0 | — |  |
| cq-D1-hardware-software | 128 | 128 | — |  |
| cq-D2-exposure-parameters | 161 | 161 | — |  |
| cq-E1-image-measurements | 5265 | 5265 | — |  |
| cq-E2-ptm-header-parameters | 48 | 48 | — |  |
| cq-F1-processing-chain | 48 | 48 | — |  |
| cq-F2-derivation-lineage | 48 | 48 | — |  |
| cq-F3-full-lineage | 24 | 24 | photographerName |  |
| cq-F4-activity-enumeration | 88 | 88 | aatType |  |
| cq-F5-time-spans | 80 | 80 | — |  |
| cq-G1-publication-distribution | 24 | 24 | nItems |  |
| cq-G2-dataset-series | 91 | 91 | — |  |
| cq-G3-figure-geolocation | 12 | 12 | — |  |
| cq-H1-quality-tier | 40 | new | — | 40 rows — Gold 11, Silver 6, Usable 7, Rejected 16 ✅ |
| cq-H2-rejected-surveys | 64 | new | — | 64 rows (16 surveys × 4) ✅ |
| cq-H3-tier-by-focus-mode | 8 | new | — | 8 rows ✅ |
| cq-H4-best-survey-per-figure | 17 | new | — | 17 rows over 11 figures ✅ |
| cq-H5-assessment-basis | 24 | new | — | 24 rows, 1,149 observations ✅ |
| cq-chsodp1-survey-target | 80 | 80 | — |  |
| cq-chsodp2-method-technique | 40 | 40 | — |  |
| cq-chsodp3-observations | 1149 | 1149 | — |  |
| cq-chsodp4-agent-roles | 40 | 40 | — |  |
| cq-chsodp5-equipment-configuration | 80 | 80 | — |  |
| cq-chsodp6-interpretation-claims | 40 | 40 | — | 40 rows; 24 with 47–48 observations, 16 with none ✅ |
| cq-chsodp7-post-processed-outputs | 72 | 72 | — |  |
| cq-chsodp8-acquisition-parameters | 161 | 161 | — |  |
| cq-rm1-file-format-counts | 4 | 4 | — |  |
| cq-rm2-figure-file-counts | 11 | 11 | — |  |

Group H and chsodp6 give exactly the expected answers. `cq-C2` stays empty (P7); the empty
columns of B2, F3, F4 and G1 are known (P6, P7, P10). chsodp6's empty `observationLabel` of iter11
is gone: the query now follows chs:basedOn to the collection's members.

