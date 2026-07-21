# core:AgentRole

[← Home](Home.md) · Shape: **`AgentRoleShape`** · Status: ❌ 1 violation

Reifies the photographer's participation in a survey: the agent
(`rm-agent:huseyin-erdogan`) playing the role "Photographer".

> 🔎 The notes flag the current modelling — `core:hasAgentRole rm-role:RTI-15-photographer`
> — as **"NOT GOOD AT ALL"** and *"to check together"*. See
> [Meeting 2026-06-08](Meeting-2026-06-08.md).

## Constraints

| Property | Value | Cardinality | SHACL |
|---|---|---|---|
| `roapit:isRoleOf` | `rm-agent:huseyin-erdogan` | fixed | `sh:hasValue` (`owl:hasValue` → `sh:hasValue`) |
| `roapit:withRole` | `"Photographer"` | fixed | `sh:hasValue` |

## URI pattern

`rm-role:{sessionID}-photographer` — e.g. `rm-role:RTI-09-photographer`.

## Validation

❌ 1 violation (37 triples): `rm-role:RTI-24-photographer` — `roapit:isRoleOf` is
not in the allowed set `{ rm-agent:huseyin-erdogan }`. **Data fix** required. See
[Validation](Validation.md#agentrole--1-37-triples).

## Related

- [CulturalHeritageSurvey](CulturalHeritageSurvey.md) · `foaf:Person` (one shared
  individual)
