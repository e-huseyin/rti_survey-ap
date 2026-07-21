# chs:CulturalHeritageProject

[← Home](Home.md) · Shape: **`ProjectShape`** · Status: ✅ Conforms

The top-level container. **One instance only:** `rm-project:rupe-magna-rti`, which
groups all RTI acquisition sessions.

## Constraints

| Property | Target | Cardinality | SHACL |
|---|---|---|---|
| `chs:hasSurvey` | [`chs:CulturalHeritageSurvey`](CulturalHeritageSurvey.md) | groups all 40 sessions | `sh:minCount 40` **or** `sh:minCount 1` + `sh:class` |

> 🔎 **TOCHECK:** the comment on `hasSurvey` is ambiguous — require exactly 40, or
> just ≥1 with a class constraint? See [Meeting 2026-06-08](Meeting-2026-06-08.md).

## URI pattern

`rm-project:rupe-magna-rti` (singleton).

## Validation

✅ Conforms — 74 triples sampled, no violations (run 2026-05-26). See
[Validation](Validation.md).

## Related

- [CulturalHeritageSurvey](CulturalHeritageSurvey.md) · [Shapes Overview](Shapes-Overview.md)
