# Ontology Refactor Checklist

[← Home](Home.md)

Application-profile clean-up plan: stop patching imported standard classes, and
split inference (OWL) from validation (SHACL). Drawn from the refactor notes.

## 1. Own classes instead of patching standard ones

- [ ] Mint local classes in your own namespace: `rm:RTISession`,
  `rm:RTIObservationCollection`, `rm:RTIPhotograph`, `rm:RTIDataset`, etc.
- [ ] Declare each `rdfs:subClassOf` the corresponding external class
  (`dcat:Dataset`, `chs:ObservationCollection`, `a-cd:PhotographicDocumentation`…).
- [ ] Move every restriction onto these local classes.
- [ ] Leave `dcat:Dataset`, `foaf:Person`, and other imported classes untouched
  (no axioms added directly to them).

## 2. Stop re-typing Dublin Core properties

- [ ] Remove the `rdfs:domain` / `rdfs:range` axioms added to `dct:creator`,
  `dct:created`, `dct:isPartOf`, `dct:spatial`.
- [ ] Give each property IRI a single type — do not declare the same IRI as both
  an annotation property and an object/datatype property (`dct:creator`,
  `dct:license`, `dct:created`, `dct:issued`, `dct:identifier`, `dct:format`,
  `schema:identifier`).
- [ ] Fix the resulting `dct:created` conflict (`xsd:date` in the ontology header
  vs. the `xsd:dateTime` range).
- [ ] Run a DL reasoner (HermiT / Pellet / ELK) to confirm the ontology is back in
  **OWL 2 DL**.

## 3. Isolate alignment axioms

- [ ] Move the `arco:ArchaeologicalProperty ⊑ chs:CulturalProperty, chs:FeatureOfInterest`
  bridge into a clearly labelled alignment section or a separate mapping file.
- [ ] Document it as a deliberate, strong commitment — and reconsider whether
  *FeatureOfInterest* should be intrinsic or instance-level.

> This subclass chain lives in `rupemagna-rti-module.ttl`. Several SHACL
> `ClassConstraint` violations are **false positives** because the validator
> doesn't load that module — see [Validation](Validation.md).

## 4. Move validation constraints to SHACL

- [ ] Re-express completeness / cardinality rules (exactly 48 observations, exactly
  2 results, ≥2 distributions, …) as SHACL shapes.
- [ ] Keep OWL only for axioms meant for **inference**, not for data validation.

## 5. Move data out of the schema

- [ ] Replace the `owl:hasValue` restrictions that hard-code `huseyin-erdogan` and
  the CC-BY licence.
- [ ] Assert creator / licence at the **instance level**, or as ontology-header
  metadata where appropriate.

## 6. Final pass

- [ ] Reload the full import closure and check it parses cleanly in your tooling.
- [ ] Validate sample instance data against the new SHACL shapes.

## Related pages

- [Conventions](Conventions.md) (OWL→SHACL mapping) · [Gap Analysis](Gap-Analysis.md)
  · [Validation](Validation.md)
