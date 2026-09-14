---
# ============================================================================
# REECO Ecosystem annotation
# ----------------------------------------------------------------------------
# This block is validated by reeco.Validator().asComponent() (`pip install
# reeco`) -- the same schema check the infinity-project/ecosystem site runs
# at build time. See "Notes" below for details.
# ============================================================================
component-id: "rupe-magna-rti-ontology"
type: "Ontology"
name: "Rupe Magna RTI Ontology"
description: "An ontology and SHACL application profile for the semantic documentation of an RTI (Reflectance Transformation Imaging) photographic acquisition campaign on the Rupe Magna rock-art site (Grosio, Valtellina, Italy)."

# Mandatory: at least one licence code from REECO's controlled vocabulary
# (reeco-python/src/reeco/schema/licences.yml). This is NOT SPDX -- see the
# licence note below. This repository's actual SPDX licence is CC-BY-4.0
# (see LICENSE); "CC-BY_v4" is the matching REECO vocabulary code, confirmed
# against reeco.Validator() locally.
licence:
- "CC-BY_v4"

# Mandatory: must be present, even as an empty list. Each relation value is
# resolved by the ecosystem site against another component's `component-id`
# (a bare slug, no org prefix) to build a cross-link; if nothing matches, it
# falls back to a plain hyperlink only when the value starts with "http", or
# inert text otherwise. See infinity-ecosystem's _includes/reeco-value.html.
related-components:
- generated-by:
  - "x-digcheck"
- derived-from:
  - "x-digcheck-template"

work-package:
- "WP5"
pilot:
- "D3ARCHEO"
project: infinity-project
contributors:
- "Célian Ringwald <University of Bologna, celian.ringwald@unibo.it>"

# Recommended: associated publications/deliverables for this component.
bibliography:
- main-publication: "Ringwald, C., Erdogan, H., Presutti, V., Putzolu, C. (2026). X-DigCheck: Co-Evolving Application Profiles and Knowledge Graphs, Demonstrated on the RTI Documentation of Rupe Magna. arXiv:2609.07694 [cs.DB]. https://arxiv.org/abs/2609.07694"

# Optional and validated LIVE over HTTP by reeco.Validator when present. Left
# out entirely until there is a real release: no tag/release/DOI exists yet
# for this repository (see CHANGELOG.md). Add once the first version is
# released and archived on Zenodo (see docs/release-process.md):
# release-date: "YYYY/MM/DD"
# release-number: "vX.Y.Z"
# changelog: "https://codeberg.org/cringwald/RupeMagnaOnto/src/branch/main/CHANGELOG.md"
# release-link: "{{RELEASE_LINK}}"
# doi: "{{DOI}}"
# image: "{{IMAGE_URL}}"
# logo: "{{LOGO_URL}}"
# demo: "{{DEMO_URL}}"

# ============================================================================
# INFINITY Rulebook extensions
# (https://codeberg.org/infinity-project/rulebook)
# ----------------------------------------------------------------------------
# Not part of the REECO schema -- ignored by reeco.Validator, but kept here
# because the rulebook's own YAML header example includes them.
# ============================================================================
copyright: "Copyright (c) 2026 Célian Ringwald and contributors"
credits: "This project has received funding from the European Union's Horizon Europe research and innovation programme under grant agreement N. 101233051"
---

# Rupe Magna RTI Ontology

This file exposes the ecosystem annotations for this component, following the same REECO
front-matter convention used by the INFINITY Ecosystem website (built on REECO/Jekyll). Keep the
YAML header both REECO-valid and up to date at every release.

## Notes for editing this file

- **`type`** must be one of REECO's component subtypes (`Ontology` is one of the schema's main
  categories alongside `Data`, `Application`, `Software`, `Report`, `Dataset`, `KnowledgeGraph`).
- **`licence`** must be a code from REECO's own vocabulary
  (`reeco-python/src/reeco/schema/licences.yml`), **not an SPDX identifier or a URL**. This
  repository's actual licence is CC-BY-4.0 (see [LICENSE](LICENSE)); the matching REECO code is
  `CC-BY_v4` (`_position: 64` in the vocabulary file) — re-check it against the live vocabulary if
  the licence ever changes.
- **`related-components`** must be present (an empty list is valid).
- This repository is part of INFINITY **WP5**, pilot **D3ARCHEO**.
- Validate locally before pushing: `pip install reeco && python -c "import frontmatter, reeco, sys; a,_ = frontmatter.parse(open('component.md').read()); v = reeco.Validator(); r = (v.asComponent(a) if 'component-id' in a else v.asContainer(a)); print(r)"`
- Component types: https://github.com/reeco-framework/reeco-annotation-schema/blob/main/schema/README.md

---
