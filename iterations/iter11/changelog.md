# Changelog — Knowledge graph update: iter10_1 → iter11

Comparing `iterations/iter10_1` (KG 21/07/2026) against `iterations/iter11`
(KG 22/07/2026). Ontology (1.7), SHACL shapes and CQs are unchanged; only the
instance data changed. Both iterations were validated with the same method.

## 1. Knowledge graph

- 147,715 → 146,566 triples.
- `crmdig:D2_Digitization_Process`: 1,161 → 24 instances (the observations are no
  longer typed as digitization processes; only the 24 surveys are).
- Agent roles: `acore:AgentRole` and `acore:hasAgent` 24 → 48;
  `acore:hasAgentRole` 24 → 72 (roles now also attached to processing activities).

## 2. Competency questions (26/28 → 26/28)

- CQ-C1 (agent and role per activity): 24 → 72 results.
- CQ-chsodp7 (post-processed outputs): 1,005 → 72 results (the spurious D2 typing
  is gone).
- Still empty: CQ-C2 and CQ-chsodp6 (same as iter10_1).

## 3. SHACL (32/54 → 30/54, sampled)

- ObservationCollection (manual): fail → pass.
- CulturalHeritageProject (manual + 2 automatic): pass → fail, 1 violation each
  ("must have at least one chs:CulturalHeritageSurvey"); possibly a sampling effect,
  to be checked in iter12.

## 4. Ontology analysis

Unchanged: 75 classes, 92 properties, 0 undeclared terms.
