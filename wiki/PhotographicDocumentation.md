# a-cd:PhotographicDocumentation

[← Home](Home.md) · Shape: **`PhotoShape`** · Status: ✅ Conforms

A single photograph file (subclass of `chs:Result`). Each [Observation](Observation.md)
has two: a JPEG and a RAF raw.

## Constraints

| Property | Target / value | Cardinality | SHACL |
|---|---|---|---|
| `dct:creator` | `rm-agent:huseyin-erdogan` | fixed | `sh:hasValue` (`owl:hasValue` → `sh:hasValue`) |
| `dct:rights` | `<https://creativecommons.org/licenses/by/4.0/>` | fixed | `sh:hasValue` |
| `dct:isPartOf` | [`dcat:Distribution`](Distribution.md) | exactly 1 | JPEG → `-jpg` distribution; RAF → `-raw` (conditional, pattern-based) |
| `dct:created` | `xsd:dateTime` | 1 | EXIF `CreateDate` |
| `dct:format` | MIME string | 1 | `sh:in ("image/jpeg" "image/x-fujifilm-raf" "image/x-ptm")` |
| `a-cd:digitalFileName` | literal | min 1 (implied) | |
| `a-cd:hasCaption` | literal | min 1 (implied) | |

### Per-image MeasurementCollection

| Format | Measurements |
|---|---|
| JPEG | 3 — file size, width, height |
| RAF | 2 — width, height |

Conditional cardinality by format. See [Measurements](Measurements.md).

## URI pattern

`rm-photo:{basename}-{jpg|raw}` — e.g. `rm-photo:DSCF6443-jpg`.

## Validation

✅ Conforms — 52 triples sampled, no violations.

> ⚠️ Related gap: `rm-obs:DSCF6443` (RTI-07) is missing a properly typed
> `PhotographicDocumentation` result — see [Observation](Observation.md) and
> [Validation](Validation.md#pending--dscf6443-hasresult-rti-07).

## Related

- [Observation](Observation.md) · [Distribution](Distribution.md) · [Measurement](Measurement.md)
