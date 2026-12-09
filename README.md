# Rupe Magna RTI Ontology

<!-- xdigcheck-badges:start -->
[![XDC: SHACL · iter11: 30/54 passing](badges/shacl.svg)](iterations/iter11/validation/shacl_validation_results/shacl-report-2026-12-08.md)
[![XDC: CQs · iter11: 26/28 answered](badges/cq.svg)](iterations/iter11/validation/cq_results/competency-questions-report-2026-12-08.md)
[![XDC: ontology used · iter11: 95%](badges/ontology-used.svg)](iterations/iter11/validation/ontology_gap_analysis/ontology-analysis-2026-12-08.md)
[![XDC: undeclared terms · iter11: 0](badges/undeclared-terms.svg)](iterations/iter11/validation/ontology_gap_analysis/ontology-analysis-2026-12-08.md)
<!-- xdigcheck-badges:end -->

**[Documentation site: cringwald.codeberg.page/RupeMagnaOnto](https://cringwald.codeberg.page/RupeMagnaOnto/)**
— ontology docs & WebVOWL, X-DigCheck evolution dashboard,
[XDC-AP viewer](https://cringwald.codeberg.page/RupeMagnaOnto/ap-viewer/).

An ontology and SHACL application profile for the semantic documentation of an RTI
(Reflectance Transformation Imaging) photographic acquisition campaign on the *Rupe Magna*
rock-art site (Grosio, Valtellina, Italy).

> This repository is structured to comply with the
> [Technical Rulebook for INFINITY Developers](https://codeberg.org/infinity-project/rulebook)
> v1.0. Run `scripts/bootstrap.sh` to (re)fill the placeholders below, then `scripts/validate.sh`
> to check compliance.

## Status

| | |
|---|---|
| Champion | Célian Ringwald (University of Bologna) |
| Work package | WP5 |
| Pilot | D3ARCHEO |
| Component type | Ontology |
| Latest release | Not yet released (pre-release development) |
| Licence | CC-BY-4.0 |
| DOI | Not yet minted — assigned at first Zenodo archival, see [docs/release-process.md](docs/release-process.md) |

## Project overview

40 RTI acquisition sessions (24 selected after quality analysis) were carried out over 11
engraved figures on the Rupe Magna rock-art site. This component models that campaign end to
end: the survey activity, equipment, acquisition parameters, the 48-photograph observation set
per session, the resulting JPEG/RAF/PTM distributions, and the quality-evaluation/selection
process — reusing the CHS-ODP + ArCo backbone and aligning to CIDOC CRM where it falls short.
A SHACL application profile validates instance data against the model, and 8 SPARQL
competency questions exercise it against the actual campaign dataset.

See [docs/wiki/Project-Overview.md](docs/wiki/Project-Overview.md) for the full picture
(equipment, dataset numbers, the RTI-vs-EXIF distinction) and
[docs/wiki/Home.md](docs/wiki/Home.md) for the wiki index. The ongoing, test-driven correction
of the model follows [SAMOD](iterations/plan_1_ontology_cleaning/methodology.md#samod) +
[eXtreme Design](iterations/plan_1_ontology_cleaning/methodology.md#xd); see
[iterations/](iterations/) for the iteration log.

## Installation

### Prerequisites

- No build step: the ontology (`src/ontology/*.owl`) and SHACL shapes
  (`tests/shapes/`) are static RDF files, consumable by any OWL/SHACL-capable tool
  (Protégé, rdflib, pySHACL, TopBraid, ROBOT, …).
- To run the competency questions or SHACL validation yourself: Python 3 with `rdflib` and
  `pyshacl` (`pip install rdflib pyshacl`), or an equivalent SPARQL/SHACL engine.

### Setup

```bash
git clone https://codeberg.org/cringwald/RupeMagnaOnto
cd RupeMagnaOnto
pip install rdflib pyshacl
```

## Usage

Load the ontology and the exemplar instance data, then run a competency question or a SHACL
validation pass:

```bash
# Example: validate the annotated exemplar dataset against the SHACL application profile
pyshacl -s tests/shapes/shacl_to_owl/V0 -d tests/data/rupe-magna-final_annotated.ttl

# Example: run competency question 1 against the ontology + full instance graph
python -c "
from rdflib import Graph
g = Graph()
g.parse('src/ontology/rupemagna-rti-ontology.owl')
g.parse('tests/data/rupe-magna-final.ttl', format='turtle')
print(g.query(open('tests/competency-questions/cq1.rq').read()).serialize(format='txt').decode())
"
```

See [`examples/`](examples/) for a walked-through runnable sample and
[`tests/`](tests/) — competency questions, SHACL shapes, and exemplar instance data — for a
working, minimal usage reference.

## Validation status

The badges at the top of this README restate the latest [X-DigCheck](https://codeberg.org/cringwald/X-DigCheck)
reports committed under `iterations/iterN/validation/` (SHACL shapes passing, competency
questions answered, share of ontology terms used in the KG, KG terms missing from the ontology);
each badge links to the report it was read from. After exporting new reports from the X-DigCheck
portal into an iteration's `validation/` subfolders, regenerate them with:

```bash
python scripts/make_badges.py            # rewrites badges/*.svg and the badge block above
python scripts/make_badges.py --check    # exits 1 if they are out of date (for CI)
```

The script (standard library only) comes from
[X-DigCheck_template](https://codeberg.org/cringwald/X-DigCheck_template).

## API documentation

Not applicable — this component publishes an ontology and SHACL application profile, not a
service endpoint. Term-level documentation lives in [docs/wiki/](docs/wiki/) (one page per
class/shape) and namespace prefixes are listed in
[docs/wiki/Namespaces.md](docs/wiki/Namespaces.md).

## Documentation site

A static docs site lives under [`docs/`](docs/) — a landing page ([`docs/index.html`](docs/index.html))
linking:

- **Ontology docs, WebVOWL & LODE cross-reference** ([`docs/ontology/`](docs/ontology/)) — a
  WIDOCO-style page for the latest ontology iteration, generated by
  `scripts/generate_ontology_docs.py`: an interactive WebVOWL diagram
  (`scripts/owl_to_webvowl.py`) plus a [LODE](https://essepuntato.it/lode/)-style
  cross-reference (`scripts/lode_crossref.py`, reimplemented in Python rather than calling the
  live LODE service) with one entry per native class/property — definition, hierarchy,
  domain/range, sub-property, and inverse relations. A module switcher covers the global merged
  ontology and each of its 7 modules (`iterations/iterN/ontology/modules/`).
- **X-DigCheck history** ([`docs/dataviz/dashboard.html`](docs/dataviz/dashboard.html)) — the
  ontology-evolution dashboard (CQ/SHACL pass rates, class/property counts, TBox/ABox drift)
  across every tracked iteration, generated by `scripts/generate_dataviz.py`.

- **XDC-AP viewer** ([`ap-viewer/`](ap-viewer/), published at
  [`/ap-viewer/`](https://cringwald.codeberg.page/RupeMagnaOnto/ap-viewer/)) — an interactive
  Graffoo view of the last iteration (`iterations/iter11` today), by module, linked to its
  competency questions, SHACL shapes and vocabularies, with the X-DigCheck status of each. The
  page is static and also opens from disk; its data is generated by `scripts/xdc_ap_viewer.py`
  (needs `rdflib`), and `scripts/pages_publish.sh` publishes it. It lives at the repository root,
  as in [X-DigCheck_template](https://codeberg.org/cringwald/X-DigCheck_template), not under
  `docs/`: the landing page's link to it only resolves on the published site. See
  [`ap-viewer/README.md`](ap-viewer/README.md).

Published via [Codeberg Pages](https://docs.codeberg.org/codeberg-pages/) at:

```
https://cringwald.codeberg.page/RupeMagnaOnto/
```

Codeberg Pages serves from a branch literally named `pages` (not `main`), whose root mirrors the
contents of `docs/`. That branch isn't kept in sync automatically yet — after regenerating
`docs/ontology/` or `docs/dataviz/`, re-push `docs/`'s contents to the root of the `pages` branch
to publish the update. The viewer is the exception: after `python scripts/xdc_ap_viewer.py`,
`bash scripts/pages_publish.sh` adds a commit to `pages` that refreshes `ap-viewer/` and the
landing page, and leaves the rest of the branch as it is.

## FAQ

**Q: What's the difference between the SHACL folders in `tests/shapes/`?**
A: `shacl_from_onto/` are shapes generated to capture constraints stripped out of the OWL
model (cardinalities, fixed values); `shacl_to_owl/V0/` is the fuller, independently-authored
application profile. See [docs/wiki/Shapes-Overview.md](docs/wiki/Shapes-Overview.md).

**Q: Where do I find the campaign's raw data (photographs, RTI/PTM outputs)?**
A: Not in this repository — this repo holds the semantic model and the instance-data
exemplars used to test it (`tests/data/`), not the media assets themselves.

## AI usage declaration

See [`AI_USAGE.md`](AI_USAGE.md) for the full policy on what AI systems may and may not do with
this repository's contents, and [`ai.txt`](ai.txt) for the machine-readable version of the same
policy.

## Citation

If you use this ontology, please cite it. See [`CITATION.cff`](CITATION.cff) for a
machine-readable citation, to be kept in sync with the DOI once the first release is archived
on Zenodo.

## Repository contents

| File | Purpose |
|---|---|
| [LICENSE](LICENSE) | Licence terms (CC-BY-4.0) |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |
| [MAINTAINERS.md](MAINTAINERS.md) | Ownership and roles (Champion, deputy) |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Behavioural expectations for contributors |
| [CHANGELOG.md](CHANGELOG.md) | Notable changes per release |
| [SECURITY.md](SECURITY.md) | How to report vulnerabilities |
| [SUPPORT.md](SUPPORT.md) | How to request help or report issues |
| [AI_USAGE.md](AI_USAGE.md) / [ai.txt](ai.txt) | AI usage and access policy |
| [codemeta.json](codemeta.json) | Machine-readable software metadata |
| [CITATION.cff](CITATION.cff) | Machine-readable citation |
| [component.md](component.md) | INFINITY Ecosystem component annotation |
| [docs/governance.md](docs/governance.md) | Champion role and decision-making process |
| [docs/release-process.md](docs/release-process.md) | Release, versioning, and Zenodo archival workflow |
| [docs/ethics/](docs/ethics/) | Digital Heritage Ethics Workflow materials |
| [docs/wiki/](docs/wiki/) | Domain wiki: classes, shapes, dataset catalogue, validation reports |
| [docs/index.html](docs/index.html) | Docs site landing page (ontology docs + X-DigCheck history) |
| [docs/ontology/](docs/ontology/) | Generated WIDOCO/WebVOWL ontology documentation (see `scripts/generate_ontology_docs.py`) |
| [docs/dataviz/](docs/dataviz/) | Generated ontology-evolution dashboard ("X-DigCheck history", see `scripts/generate_dataviz.py`) |
| [ap-viewer/](ap-viewer/) | XDC-AP viewer: static page + data generated by `scripts/xdc_ap_viewer.py` from the last iteration |
| [badges/](badges/) | X-DigCheck validation badges, generated by `scripts/make_badges.py` from the latest reports in `iterations/*/validation/` |
| [docs/methods/](docs/methods/) | Reference papers for the SAMOD / eXtreme Design methodology |
| [src/ontology/](src/ontology/) | The OWL ontology (TBox) |
| [tests/](tests/) | SHACL shapes, competency-question SPARQL queries, exemplar instance data |
| [examples/](examples/) | A worked, runnable usage sample |
| [iterations/](iterations/) | SAMOD/XD iteration log — the model's test-driven correction history |

## Credits

Célian Ringwald (University of Bologna) is the Champion of this repository. This component is
part of INFINITY WP5.

This project has received funding from the European Union's Horizon Europe research and
innovation programme under grant agreement N. 101233051.
