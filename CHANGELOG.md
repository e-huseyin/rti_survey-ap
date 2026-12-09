# Changelog

All notable changes to **Rupe Magna RTI Ontology** are documented here.

This project follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`), implemented
as Git tags. Each release entry below must be reflected in `component.md` (`release-number`,
`release-date`, `release-link`, `doi`) and, once archived, `CITATION.cff`.

Structure each release as:

```
## [X.Y.Z] - YYYY-MM-DD

One-sentence summary of the release.

### Added
### Changed
### Fixed
### Deprecated
### Removed
```

Reference issues, pull requests, or commits (e.g. `#12`) to help trace the reason for a change.

## [Unreleased]

### Added

- Repository scaffolding aligned with the `infinity-template` (README, governance, ethics
  workflow, CI, machine-readable metadata) layered on top of the existing ontology work.
- `scripts/make_badges.py` (from `X-DigCheck_template`) and `badges/`: README badges generated
  from the latest X-DigCheck SHACL, competency-question and ontology-analysis reports under
  `iterations/*/validation/` (currently iter11).
- `scripts/xdc_ap_viewer.py` and `ap-viewer/` (from `X-DigCheck_template`): the XDC-AP viewer, an
  interactive Graffoo view of the last iteration with its competency questions, SHACL shapes,
  vocabularies and X-DigCheck status. `scripts/pages_publish.sh` publishes it under `/ap-viewer/`
  on the `pages` branch, next to the existing docs site, and the landing page links to it.

### Changed

- Reorganised the repository layout: `ontology/` → `src/ontology/`; `shapes/`, `cq/`, and
  `test_data/` consolidated under `tests/` (`tests/shapes/`, `tests/competency-questions/`,
  `tests/data/`) to separate the model (source) from its validation/test artifacts.

For everything prior to this reorganisation, see the iteration-by-iteration history in
[`iterations/`](iterations/) (structural fixes, the RTI-survey modelet, dataset corrections)
and the Git history.
