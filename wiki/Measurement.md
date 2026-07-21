# a-dd:Measurement

[← Home](Home.md) · Shape: **`MeasurementShape`** · Status: ❌ 2 violations

A single measured value — type + unit + value. Used for both session-level exposure
parameters and per-image properties. The full vocabularies and EXIF/Getty mappings
live in [Measurements](Measurements.md).

## Constraints

| Property | Target | Cardinality | SHACL |
|---|---|---|---|
| `a-dd:measurementType` | `a-dd:MeasurementType` | exactly 1 | closed set of 7 → `sh:in` |
| `muapit:hasMeasurementUnit` | `muapit:MeasurementUnit` | exactly 1 | closed set of 6 → `sh:in` |
| `muapit:value` | `xsd:integer` / `xsd:decimal` | 1 | conditional datatype per type (`sh:or` of pairs, or per-type sub-shapes) |

### Closed sets

- **7 types:** iso, f-number, exposure-time, focal-length, file-size, image-width,
  image-height.
- **6 units:** iso-sensitivity, f-stop, second, millimetre, megabyte, pixel.
- **Value datatype:** `xsd:integer` for ISO, file-size, image-width, image-height;
  `xsd:decimal` for aperture, exposure-time, focal-length.

See the full type→unit→datatype table in [Measurements](Measurements.md).

## URI patterns

- Session-level: `rm-meas:{sessionID}-{type}` — e.g. `rm-meas:RTI-38-aperture`.
- Image-level: `rm-meas:{basename}-{format}-{type}`.

## Validation

❌ 2 violations (54 triples): `rm-meas:RTI-38-aperture` is missing both
`a-dd:measurementType` and `muapit:hasMeasurementUnit`. **Data fix** required. See
[Validation](Validation.md#measurement--2-54-triples).

## Related

- [Measurements](Measurements.md) · [EquipmentConfiguration](EquipmentConfiguration.md)
  · [PhotographicDocumentation](PhotographicDocumentation.md) · [CQ8](../../tests/competency-questions/cq8.rq)
