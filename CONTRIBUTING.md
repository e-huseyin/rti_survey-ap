# Contributing to Rupe Magna RTI Ontology

Thank you for your interest in contributing. This repository follows the
[Technical Rulebook for INFINITY Developers](https://codeberg.org/infinity-project/rulebook)
v1.0. Please read this file before opening an issue or pull request.

## Who can contribute

Contributors are welcome, provided they:

- are permitted to do so by the Champion of this repository (see [MAINTAINERS.md](MAINTAINERS.md)),
- accept the Contributor Licence Agreement below,
- follow the [Code of Conduct](CODE_OF_CONDUCT.md),
- comply with the [Technical Rulebook](https://codeberg.org/infinity-project/rulebook).

Contributors must use a verified developer identity to ensure accountability. The Champion has
final discretion over external contributions.

## Contributor Licence Agreement (CLA)

By submitting a contribution to this repository, you agree to the following:

> All contributors grant the project a perpetual, worldwide, non-exclusive, royalty-free licence
> to use, reproduce, modify, and distribute their contributions as part of this component.

## Git workflow

We follow [GitHub Flow](https://githubflow.github.io/): the `main` branch is always
deployable, feature work happens on short-lived branches, and changes land via pull request.

- Use branches to manage different versions of the ontology, not different sub-systems. If a
  sub-system deserves independent versioning, it belongs in its own repository (see naming
  conventions in [docs/governance.md](docs/governance.md)).
- Keep pull requests focused and reviewable — one modelet/iteration per PR where practical (see
  [iterations/](iterations/) for the current SAMOD/XD iteration roadmap).
- Ensure CI passes before requesting a merge.

## Commit messages

- Commit messages are **mandatory** and must reference at least one Issue.
- Commits SHOULD follow [Conventional Commits](https://github.com/angular/angular/blob/22b96b9/CONTRIBUTING.md#-commit-message-guidelines)
  (`type(scope): description`) to enable automated changelog generation, semantic versioning, and
  AI-assisted analysis.
- Optional local tooling to help with both: `git config commit.template .gitmessage` pre-fills the
  editor with the expected format; `git config core.hooksPath .githooks` enables a `commit-msg`
  hook that warns (non-blocking) when a commit doesn't match.

## Discussion and decisions

- All discussion relevant to this component's development must be recorded in this repository's
  Issues, even if it started elsewhere (a meeting, chat, etc.). **If it isn't recorded here, it
  never happened.**
- Actions that would impact the ontology's development must be logged as an Issue, motivated by
  whoever calls for the action, with enough time for participants to discuss before a decision is
  taken.
- Decisions may be based on a vote of registered contributors to this repository, but the
  Champion always has the last word.
- An agreed change must name a responsible person and, ideally, a delivery deadline;
  implementation can continue in the same issue where the decision was made.

## Progress reporting

Issue #1 in this repository is reserved for periodic progress updates, using the **3P** format:

- **Progress** — concrete work done since the last update.
- **Problems** — anything slowing or blocking progress.
- **Perspectives** — expected progress going forward, including plans to address problems.

Detailed, task-specific issues should be opened separately and linked from the progress issue
when relevant.

## Modelling quality expectations

- Follow the model-development method already adopted here: [SAMOD](docs/methods/samod-1.pdf) +
  eXtreme Design (see [iterations/plan_1_ontology_cleaning/methodology.md](iterations/plan_1_ontology_cleaning/methodology.md)).
- Every change to the ontology (`src/ontology/`) should be justified by a motivating scenario,
  exercised by exemplar data (`tests/data/`), checked by at least one competency-question SPARQL
  query (`tests/competency-questions/`), and validated against the SHACL application profile
  (`tests/shapes/`) before it is merged.
- Document new classes/properties/shapes as a page in [docs/wiki/](docs/wiki/), following the
  existing per-term page convention.
- Ensure CI (SHACL validation, rulebook compliance) passes before merging.

## Before opening a pull request

Run:

```bash
./scripts/validate.sh
```

This checks the repository against the mandatory Rulebook requirements (files present, YAML
metadata valid, tests present, etc.).
