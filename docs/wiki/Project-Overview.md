# Project Overview

[← Home](Home.md)

**RUPE_MAGNA × design.** An ontology and SHACL application profile for the
semantic documentation of an RTI (Reflectance Transformation Imaging) photographic
campaign on the *Rupe Magna* rock-art site.

## Repository & hosting

- **Canonical repo (Codeberg):** <https://codeberg.org/cringwald/RupeMagnaOnto>
  — the ontology should rely on this Codeberg repository.
- After the *RupeMagna RTI pipeline* is pushed to Codeberg: it can be left to
  close, invite **Celian** to the repo, then `git clone` / `git push`.

```
git clone https://codeberg.org/cringwald/RupeMagnaOnto
# … then git push
```

## Validation / QA tooling

| Tool | URL | Use |
|---|---|---|
| TestArcheoOntologies | <https://codeberg.org/cringwald/TestArcheoOntologies> | Helper for validating the graph. |
| OOPS! (OntOlogy Pitfall Scanner) | <https://oops.linkeddata.es/report.jsp> | Ontology pitfall scan. |

## The campaign in numbers

- **40** RTI acquisition sessions (`RM-01`…`RM-40`), **24** selected after quality
  analysis — see [Dataset Catalogue](Dataset-Catalogue.md).
- **11** engraved figures (`F01`–`F11`), grouped as [DatasetSeries](DatasetSeries.md).
- **48** photographs per session = 6 elevation tiers × 8 azimuth LED positions
  (occasionally 47 — incomplete sessions).
- Each photo stored as **JPEG + RAF (raw)**; selected sessions also have an **RTI
  output** (PTM).

## Equipment

| Item | URI | Notes |
|---|---|---|
| RTI Dome — 460 mm — 48 LEDs | `rm-equip:rti-dome` | Hemispherical RTI dome. |
| Fujifilm X-S20 | `rm-equip:fujifilm-xs20` | Camera. |
| RelightLab (software) | — | `a-dd:Software`; *not used in the model yet.* |

Each session ties these together through an [EquipmentConfiguration](EquipmentConfiguration.md)
(exactly 2 hardware items + one measurement collection of exposure parameters).

## RTI vs EXIF — the open question

A recurring discussion point (see [Meeting 2026-06-08](Meeting-2026-06-08.md)):
**what is the difference between RTI data and EXIF data, and what do we represent?**

- **EXIF** parameters (ISO, f-number, exposure time, focal length, image width/height)
  are modelled as [Measurement](Measurement.md) instances. See the EXIF ↔ model
  mapping in [Measurements](Measurements.md).
- **RTI** is the acquisition *method* (`rm-method:rti`) and its processed output
  (PTM distribution).

## Related pages

- [Competency Questions](Competency-Questions.md) · [Gap Analysis](Gap-Analysis.md)
  · [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md) · [Validation](Validation.md)
