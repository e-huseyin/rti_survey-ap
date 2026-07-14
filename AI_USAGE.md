# AI Usage Policy

This policy governs how AI systems may interact with and use the contents of this repository. It
complements the machine-readable [`ai.txt`](ai.txt) file: this document is for human readers,
`ai.txt` is for automated agents/crawlers.

## Disclosure of AI-assisted contributions

Where AI assistance was used to develop or maintain parts of this repository, that should be
disclosed here, e.g.:

> "Claude Code was used to draft the INFINITY-template compliance scaffolding (governance,
> ethics-workflow, CI, and metadata files) and to reorganise the repository layout into
> `src/`/`tests/`/`examples/`. The ontology, SHACL shapes, and domain content predate this and
> were authored by the project team; see the [Git history](../../commits/branch/main) and
> [iterations/](iterations/) for the modelling work itself."

All AI-generated material — text, code, or metadata — requires human review before being
merged or treated as an official release. Refer to the INFINITY Project Handbook's AI citation
policy for how to attribute AI-assisted contributions in publications derived from this work.

## Permitted uses

Whether external AI systems may train on, index, or reuse this repository's contents is declared
machine-readably in [`ai.txt`](ai.txt), and must always be consistent with this repository's
[LICENSE](LICENSE) (CC-BY-4.0): any permitted reuse still requires attribution per the licence
terms.

## Restrictions

- AI-generated output must not be presented as an official release of this component without
  human review and Champion approval (see [docs/release-process.md](docs/release-process.md)).
- AI agents (automated or interactive) must not bypass or auto-complete the
  [Digital Heritage Ethics Workflow](docs/ethics/) or licensing declarations in this repository.
- AI-assisted changes to the ontology, SHACL shapes, or instance data must still go through the
  same review and validation process as any other contribution (see
  [CONTRIBUTING.md](CONTRIBUTING.md), `scripts/validate.sh`).

## Related documents

- [`ai.txt`](ai.txt) — machine-readable version of this policy.
- [docs/release-process.md](docs/release-process.md) — release and archival workflow.
- [docs/ethics/](docs/ethics/) — Digital Heritage Ethics Workflow.
