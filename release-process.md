# Release Process

How this component moves from ongoing development to an official, citable release.

## 1. Planning & notification

The Champion determines release timing. If this component is submitted to the INFINITY
Technical Board, the Champion informs the Board with the target version and deadline.

## 2. Technical review

Before tagging, confirm:

- `./scripts/validate.sh` passes (mandatory Rulebook checks).
- SHACL validation of `tests/data/` against `tests/shapes/` is green (or known deviations are
  documented — see [docs/wiki/Validation.md](wiki/Validation.md)).
- All 8 competency questions in `tests/competency-questions/` return the expected results
  against the current ontology + instance data.
- CHANGELOG.md has an entry for the release, following the format at the top of that file.

## 3. Release creation

1. Tag using Semantic Versioning: `./scripts/release.sh vX.Y.Z` (wraps `validate.sh` + a
   changelog check + `git tag`).
2. Push the tag: `git push origin vX.Y.Z`.
3. Create a release in Codeberg from that tag.

## 4. Archival

1. Download the release archive from Codeberg.
2. Upload it as a new (or new version of an existing) record on Zenodo and complete the Zenodo
   metadata fields.
3. Copy the minted DOI into:
   - [`component.md`](../component.md) (`doi`, `release-link`)
   - [`README.md`](../README.md) (Status table)
   - [`CITATION.cff`](../CITATION.cff) (`doi`, `date-released`)
   - [`codemeta.json`](../codemeta.json) (`identifier`, `datePublished`)

## 5. Ecosystem integration

If this component is part of the INFINITY Ecosystem website, it reflects updates to
`component.md` automatically — no separate publishing step beyond pushing the updated file.

## 6. Ethics

Each release should be accompanied by a current
[Digital Heritage Ethics Declaration](ethics/digital-heritage-ethics-declaration.md). If
submitting to the INFINITY Technical Board, submit the declaration alongside the release.
