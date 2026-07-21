# Measurements — Types, Units & EXIF Mapping

[← Home](Home.md)

Acquisition parameters are modelled as [Measurement](Measurement.md) instances,
each carrying a **measurement type**, a **unit**, and a **value**. This page lists
the controlled vocabularies and their EXIF / Getty AAT mappings.

> EXIF in Getty AAT: <https://vocab.getty.edu/aat/300410386>

## A.5 — MeasurementType (7 types)

`rm-mtype:* a owl:NamedIndividual, a-dd:MeasurementType`

| Individual | Label | EXIF tag | Getty AAT |
|---|---|---|---|
| `rm-mtype:iso` | "ISO sensitivity"@en | `SpectralSensitivity`* | — |
| `rm-mtype:f-number` | "f-number (aperture)"@en | `fNumber` | — |
| `rm-mtype:exposure-time` | "exposure time"@en | `exposureTime` | [300191218](https://vocab.getty.edu/aat/300191218) |
| `rm-mtype:focal-length` | "focal length"@en | `focalLength` | [300022676](https://vocab.getty.edu/aat/300022676) |
| `rm-mtype:file-size` | "file size"@en | *not found in EXIF* | — |
| `rm-mtype:image-width` | "image width"@en | `imageWidth` | — |
| `rm-mtype:image-height` | "image height"@en | `imageHeight` | — |

\* **ISO ↔ SpectralSensitivity caveat:** EXIF `SpectralSensitivity` is *"the spectral
sensitivity of each channel of the camera… an ASCII string compatible with the ASTM
standard"* — **not** the same as ISO sensitivity. This mapping is uncertain and
needs review.

## A.6 — MeasurementUnit (6 units)

`rm-unit:* a owl:NamedIndividual, muapit:MeasurementUnit`

| Individual | Label | Notes |
|---|---|---|
| `rm-unit:iso-sensitivity` | "ISO"@en | ⚠️ **Delete it?** — conflated with EXIF `SpectralSensitivity`. |
| `rm-unit:f-stop` | "f-stop"@en | ⚠️ Not in EXIF — **delete it?** |
| `rm-unit:second` | "second"@en | **Celian:** check if already defined elsewhere. |
| `rm-unit:millimetre` | "mm"@en | |
| `rm-unit:megabyte` | "MegaByte"@en | |
| `rm-unit:pixel` | "pixel"@en | |

## Type → unit → value-datatype

Used by the [Measurement](Measurement.md) shape (`MeasurementShape`):

| Type | Unit | `muapit:value` datatype |
|---|---|---|
| iso | iso-sensitivity | `xsd:integer` |
| f-number | f-stop | `xsd:decimal` |
| exposure-time | second | `xsd:decimal` |
| focal-length | millimetre | `xsd:decimal` |
| file-size | megabyte | `xsd:integer` |
| image-width | pixel | `xsd:integer` |
| image-height | pixel | `xsd:integer` |

## How measurements are grouped

- **Session-level** (exposure parameters): one
  [MeasurementCollection](EquipmentConfiguration.md) per
  [EquipmentConfiguration](EquipmentConfiguration.md), grouping 4 measurements —
  ISO, aperture, shutter speed, focal length.
- **Per-image:** each [PhotographicDocumentation](PhotographicDocumentation.md)
  carries a MeasurementCollection — **3** measurements for JPEG (file size, width,
  height), **2** for RAF (width, height).

The three logical measurement groups noted in the inventory are: *camera exposure
parameters*, *JPG*, and *RAW*.

## Open item

- `a-dd:hasMeasurementType` is asserted on `a-dd:Measurement` in the data but was
  missing from the ontology — **check together** whether types should be
  upper-cased. See [Gap Analysis](Gap-Analysis.md).

## Related pages

- [Measurement](Measurement.md) · [Dataset Catalogue](Dataset-Catalogue.md)
  · [CQ8](../../tests/competency-questions/cq8.rq)
