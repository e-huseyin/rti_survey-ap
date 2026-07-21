# chs:ObservationCollection

[← Home](Home.md) · Shape: **`ObservationCollectionShape`** · Status: ❌ 1 violation

Groups the 48 observations of a session — one per LED position (6 elevation tiers ×
8 azimuth positions). Occasionally 47 (incomplete acquisition).

## Constraints

| Property | Target | Cardinality | SHACL |
|---|---|---|---|
| `chs:hasMember` | [`chs:Observation`](Observation.md) | exactly 48 | `sh:qualifiedValueShape` count 48 |

## URI pattern

`rm-ocoll:{sessionID}` — e.g. `rm-ocoll:RTI-09`.

## Validation

❌ 1 violation (74 triples): `rm-ocoll:RTI-40` has `hasMember` < 48 →
**[pending](Validation.md#pending--rti-40-hasmember--48)** (incomplete RTI-40
session; re-examine raw dataset). See [Validation](Validation.md#observationcollection--1-74-triples).

## Related

- [Observation](Observation.md) · [CulturalHeritageSurvey](CulturalHeritageSurvey.md)
