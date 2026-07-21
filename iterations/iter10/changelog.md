# Changelog — Ontology Design Evolution: iter2 → iter3 (v1.4)

Comparing `iterations/iter2/rupemagna-rti-ontology.owl` (v1.0/1.01, OWL/XML) against
`iterations/iter3/rupemagna-rti-1.4.ttl` (v1.4, Turtle). This tracks conceptual/design
changes only — SHACL shape edits and instance-data changes are out of scope.

## 1. Architecture

- **Serialization**: OWL/XML → Turtle.
- **Self-contained profile**: iter2 pulled in CHS-ODP, ArCo, DCAT, DCT, FOAF, GeoWGS84,
  MUAPIT, ROAPIT, TIAPIT via `owl:imports`. v1.4 drops all imports and inlines every term
  it profiles instead, so the file is self-contained and every `rdfs:domain`/`rdfs:range`
  is explicitly documented as profile-scoped rather than a global re-axiomatization of the
  source vocabularies.
- **Namespace consolidation**: the scattered `rm:` / `rm-project:` / `rm-fig:` / `rm-site:` /
  `rm-agent:` / `rm-photo:` / `rm-survey:` / `rm-econf:` / `rm-obs:` / `rm-role:` / `rm-meas:` /
  `rm-mtype:` / `rm-unit:` / `rm-data:` / `rm-series:` / `rm-dist:` / `rm-equip:` prefix
  families are gathered into one namespace, `rpm-rti:` (`https://w3id.org/rupemagna-rti/ontology#`),
  distinguished only by fragment. Ontology IRI moves from
  `https://w3id.org/rupemagna/ontology/rti` to `https://w3id.org/rupemagna-rti/ontology#rti`.
- **Restriction-free TBox**: iter2 was already mid-migration (per its own inline
  "ITERATION N" comments) of `owl:qualifiedCardinality` / `owl:hasValue` restrictions out to
  SHACL. v1.4 completes this: the TBox contains only subsumption and subproperty axioms
  (plus one property-chain axiom, see §4) — all cardinality, fixed-value and datatype
  constraints live in the companion SHACL file.

## 2. CIDOC-CRM alignment (new)

The single biggest conceptual addition. iter2 had **no CRM mapping** at all — it was pure
CHS-ODP/ArCo/DCAT. v1.4 adds a subsumption+subproperty-only alignment layer against CRM
core, CRMsci, and CRMdig, so nearly every class now has an explicit CRM/CRMdig superclass:
`E7_Activity`, `E22_Human-Made_Object`, `E24_Physical_Human-Made_Thing`,
`E25_Human-Made_Feature`, `E27_Site`, `E29_Design_or_Procedure`, `E36_Visual_Item`,
`E52_Time-Span`, `E54_Dimension`, `E55_Type`, `E58_Measurement_Unit`, `S4_Observation`,
`S6_Data_Evaluation`, `S15_Observable_Entity`, `D1_Digital_Object`, `D2_Digitization_Process`,
`D3_Formal_Derivation`, `D8_Digital_Device`, `D9_Data_Object`, `D10_Software_Execution`,
`D14_Software`, `PC14_carried_out_by`. This is explicitly framed as CHAD-AP alignment.

## 3. Process module (new): acquisition → processing → review pipeline

iter2 modeled a session as a flat survey → observations → results structure with no
notion of downstream processing. v1.4 adds a whole activity/data-object chain:

- **Activities**: `rpm-rti:RTISurvey` (⊑ `chs:CulturalHeritageSurvey`, `crmdig:D2_Digitization_Process`)
  is the Stage-1 acquisition. Two/three `crmdig:D10_Software_Execution` stages follow:
  `rpm-rti:RAWDevelopment` (RAW→JPEG development), `rpm-rti:RTIFitting` (per-pixel
  reflectance fitting → RTI model), `rpm-rti:RTIExport` (export to PTM/HSH).
