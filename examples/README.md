# Examples

A minimal, runnable walkthrough of this ontology, using the real exemplar data already checked
into [`tests/data/`](../tests/data/) rather than duplicating it here.

## Example: answering CQ1 ("which surveys were performed on a given feature of interest?")

```bash
pip install rdflib

python - <<'PY'
from rdflib import Graph

g = Graph()
g.parse("src/ontology/rupemagna-rti-ontology.owl")
g.parse("tests/data/rupe-magna-final.ttl", format="turtle")

with open("tests/competency-questions/cq1.rq") as f:
    query = f.read()

for row in g.query(query):
    print(row)
PY
```

Expected output: one row per `chs:CulturalHeritageSurvey` linked to a
`chs:FeatureOfInterest`/cultural property via `chs:isSurveyOf` — one of the 40 RTI acquisition
sessions (`RM-01`…`RM-40`) and the engraved figure or site it documents.

## Other competency questions

Swap `cq1.rq` for any of `cq2.rq`…`cq8.rq` in [`tests/competency-questions/`](../tests/competency-questions/)
to explore method/technique, observations, agent roles, equipment, interpretations, or
acquisition-parameter measurements. See
[docs/wiki/Competency-Questions.md](../docs/wiki/Competency-Questions.md) for what each one
answers and known namespace mismatches to reconcile first.

## Inspecting the model directly

```bash
python -c "from rdflib import Graph; g = Graph(); g.parse('src/ontology/rupemagna-rti-ontology.owl'); print(len(g), 'triples')"
```

For a guided tour of the classes and shapes rather than raw queries, start at
[docs/wiki/Home.md](../docs/wiki/Home.md).
