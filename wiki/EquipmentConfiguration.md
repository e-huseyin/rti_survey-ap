# chs:EquipmentConfiguration

[← Home](Home.md) · Shape: **`EquipmentConfigurationShape`** · Status: ❌ 13 violations

The hardware + settings used for a session: the dome and the camera, plus a
measurement collection of the session's exposure parameters.

## Constraints

| Property | Target | Cardinality | SHACL / notes |
|---|---|---|---|
| `chs:usesEquipment` | `chs:Hardware` | exactly 2 | always `rm-equip:rti-dome` + `rm-equip:fujifilm-xs20` → two `sh:hasValue` qualified constraints |
| `a-dd:hasMeasurementCollection` | `a-dd:MeasurementCollection` | exactly 1 | groups 4 exposure measurements: ISO, aperture, shutter speed, focal length |
| `chs:isEquipmentConfigurationOf` | [`chs:CulturalHeritageSurvey`](CulturalHeritageSurvey.md) | min 1 | inverse of `usesEquipmentConfiguration`; added via [Fix C](Validation.md#fix-c--isequipmentconfigurationof) |

## Equipment

| Item | URI |
|---|---|
| RTI Dome — 460 mm — 48 LEDs | `rm-equip:rti-dome` |
| Fujifilm X-S20 | `rm-equip:fujifilm-xs20` |

The 4 exposure measurements are [Measurement](Measurement.md) instances grouped in a
`MeasurementCollection`; see [Measurements](Measurements.md).

## URI pattern

`rm-econf:{sessionID}` — e.g. `rm-econf:RTI-09`.

## Validation

❌ 13 violations (48 triples):

- `usesEquipment` **MaxCount** (RTI-34/35/37/38/40) — ⚠️ **shape bug**: maxCount
  should be **2**, not 1. KG is correct → **[Fix G](Validation.md#fix-g--usesequipment-maxcount-should-be-2)** (shape fix pending).
- `isEquipmentConfigurationOf` < 1 → **[Fix C](Validation.md#fix-c--isequipmentconfigurationof)** ✅ (96 → 72).
- `usesEquipment` < 2 and `hasMeasurementCollection` < 1 (RTI-33) — data gaps.

See [Validation](Validation.md#equipmentconfiguration--13-48-triples).

## Related

- [CulturalHeritageSurvey](CulturalHeritageSurvey.md) · [Measurement](Measurement.md)
  · [Measurements](Measurements.md)
