# dcat:Dataset

[← Home](Home.md) · Shape: **`DatasetShape`** · Status: ❌ 1 violation

One RTI acquisition dataset session, published with at least two distributions
(JPEG + RAF; selected sessions add a PTM).

## Constraints

| Property | Target / value | Cardinality | SHACL |
|---|---|---|---|
| `dct:creator` | `rm-agent:huseyin-erdogan` | fixed | `sh:hasValue` |
| `dct:license` | CC BY 4.0 | fixed | `sh:hasValue` |
| `dcat:distribution` | [`dcat:Distribution`](Distribution.md) | min 2 | JPEG export + RAF raw; sessions with RTI output add a third (`-ptm`/`-hsh`/`-bilinear`) |
| `dct:spatial` | `rm-site:rupe-magna` | fixed | `sh:hasValue` |
| `dct:identifier` | session code | 1 | `sh:pattern "^RTI-\d{2}$"` (e.g. `"RTI-09"`) |
| `dct:issued` | `xsd:date` | 1 | |

## URI pattern

`rm-data:{sessionID}` — e.g. `rm-data:RTI-09`.

## Validation

❌ 1 violation (53 triples): `rm-data:RTI-07` has `dcat:distribution` < 2 →
**[pending](Validation.md#pending--rti-07-distribution--2)** (linked to the DSCF6443
`hasResult` gap). See [Validation](Validation.md#dataset--1-53-triples).

## Related

- [Distribution](Distribution.md) · [DatasetSeries](DatasetSeries.md)
  · [ArchaeologicalProperty](ArchaeologicalProperty.md) · [Dataset Catalogue](Dataset-Catalogue.md)
