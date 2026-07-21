# Namespaces

Prefixes used across the ontology (`src/ontology/rupemagna-rti-ontology.owl`) and the
instance data (`tests/data/rupe-magna-final_annotated.ttl`).

[← Home](Home.md)

## External / standard vocabularies

| Prefix | Namespace IRI |
|---|---|
| `a-cd` | `https://w3id.org/arco/ontology/context-description/` |
| `a-dd` | `https://w3id.org/arco/ontology/denotative-description/` |
| `arco` | `https://w3id.org/arco/ontology/arco/` |
| `core` | `https://w3id.org/arco/ontology/core/` |
| `chs` | `http://www.ontologydesignpatterns.org/cp/owl/culturalheritagesurvey.owl#` |
| `dcat` | `http://www.w3.org/ns/dcat#` |
| `dct` | `http://purl.org/dc/terms/` |
| `foaf` | `http://xmlns.com/foaf/0.1/` |
| `geo` | `http://www.w3.org/2003/01/geo/wgs84_pos#` |
| `geosparql` | `http://www.opengis.net/ont/geosparql#` |
| `muapit` | `http://www.ontologydesignpatterns.org/ont/dul/muapit.owl#` |
| `roapit` | `http://www.ontologydesignpatterns.org/ont/ro/roapit.owl#` |
| `tiapit` | `http://www.ontologydesignpatterns.org/ont/ti/tiapit.owl#` |
| `prov` | `http://www.w3.org/ns/prov#` |
| `schema` | `https://schema.org/` |
| `owl` | `http://www.w3.org/2002/07/owl#` |
| `rdf` | `http://www.w3.org/1999/02/22-rdf-syntax-ns#` |
| `rdfs` | `http://www.w3.org/2000/01/rdf-schema#` |
| `xsd` | `http://www.w3.org/2001/XMLSchema#` |

## Project resource namespaces (`rm-*`)

All under `https://w3id.org/rupemagna/resource/…`.

| Prefix | Namespace IRI | Used for |
|---|---|---|
| `rm-project` | `…/project/` | [CulturalHeritageProject](CulturalHeritageProject.md) |
| `rm-survey` | `…/survey/` | [CulturalHeritageSurvey](CulturalHeritageSurvey.md) |
| `rm-econf` | `…/equipment-config/` | [EquipmentConfiguration](EquipmentConfiguration.md) |
| `rm-equip` | `…/equipment/` | Hardware instances |
| `rm-ocoll` | `…/observation-collection/` | [ObservationCollection](ObservationCollection.md) |
| `rm-obs` | `…/observation/` | [Observation](Observation.md) |
| `rm-photo` | `…/photo/` | [PhotographicDocumentation](PhotographicDocumentation.md) |
| `rm-data` | `…/dataset/` | [Dataset](Dataset.md) |
| `rm-series` | `…/dataset-series/` | [DatasetSeries](DatasetSeries.md) |
| `rm-dist` | `…/distribution/` | [Distribution](Distribution.md) |
| `rm-role` | `…/role/` | [AgentRole](AgentRole.md) |
| `rm-agent` | `…/agent/` | Agents (e.g. `huseyin-erdogan`) |
| `rm-fig` | `…/figure/` | [ArchaeologicalProperty](ArchaeologicalProperty.md) (figures) |
| `rm-site` | `…/site/` | [ArchaeologicalProperty](ArchaeologicalProperty.md) (site) |
| `rm-meas` | `…/measurement/` | [Measurement](Measurement.md) |
| `rm-mtype` | `…/measurement-type/` | Measurement types |
| `rm-unit` | `…/measurement-unit/` | Measurement units |
| `rm-mcoll` | `…/measurement-collection/` | Measurement collections |
| `rm-method` | `…/method/` | Methods (`rm-method:rti`) |

## Prefix hygiene — to verify

The notes flag the following for a double-check (see [Gap Analysis](Gap-Analysis.md)):

- **ODP IRIs to confirm** — `muapit` (`…/ont/dul/muapit.owl#`),
  `roapit` (`…/ont/ro/roapit.owl#`), `tiapit` (`…/ont/ti/tiapit.owl#`).
- The full set of `rm-*` resource prefixes was called out as *"do not have to be
  declared like that"* — review the binding style before publishing.
- ⚠️ The competency-question SPARQL files use **different** namespaces for
  `core` / `roapit` / `muapit` (the `https://w3id.org/italia/onto/…` family)
  than the ontology and data (ArCo). Reconcile before running the CQs — see
  [Competency Questions](Competency-Questions.md).
