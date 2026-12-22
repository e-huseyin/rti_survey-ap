# iter12

- **Type:** graphlet  <!-- graphlet | correction | mapping -->
- **Participants:** Hüseyin Erdoğan
- **Reason:** P5 of the 3DARCHEO workflow report — the field register enters the knowledge graph. For all 40 sessions: the quality tier, the focus mode and the analyst's note, as a CHS-ODP `chs:Interpretation` (typed quality assessment) that supports a `chs:Claim` (typed with the tier); the 16 rejected sessions become surveys too. Ontology 1.8 declares the terms; shapes and CQs follow.
- **KG:** semRTI run 2026-12-21_15-07-55, made with the semRTI commit "P5: the field register in the KG" (on top of d1d7626), 151,200 triples, SHA-1 49809bb20eae…
- **Ontology:** 1.7 → 1.8, additive and backward-compatible (`rupemagna-rti-1_8.ttl`; modules and global file rebuilt; Graffoo diagrams not regenerated, still 1.7).
- **Validation method:** full validation on 22/12/2026 — pyshacl 0.40.2, data graph = KG + 1.8 global ontology, every shape, no sampling; automatic shapes generated with X-DigCheck's `ontology_tools/owl2shacl.py` from the 1.8 global ontology and merged with the manual shapes, as the portal's shapes export (the same steps rebuild iter11's export exactly). Not the portal's sampled method (P8): compare with iter11's shapes run the same way on the same KG.
- **Results:** SHACL 44/61 (iter11 shapes on the same KG: 35/54) — no failing shape comes from P5; CQs 32/33 (27/28), Group H as expected; ontology 77 classes, 100 properties, 0 undeclared classes, 4 undeclared properties (from P4).
