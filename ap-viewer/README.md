# XDC-AP viewer

An interactive Graffoo view of the **last iteration** of this project: its ontology (by module when
it is modular, as one diagram when it is not), its competency questions, its SHACL shapes, its
vocabularies, how the data uses them, and the X-DigCheck status of each question and shape.

The page is static (`index.html`, `viewer.css`, `viewer.js`, no dependency, no network call) and
also opens from disk. Its data is generated, always from the highest `iterations/iterN`:

    pip install rdflib
    python scripts/xdc_ap_viewer.py        # writes data.js and data.json
    bash scripts/pages_publish.sh          # optional: publishes this folder on the `pages` branch

`pages_publish.sh` adds a commit to the `pages` branch of the origin remote that replaces its
`ap-viewer/` folder with this one and its landing page with `docs/index.html`; the rest of the
docs site on that branch is kept. Codeberg Pages then serves the viewer at
<https://cringwald.codeberg.page/RupeMagnaOnto/ap-viewer/>. It does not touch the working tree or
the other branches.

## Modular or not

The viewer shows modules when the last iteration has either

- `ontology/modules/modules.json`: `{"modules": [{"id", "title", "description", "terms": [...]}]}`,
  where `terms` are qnames (`ex:Site`) or patterns (`ex:has*`); or
- RDF files under `ontology/modules/`: a term belongs to the file that declares it.

Terms no module claims are grouped under "Not in a module". With neither, the ontology is drawn
as one group and everything about modules is hidden.

## X-DigCheck status

Per question and per shape, read from the last iteration's `validation/` folder:
`xdigcheck_dashboard.json` if present, else the portal's Markdown exports
(`competency-questions-report-*.md`, `shacl-report-*.md`). The four `XDC:` figures are those of
`scripts/make_badges.py`; a figure that comes from an earlier iteration is marked as such.
