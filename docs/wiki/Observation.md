# chs:Observation

[← Home](Home.md) · Shape: **`ObservationShape`** · Status: ❌ 12 violations

A single LED-position capture within a session. Each observation yields two photo
results (JPEG + RAF) and points at the feature of interest.

## Constraints

| Property | Target | Cardinality | SHACL / notes |
|---|---|---|---|
| `chs:hasFeatureOfInterest` | [`arco:ArchaeologicalProperty`](ArchaeologicalProperty.md) | exactly 1 | all 48 observations in a session share the same FoI (cross-node — enforce via SPARQL constraint if needed) |
| `chs:hasResult` | `a-cd:PhotographicDocumentation` | exactly 2 | one JPEG (`rm-photo:{basename}-jpg`), one RAF raw (`rm-photo:{basename}-raw`) |
| `chs:usesMethod` | `rm-method:rti` | 1 | added via [Fix F](Validation.md#fix-f--usesmethod-on-observation) |
| `chs:isMemberOf` | [`chs:ObservationCollection`](ObservationCollection.md) | 1 | inverse of `hasMember`; added via [Fix E](Validation.md#fix-e--ismemberof-on-observation) |

## URI pattern

`rm-obs:{basename}` — e.g. `rm-obs:DSCF6443`.

## Validation

❌ 12 violations (56 triples):

- `isMemberOf` < 1 → **[Fix E](Validation.md#fix-e--ismemberof-on-observation)** ✅ (~1,137 → 0)
- `usesMethod` < 1 → **[Fix F](Validation.md#fix-f--usesmethod-on-observation)** ✅ (Observation total 3,415 → 1,140)
- `rm-obs:DSCF6443` `hasResult` < 2 / wrong class →
  **[pending](Validation.md#pending--dscf6443-hasresult-rti-07)** (RTI-07 missing processed output).

See [Validation](Validation.md#observation--12-56-triples).

## Related

- [PhotographicDocumentation](PhotographicDocumentation.md) · [ObservationCollection](ObservationCollection.md)
  · [ArchaeologicalProperty](ArchaeologicalProperty.md)
