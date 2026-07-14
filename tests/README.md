# Tests

This component publishes an ontology, so its tests follow the
[eXtreme Design](../iterations/plan_1_ontology_cleaning/methodology.md#xd) /
[SAMOD](../iterations/plan_1_ontology_cleaning/methodology.md#samod) definition of a test case:
a motivating scenario exercised by a **model test**, a **data test**, and a **query test**. See
[iterations/](../iterations/) for how each modelet iteration applies this.

## Layout

| Path | Test type | What it checks |
|---|---|---|
| [`competency-questions/`](competency-questions/) | Query test | 8 SPARQL competency questions (`cq1.rq`…`cq8.rq`) that must return the expected results against the ontology + instance data. |
| [`shapes/`](shapes/) | Data test (constraint layer) | The SHACL application profile: `shacl_from_onto/` (shapes generated from constraints stripped out of the OWL model) and `shacl_to_owl/V0/` (the fuller, independently-authored profile). Instance data must validate against these. |
| [`data/`](data/) | Data test (fixtures) | Exemplar ABox instances — the actual campaign KG (`rupe-magna-final.ttl`) and a cropped, hand-annotated working copy (`rupe-magna-final_annotated.ttl`) used to track outstanding `TOCHECK` items. |

The model test itself (OWL 2 DL consistency, reasoner check) is run against
[`../src/ontology/`](../src/ontology/) — see `.forgejo/workflows/ci.yml`.

## Running the tests

```bash
pip install rdflib pyshacl

# Data test: validate instance data against the SHACL application profile
pyshacl -s tests/shapes/shacl_to_owl/V0 -d tests/data/rupe-magna-final_annotated.ttl

# Query test: run a competency question against the ontology + full instance graph
python -c "
from rdflib import Graph
g = Graph()
g.parse('src/ontology/rupemagna-rti-ontology.owl')
g.parse('tests/data/rupe-magna-final.ttl', format='turtle')
print(g.query(open('tests/competency-questions/cq1.rq').read()).serialize(format='txt').decode())
"
```

CI runs the model and data tests automatically on push/PR (see `.forgejo/workflows/ci.yml`), so
broken changes are caught before merge. Query-test results are checked manually per iteration —
see [docs/wiki/Competency-Questions.md](../docs/wiki/Competency-Questions.md) for known
namespace mismatches to reconcile before running the CQs as-is against the KG.

Validation history and open gaps: [docs/wiki/Validation.md](../docs/wiki/Validation.md),
[docs/wiki/Shapes-Overview.md](../docs/wiki/Shapes-Overview.md).