- **Digital objects** (all ⊑ `crmdig:D9_Data_Object`): `rpm-rti:RawCaptureSet` (= the
  `chs:ObservationCollection`, the 48-image RAW set), `rpm-rti:DevelopedImageSet` (JPEG
  stack), `rpm-rti:RTIModel` (relightable PTM/HSH model), plus `rpm-rti:RTIRendering`
  (a rendered snapshot, explicitly distinguished from the model it's rendered from).
- **Chain properties**: `crmdig:L1_digitized`, `L10_had_input`, `L11_had_output`,
  `L11i_was_output_of`, `L23_used_software_or_firmware`, `crm:P16_used_specific_object`,
  `P32_used_general_technique`, `P14_carried_out_by`, `P4_has_time-span`, `P2_has_type`.
- **Inferred derivation**: `rpm-rti:derivedFrom` is now defined via
  `owl:propertyChainAxiom (L11i_was_output_of, L10_had_input)`, replacing an earlier
  (incorrect, per the file's own note) v1.1 axiom that aliased it directly to
  `L10_had_input`. A reasoner can now derive `RTIModel derivedFrom DevelopedImageSet
  derivedFrom RawCaptureSet` automatically.
- **Dual method typing**: `chs:Method`/`rpm-rti:RTIMethod` (the E29 procedure, via
  `chs:useMethod`) is now complemented by a parallel E55 technique individual,
  `rpm-rti:tech-rti` (new class `rpm-rti:Technique`), linked via `P32_used_general_technique`
  — matching the CHAD-AP pattern of typing an activity both procedurally and as a technique.

## 4. Observation/Result semantics changed

- iter2: one `Observation` (a single exposure) directly yields **two** `chs:Result`s — a
  processed JPEG export and a RAF raw file — as parallel, equally-primary outputs.
- v1.4: an `Observation` yields **only one** Result, the RAF raw capture. The JPEG is
  now modeled as a downstream derivative produced by the `rpm-rti:RAWDevelopment`
  activity, not a sibling result of the exposure. This is a more accurate model of the
  actual capture→processing workflow.
- `chs:hasResult` domain/range were broadened accordingly: domain is now
  `Observation ⊔ ObservationCollection`, range is `Result ⊔ dcat:Dataset` (so the
  ObservationCollection can also yield the session-level `dcat:Dataset`).

## 5. Equipment/Software split (new)

iter2 only had `chs:Hardware`. v1.4 introduces a generic `chs:Equipment`
(⊑ `crm:E22_Human-Made_Object`) with two subclasses: `chs:Hardware` (⊑
`crmdig:D8_Digital_Device`, unchanged — dome + camera) and a new `chs:Software`
(⊑ `crmdig:D14_Software`) for processing tools (Darktable, RelightLab, RTIBuilder).
`chs:usesEquipment`'s range is broadened from `Hardware` to `Equipment` so an
`EquipmentConfiguration` can reference both.

`chs:EquipmentConfiguration` is also reclassified: it is now itself
`rdfs:subClassOf add:MeasurementCollection`, so it directly groups the 4 exposure
measurements via `add:hasMeasurement` rather than needing a separate
`hasMeasurementCollection` link to an external MeasurementCollection instance (removes a
level of indirection present in iter2). `add:hasMeasurementCollection`'s domain is
narrowed to `acd:PhotographicDocumentation` only as a result.

## 6. Measurement model

- CRM-aligned: `muapit:MeasurementUnit` ⊑ `crm:E58_Measurement_Unit`,
  `add:MeasurementType` ⊑ `crm:E55_Type`, `add:Measurement` ⊑ `crm:E54_Dimension`; the
  measurement properties (`hasMeasurement`, `measurementType`, `hasMeasurementUnit`,
  `value`) are now `rdfs:subPropertyOf` the corresponding CRM dimension properties
  (`P43_has_dimension`, `P2_has_type`, `P91_has_unit`, `P90_has_value`). None of this
  existed in iter2.
- **3 new measurement types** for PTM/RTI output file header metadata:
  `rpm-rti:mtype-ptm-crop-origin`, `mtype-ptm-nplanes`, `mtype-ptm-open` — bringing the
  total from 7 (EXIF/file-level only) to 10.

## 7. Agent/Role modeling reified

- iter2: `core:hasAgentRole` (Survey → AgentRole), `roapit:isRoleOf` (AgentRole →
  Person), `roapit:withRole` as a **datatype** property holding the literal string
  `"Photographer"`.
- v1.4: `acore:AgentRole` ⊑ `crm:PC14_carried_out_by` (a proper reified CRM property
  class). `acore:hasAgentRole`'s domain is broadened from the survey alone to
  `crm:E7_Activity`, so acquisition and processing executions can each carry their own
  role. `roapit:isRoleOf` is replaced by `acore:hasAgent` (AgentRole → Person), and
  `roapit:withRole` becomes an **object** property pointing at a new `roapit:Role` class
  (⊑ `crm:E55_Type`) with typed individuals — new subclasses `rpm-rti:PhotographerRole`
  and `rpm-rti:AnalystRole` replace the bare string literal.

## 8. Metadata properties: annotation-only, to restore OWL 2 DL

iter2 still declared several Dublin Core terms as `owl:ObjectProperty` (`dct:creator`,
`dct:license`, `dct:rights`, `dct:spatial`) or `owl:DatatypeProperty` (`dct:created`,
`dct:issued`, `dct:identifier`, `dct:format`) with profile-specific domain/range. v1.4
declares all of these as plain `owl:AnnotationProperty` with no domain/range, to avoid
re-typing/re-axiomatizing imported DC properties (annotation/object/datatype punning).
`dct:isPartOf` is the one exception — kept as an object property
(`acd:PhotographicDocumentation → dcat:Distribution`) because it carries real profile
semantics. `dct:spatial` (Dataset → ArchaeologicalProperty) is dropped entirely.

`dct:hasPart` is added (`dcat:Dataset → rpm-rti:RawCaptureSet`), explicitly replacing a
former `acd:PhotographicRecording` node that duplicated the raw-capture-set concept.

## 9. New RTI/CRM domain classes

- `rpm-rti:RockArtSite` (⊑ `crm:E27_Site`) and `rpm-rti:RockArtFigure`
  (⊑ `crm:E25_Human-Made_Feature`) give the site and its figures dedicated, CRM-typed
  classes; iter2 only had them as informally-commented `arco:ArchaeologicalProperty`
  instances.
- `rpm-rti:RTIProcessing` (⊑ `crmdig:D3_Formal_Derivation`) added as a general
  derivation-activity type.
- `rpm-rti:usedDevice`, `usedSoftware`, `depicts` added as convenience subproperties of
  `crmdig:L12_happened_on_device`, `crmdig:L23_used_software_or_firmware`, and
  `crm:P138_represents` respectively.

## 10. Added, then removed: dataset quality-grading subsystem

An intermediate version (v1.2/1.3, also present in this directory) added a
`crm:E13_Attribute_Assignment`-based dataset quality-review design — a reviewer agent
role, grading of datasets, an `rpm-rti:QualityAssessment`/`Grade`/`AssessmentCriterion`
cluster. v1.4's header explicitly notes **"v1.4 removes the dataset revision/quality
grading design"**, and none of these classes appear in the final 1.4 file. (They still
show up as leftover "unused classes" in `ontology-analysis-2026-07-15.md`, which was run
against an older ontology/KG snapshot.)

## 11. Optional, commented-out extension (new, forward-looking)

v1.4 adds a commented-out stratigraphy/superimposition sketch —
`rpm-rti:RockArtFigure ⊑ crmarch:A8_Stratigraphic_Unit` plus `overlies`/`isLaterThan`
subproperties of `crmarch:AP11_has_physical_relation_to` /
`AP13_has_stratigraphic_relation_to` — flagged as non-conformant pending
[CRM-SIG issue 409]. Not present in iter2 in any form.
