# dcat:DatasetSeries

[← Home](Home.md) · Shape: **`SeriesShape`** · Status: ❌ 7 violations (false positives)

Groups the datasets of a single figure. **11 series total (F01–F11)**, one per
figure.

## Constraints

| Property | Target / value | Cardinality | SHACL |
|---|---|---|---|
| `dcat:seriesMember` | [`dcat:Dataset`](Dataset.md) | — | `sh:class dcat:Dataset` |
| `dct:creator` | `rm-agent:huseyin-erdogan` | fixed | always huseyin-erdogan (from `dct:creator` comment) |

## URI pattern

`rm-series:{figureID}` — e.g. `rm-series:F01`.

## Validation

❌ 7 violations (58 triples): `rm-series:F01` (×4), `F02`, `F03` (×2) —
*`seriesMember` value does not have class `dcat:Dataset`*.

→ **Validator limitation / false positive.** The `rdf:type dcat:Dataset` *is*
asserted in the KG (static triples in `shared.ttl`), but `validate_shapes.py` checks
only the **CBD** of the target node and doesn't resolve `rdf:type` for referenced
resources. **Action (Celian):** validate against the full KG, not CBD-only. See
[Validation](Validation.md#shape-issue--datasetseries-seriesmember).

## Related

- [Dataset](Dataset.md) · [ArchaeologicalProperty](ArchaeologicalProperty.md)
