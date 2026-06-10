# arco:ArchaeologicalProperty

[← Home](Home.md) · Shapes: **`FigureShape`** / **`SiteShape`** · Status: ✅ Conforms

Covers both the engraved **figures** (`rm-fig:F01`–`F11`) and the **site**
(`rm-site:rupe-magna`). Each figure is part of the site.

## Constraints

| Property | Target / value | Cardinality | SHACL / notes |
|---|---|---|---|
| `arco:isPartOf` | `rm-site:rupe-magna` | exactly 1 (figure-level) | links each figure to the site |
| `dct:identifier` | figure code | 1 | `sh:pattern "^F\d{2}$"` (e.g. `"F01"`) |
| `geo:lat`, `geo:long`, `geo:alt` | `xsd:decimal` | | per-figure coordinates |

## Site individual

```turtle
rm-site:rupe-magna a owl:NamedIndividual, arco:ArchaeologicalProperty ;
    geosparql:hasGeometry [ a geosparql:Geometry ;
        geosparql:asWKT "POINT(10.264064 46.292692 679.9)"^^geosparql:wktLiteral ] ;
    schema:addressLocality "Grosio" ;
    schema:addressRegion   "Lombardy" ;
    schema:addressCountry  "IT" ;
    rdfs:label "Rupe Magna Rock Art Site"@en .
```

> ❓ Should `rupe-magna` also be a `cis:ArchaeologicalPark`? `geosparql:Geometry`
> needs adding to the ontology — see [Gap Analysis](Gap-Analysis.md).

## URI patterns

- Figure: `rm-fig:F{NN}` — e.g. `rm-fig:F01`.
- Site: `rm-site:rupe-magna`.

## Validation

✅ Conforms — 45 triples sampled, no violations.

> A residual *"rm-fig:FXX not typed as chs:CulturalProperty"* warning elsewhere is a
> false positive (the validator doesn't load `rupemagna-rti-module.ttl`, which holds
> the `arco:ArchaeologicalProperty ⊑ chs:CulturalProperty` bridge). See
> [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md).

## Related

- [CulturalHeritageSurvey](CulturalHeritageSurvey.md) (`isSurveyOf`) ·
  [Observation](Observation.md) (`hasFeatureOfInterest`) · [DatasetSeries](DatasetSeries.md)
