# Conventions

[← Home](Home.md)

URI/IRI patterns and the OWL→SHACL mapping rules used across the model.

## URI patterns

All resources live under `https://w3id.org/rupemagna/resource/…` (see
[Namespaces](Namespaces.md) for the prefix bindings).

| Entity | Prefix | Pattern | Example |
|---|---|---|---|
| [Project](CulturalHeritageProject.md) | `rm-project` | `rm-project:rupe-magna-rti` | `rupe-magna-rti` |
| [Survey](CulturalHeritageSurvey.md) | `rm-survey` | `rm-survey:{sessionID}` | `RTI-09` |
| [EquipmentConfiguration](EquipmentConfiguration.md) | `rm-econf` | `rm-econf:{sessionID}` | `RTI-09` |
| [ObservationCollection](ObservationCollection.md) | `rm-ocoll` | `rm-ocoll:{sessionID}` | `RTI-09` |
| [Observation](Observation.md) | `rm-obs` | `rm-obs:{basename}` | `DSCF6443` |
| [PhotographicDocumentation](PhotographicDocumentation.md) | `rm-photo` | `rm-photo:{basename}-{jpg\|raw}` | `…-jpg` |
| [Dataset](Dataset.md) | `rm-data` | `rm-data:{sessionID}` | `RTI-09` |
| [DatasetSeries](DatasetSeries.md) | `rm-series` | `rm-series:{figureID}` | `F01` |
| [Distribution](Distribution.md) | `rm-dist` | `rm-dist:{sessionID}-{type}` | `RTI-03-ptm` |
| [AgentRole](AgentRole.md) | `rm-role` | `rm-role:{sessionID}-photographer` | `RTI-09-photographer` |
| Figure | `rm-fig` | `rm-fig:F{NN}` | `F01` |
| Site | `rm-site` | `rm-site:rupe-magna` | `rupe-magna` |
| [Measurement](Measurement.md) (session) | `rm-meas` | `rm-meas:{sessionID}-{type}` | `RTI-38-aperture` |
| [Measurement](Measurement.md) (image) | `rm-meas` | `rm-meas:{basename}-{format}-{type}` | — |
| Method | `rm-method` | `rm-method:rti` | `rti` |

### Identifier patterns

- Session code: `dct:identifier` matches `^RTI-\d{2}$` (e.g. `RTI-09`).
- Figure code: `dct:identifier` matches `^F\d{2}$` (e.g. `F01`).

> **Session code note:** the [Dataset Catalogue](Dataset-Catalogue.md) uses `RM-XX`;
> the KG uses `RTI-XX`. Treat them as the same session number.

## OWL → SHACL mapping rules

The constraints in the per-class pages translate OWL axioms into SHACL as follows:

| OWL axiom | SHACL constraint |
|---|---|
| `owl:qualifiedCardinality n` on property *p* with class *C* | `sh:qualifiedValueShape [ sh:class C ] ; sh:qualifiedMinCount n ; sh:qualifiedMaxCount n` |
| `owl:hasValue v` | `sh:hasValue v` |
| `owl:minCardinality n` | `sh:minCount n` |
| `owl:maxCardinality n` | `sh:maxCount n` |
| Fixed enumerated value set | `sh:in ( … )` |
| Datatype range | `sh:datatype xsd:…` |
| Per-type conditional datatype | `sh:or ( [ … ] [ … ] )` or per-type sub-shapes |
| String/identifier format | `sh:pattern "…"` |

### Design principles (from the refactor)

- Keep **OWL for inference**, **SHACL for validation** — completeness/cardinality
  rules (exactly 48 observations, exactly 2 results, ≥2 distributions) belong in
  SHACL shapes, not OWL restrictions.
- Move **hard-coded data** (the `huseyin-erdogan` creator, the CC-BY licence) out
  of `owl:hasValue` restrictions and assert it at the instance level (or as
  ontology-header metadata).

See [Ontology Refactor Checklist](Ontology-Refactor-Checklist.md) for the full plan.
