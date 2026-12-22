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

| CQ | Status | Rows | iter11 CQ, same KG | Empty columns | Expected (Group H) |
|---|---|---|---|---|---|
| cq-A1-survey-figure | ✅ ok | 80 | 80 | — |  |
| cq-A2-method-technique | ✅ ok | 40 | 40 | — |  |
| cq-B1-observation-result | ✅ ok | 1149 | 1149 | — |  |
| cq-B2-jpeg-derivative | ✅ ok | 909 | 909 | developedLabel |  |
| cq-C1-agent-role | ✅ ok | 128 | 128 | — |  |
| cq-C2-role-processing-stage | ⚠️ no results | 0 | 0 | — |  |
| cq-D1-hardware-software | ✅ ok | 128 | 128 | — |  |
| cq-D2-exposure-parameters | ✅ ok | 161 | 161 | — |  |
| cq-E1-image-measurements | ✅ ok | 5265 | 5265 | — |  |
| cq-E2-ptm-header-parameters | ✅ ok | 48 | 48 | — |  |
| cq-F1-processing-chain | ✅ ok | 48 | 48 | — |  |
| cq-F2-derivation-lineage | ✅ ok | 48 | 48 | — |  |
| cq-F3-full-lineage | ✅ ok | 24 | 24 | photographerName |  |
| cq-F4-activity-enumeration | ✅ ok | 88 | 88 | aatType |  |
| cq-F5-time-spans | ✅ ok | 80 | 80 | — |  |
| cq-G1-publication-distribution | ✅ ok | 24 | 24 | nItems |  |
| cq-G2-dataset-series | ✅ ok | 91 | 91 | — |  |
| cq-G3-figure-geolocation | ✅ ok | 12 | 12 | — |  |
| cq-H1-quality-tier | ✅ ok | 40 | new | — | 40 rows — Gold 11, Silver 6, Usable 7, Rejected 16 ✅ |
| cq-H2-rejected-surveys | ✅ ok | 64 | new | — | 64 rows (16 surveys × 4) ✅ |
| cq-H3-tier-by-focus-mode | ✅ ok | 8 | new | — | 8 rows ✅ |
| cq-H4-best-survey-per-figure | ✅ ok | 17 | new | — | 17 rows over 11 figures ✅ |
| cq-H5-assessment-basis | ✅ ok | 24 | new | — | 24 rows, 1,149 observations ✅ |
| cq-chsodp1-survey-target | ✅ ok | 80 | 80 | — |  |
| cq-chsodp2-method-technique | ✅ ok | 40 | 40 | — |  |
| cq-chsodp3-observations | ✅ ok | 1149 | 1149 | — |  |
| cq-chsodp4-agent-roles | ✅ ok | 40 | 40 | — |  |
| cq-chsodp5-equipment-configuration | ✅ ok | 80 | 80 | — |  |
| cq-chsodp6-interpretation-claims | ✅ ok | 40 | 40 | — | 40 rows; 24 with 47–48 observations, 16 with none ✅ |
| cq-chsodp7-post-processed-outputs | ✅ ok | 72 | 72 | — |  |
| cq-chsodp8-acquisition-parameters | ✅ ok | 161 | 161 | — |  |
| cq-rm1-file-format-counts | ✅ ok | 4 | 4 | — |  |
| cq-rm2-figure-file-counts | ✅ ok | 11 | 11 | — |  |

Group H and chsodp6 give exactly the expected answers. `cq-C2` stays empty (P7); the empty
columns of B2, F3, F4 and G1 are known (P6, P7, P10). chsodp6's empty `observationLabel` of iter11
is gone: the query now follows chs:basedOn to the collection's members.

