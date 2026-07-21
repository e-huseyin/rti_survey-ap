# Gap Analysis — Ontology vs Knowledge Graph

[← Home](Home.md)

Cross-check of `src/ontology/rupemagna-rti-ontology.owl` against the instance data
`tests/data/rupe-magna-final_annotated.ttl` (formerly `rupe-magna-final.ttl`).

## Class / property inventory

Status legend: **In ontology**, **In data**, **In both**, **Not used** (declared
somewhere but not exercised).

### Classes

| # | Prefix | Name | Status | Notes |
|---|---|---|---|---|
| 1 | (base) | Method | — | |
| 2 | rti | PhotographicAcquisitionMethod | Not used | **Why not used?** |
| 3 | tiapit | TimeInterval | — | |
| 4 | core | [AgentRole](AgentRole.md) | In ontology | Agent + role (Photographer). `core:hasAgentRole rm-role:RTI-15-photographer` → **"NOT GOOD AT ALL"**. |
| 5 | core | Agent | In data | |
| — | foaf | Person | In both | One shared individual. |
| 6 | roapit | Role | | |
| 7 | rti | Equipment | — | **Check it!** |
| 8 | chs | Equipment | In ontology | |
| 9 | (base) | Hardware | Not used | **Why?** |
| — | chs | Hardware | In both | Two items: RTI Dome 460 mm 48 LEDs; Fujifilm X-S20. |
| 10 | a-dd | Software | Not used | RelightLab. |
| 11 | chs | [EquipmentConfiguration](EquipmentConfiguration.md) | In ontology | Via `usesEquipmentConfiguration`. References hardware (dome + camera) + per-session settings. |
| 12 | a-cd | MeasurementCollection | In ontology (a-dd) | 3 groups: exposure parameters / JPG / RAW. |
| 13 | a-dd | [Measurement](Measurement.md) | In ontology | Type + unit + value. |
| 14 | chs | [ObservationCollection](ObservationCollection.md) | In ontology | 48 observations per session (sometimes 47). |
| 15 | a-cd | PhotographicRecording | Not used | **Why?** |
| 16 | a-cd | [PhotographicDocumentation](PhotographicDocumentation.md) | In ontology | Subclass of `chs:Result`. A single photograph file. |
| 17 | chs | Result | In ontology | Output of a survey observation. |
| 18 | chs | FeatureOfInterest | In ontology, not in final.ttl | |
| 19 | arco | [ArchaeologicalProperty](ArchaeologicalProperty.md) | In ontology | |
| 20 | chs | CulturalProperty | In ontology | (spelled "CulturalPoperty" in the notes). |
| 21 | dcat | [Dataset](Dataset.md) | In ontology | One RTI acquisition session. |
| 22 | dcat | [DatasetSeries](DatasetSeries.md) | In both | Group of all datasets (40). |
| — | dcat | [Distribution](Distribution.md) | In both | 3 types: JPG / RAW / RTI Output (PTM only). |
| 23 | core | Location | Not used | (See `rm-site:rupe-magna` block below.) |
| 24 | cis | ArchaeologicalPark | Not used | Isn't *rupemagna* an ArchaeologicalPark? |
| 25 | a-cd | PhotoInterpretationRendering | Not used | **To solve later.** |
| 26 | chs | [CulturalHeritageSurvey](CulturalHeritageSurvey.md) | In both | One RTI photographic survey. |

### Properties

| # | Prefix | Name | Status | Notes |
|---|---|---|---|---|
| 27 | a-cd | caption | In both | |
| 28 | a-cd | digitalFileName | In both | |
| 29 | a-cd | License | In both | CC licence. |
| 30 | a-cd | isSurveyOn | In both | ⚠️ See **Fix A** — should be `chs:isSurveyOf`. |
| 31 | tiapit | startTime | In data, not in ontology | **Do you represent it somewhere?** |
| 32 | tiapit | endTime | In data, not in ontology | |
| 33 | core | hasAgentRole | In both | **To check together.** |
| 34 | (base) | usesSurveyEquipmentConfiguration | Not used | **Why isn't it used?** |
| 35 | (base) | usesEquipment | In both | |

### Vocabularies

| # | Prefix | Status |
|---|---|---|
| 36 | a-dd | In ontology and in data |
| 37 | muapit | In ontology and in data |

## In KG but not in ontology

**Missing classes**

- `geosparql:Geometry` → **add it to the ontology.**
- `core:Agent` (already handled above).

**Missing properties**

- `a-dd:hasMeasurementType` (attached to `a-dd:Measurement`) — **check together:
  types are supposed to be UpperCase?**
- `geo:asWKT` / `geosparql:asWKT` — defines geo coordinates.
- `schema:width` (25×), `schema:height` (24×) — e.g.
  `rm-dist:RTI-03-ptm schema:width 4500 ; schema:height 3400`.
- `dcat:mediaType` (24×) → **add to ontology.**
- `prov:wasGeneratedBy` (24×).
- `geo:hasGeometry` (1×), `schema:version` (1×), `dcterms:type` (1×), `foaf:page`.

> "**Can you define me what is a Survey?**" — open definitional question, see
> [Meeting 2026-06-08](Meeting-2026-06-08.md).

## In ontology but not in KG

- *(none recorded yet — to be completed.)*

## Site individual (reference)

```turtle
rm-site:rupe-magna a owl:NamedIndividual, arco:ArchaeologicalProperty ;
    geosparql:hasGeometry [ a geosparql:Geometry ;
        geosparql:asWKT "POINT(10.264064 46.292692 679.9)"^^geosparql:wktLiteral ] ;
    schema:addressLocality "Grosio" ;
    schema:addressRegion   "Lombardy" ;
    schema:addressCountry  "IT" ;
    dct:description "Parco delle Incisioni Rupestri di Grosio — approximately
        84 × 35 metres of alpine rock art surface in Upper Valtellina, Northern
        Italy, featuring over 5,454 petroglyphs spanning the Bronze and Iron Ages."@en ;
    rdfs:label "Rupe Magna Rock Art Site"@en .
```

See [ArchaeologicalProperty](ArchaeologicalProperty.md).

## Prefix hygiene

The notes flag prefix IRIs to double-check — see [Namespaces](Namespaces.md). In
particular the `muapit` / `roapit` / `tiapit` ODP IRIs and the `rm-*` resource
prefixes were called out for verification.

## Related pages

- [Validation](Validation.md) · [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md)
  · [Namespaces](Namespaces.md)
