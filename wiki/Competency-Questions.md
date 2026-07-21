# Competency Questions

[← Home](Home.md)

The ontology is driven by competency questions (CQs). Eight are formalised as
SPARQL in `tests/competency-questions/` (`cq1.rq`…`cq8.rq`); a further quality-analysis
use case is captured below.

## Formalised CQs (`tests/competency-questions/`)

| # | Question | Key terms |
|---|---|---|
| [CQ1](../../tests/competency-questions/cq1.rq) | Which survey/investigation activities were performed on a given cultural property or feature of interest? | `chs:CulturalHeritageSurvey`, `chs:isSurveyOn`, `chs:FeatureOfInterest` |
| [CQ2](../../tests/competency-questions/cq2.rq) | Which method/technique was adopted in a specific survey? | `chs:usesMethod` |
| [CQ3](../../tests/competency-questions/cq3.rq) | Which observations were produced during a given survey? | `chs:hasObservation`, `chs:produces` |
| [CQ4](../../tests/competency-questions/cq4.rq) | Which experts participated, and with which roles? | `core:hasAgentRole`, `core:isRoleOf`, `core:withRole` |
| [CQ5](../../tests/competency-questions/cq5.rq) | Which hardware/software/configurations were used? | `chs:usesEquipmentConfiguration`, `chs:usesEquipment` |
| [CQ6](../../tests/competency-questions/cq6.rq) | What interpretations/claims are supported by the observations? | `chs:Interpretation`, `chs:basedOn`, `chs:supports` |
| [CQ7](../../tests/competency-questions/cq7.rq) | How are post-processed outputs related to acquisition/observation activities? | `chs:produces`, `dcat` |
| [CQ8](../../tests/competency-questions/cq8.rq) | Which acquisition parameters characterised a photographic acquisition cycle? | `a-dd:Measurement`, `a-dd:measurementType`, `muapit:hasMeasurementUnit` |

> **Note:** the CQ SPARQL files use the *italia* namespaces for `core`/`roapit`/`muapit`
> (e.g. `https://w3id.org/italia/onto/core/`), whereas the ontology and data use the
> ArCo / ODP namespaces. Reconcile before running the CQs against the KG — see
> [Namespaces](Namespaces.md). CQ3/CQ7 also use `chs:hasObservation`/`chs:produces`,
> which differ from the `chs:hasMember`/`chs:hasResult` used in the data.

## Use case — access to survey details after quality analysis

> Some RTI datasets are refuted because of poor quality / noisy light captures /
> equipment movement. **How do we access the details of a survey after quality
> analysis?**

Derived questions:

- Which datasets were **refuted** after human analysis?
- **Who** analysed this artefact?
- **Why** were these datasets refuted?
- Under which **level of quality** were the measurements captured?

The per-session quality tier and the free-text technical observations that answer
"why refuted" are catalogued in the [Dataset Catalogue](Dataset-Catalogue.md).
The "who analysed" link currently resolves to the photographer
([AgentRole](AgentRole.md)); a distinct *analyst* role may be needed.

## CRMsci mapping targets

The 40-dataset report (24 selected) still needs mapping to **CIDOC CRMsci v3.2**
([PDF](https://cidoc-crm.org/sites/default/files/CRMsci-v3.2.pdf)). Candidate
classes to check:

- **S6** Data Evaluation — the quality-tier decision (selected / refuted).
- **S15** Observable Entity.
- **S21** Measurement — aligns with [Measurement](Measurement.md).

### From arXiv 2505.13276 (further candidates)

- `crm:E73_Information_Object`
- `crm:P67_refers_to`
- `crm:P70i_is_documented_in`
- `crm:P129_is_about` — *"X figure is about the Warrior figure?"* → could this be an
  interpretation?
- No properties yet for **PTM licence** — check <https://creativecommons.org/ns>.

### Idea — document the image-processing step

- Export processing logs (e.g. as JSON): processing time, MB, IRI links.
- Add Getty AAT vocabulary terms (see [Measurements](Measurements.md)).

## Related pages

- [Dataset Catalogue](Dataset-Catalogue.md) · [Measurements](Measurements.md)
  · [CulturalHeritageSurvey](CulturalHeritageSurvey.md)
