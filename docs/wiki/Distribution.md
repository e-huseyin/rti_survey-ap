# dcat:Distribution

[← Home](Home.md) · Shape: **`DistributionShape`** · Status: ✅ Conforms

A downloadable form of a [Dataset](Dataset.md). Three types: **JPG**, **RAW**, and
**RTI Output (PTM only)**.

## Constraints

| Property | Target | Cardinality | SHACL / notes |
|---|---|---|---|
| `schema:numberOfItems` | `xsd:integer` | 1 | **48** for JPEG & RAF distributions, **1** for PTM → conditional `sh:hasValue` per distribution type |

## URI pattern

`rm-dist:{sessionID}-{type}` — e.g. `rm-dist:RTI-03-ptm`.

```turtle
rm-dist:RTI-03-ptm
    schema:width  4500 ;
    schema:height 3400 .
```

> 📌 Gap: `schema:width`/`schema:height`, `dcat:mediaType`, and
> `prov:wasGeneratedBy` appear on distributions in the KG but aren't in the
> ontology yet — see [Gap Analysis](Gap-Analysis.md).

## Validation

✅ Conforms — 50 triples sampled, no violations.

## Related

- [Dataset](Dataset.md) · [PhotographicDocumentation](PhotographicDocumentation.md)
