# chs:CulturalHeritageSurvey

[← Home](Home.md) · Shape: **`SurveyShape`** · Status: ❌ 15 violations

One RTI photographic survey = one acquisition session. The central activity node:
it ties together the equipment configuration, the observation collection, the
target figure + site, the method, and the photographer role.

> ❓ **Open definition:** *"Can you define me what is a Survey?"* — see
> [Meeting 2026-06-08](Meeting-2026-06-08.md).

## Constraints

| Property | Target | Cardinality | SHACL / notes |
|---|---|---|---|
| `chs:usesEquipmentConfiguration` | [`chs:EquipmentConfiguration`](EquipmentConfiguration.md) | exactly 1 | `sh:qualifiedValueShape` count 1 |
| `chs:hasObservationCollection` | [`chs:ObservationCollection`](ObservationCollection.md) | exactly 1 | `sh:qualifiedValueShape` count 1 |
| `chs:isSurveyOf` | [`arco:ArchaeologicalProperty`](ArchaeologicalProperty.md) | min 2 ("exactly two") | the **figure** (`rm-fig:FXX`) + the **site** (`rm-site:rupe-magna`) → two `sh:qualifiedValueShape` (one for the figure, one `sh:hasValue rm-site:rupe-magna`) |
| `core:hasAgentRole` | [`core:AgentRole`](AgentRole.md) | exactly 1 | role has `roapit:withRole "Photographer"` |
| `chs:usesMethod` | `rm-method:rti` | 1 | added via [Fix B](Validation.md#fix-b--usesmethod-on-survey) |
| `tiapit:startTime` / `tiapit:endTime` | `xsd:date` | 1 each (implied) | ⚠️ used in data, not defined in ontology |
| `chs:hasInterpretation` | `chs:Interpretation` | min 1 | ⏳ no data yet — manual authoring needed |

## URI pattern

`rm-survey:{sessionID}` — e.g. `rm-survey:RTI-09`.

## Validation

❌ 15 violations (60 triples sampled). Causes & fixes:

- `isSurveyOf` < 1 — the pipeline wrote the non-existent `chs:isSurveyOn` →
  **[Fix A](Validation.md#fix-a--issurveyof-property-name)** ✅
- `usesMethod` < 1 → **[Fix B](Validation.md#fix-b--usesmethod-on-survey)** ✅
- `hasInterpretation` < 1 → **[pending](Validation.md#pending--hasinterpretation)** ⏳
- `usesEquipmentConfiguration` / `hasAgentRole` < 1 (RTI-35) — sample artefacts not
  reproduced in the full KG re-run.

See [Validation](Validation.md#culturalheritagesurvey--15-60-triples-sampled).

## Related

- [EquipmentConfiguration](EquipmentConfiguration.md) · [ObservationCollection](ObservationCollection.md)
  · [AgentRole](AgentRole.md) · [ArchaeologicalProperty](ArchaeologicalProperty.md)
  · [Dataset](Dataset.md)
