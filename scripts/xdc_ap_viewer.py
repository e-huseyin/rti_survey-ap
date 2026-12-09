#!/usr/bin/env python3
"""Generate the data of the XDC-AP viewer: a dynamic Graffoo view of the last iteration.

    python scripts/xdc_ap_viewer.py [--root .] [--out ap-viewer] [--repo-url URL] [--branch main]

Always built on the last iteration: the highest iterations/iterN (or iterN_M) folder. The viewer
itself is the static page ap-viewer/index.html (+ viewer.css, viewer.js, no dependency, no network
call); this script only writes what the page reads:

  ap-viewer/data.js     window.AP_DATA = {...}   (loaded by index.html, also works from file://)
  ap-viewer/data.json   the same object, for reuse

Reads, in the last iteration (the X-DigCheck project-template contract):
  ontology/<name>.ttl        terms, labels, definitions, axioms (the file(s) directly in ontology/)
  ontology/modules/          optional: what makes the profile modular (see below)
  cq/**/*.rq                 the competency questions: which terms each query uses
  rdf_data/**                how the data uses the profile (counts, one "dataset" per file)
  shapes/**                  the SHACL node shapes: targets, constraints, messages
  validation/**              the X-DigCheck reports: status of each CQ and each shape

Modular or not. The profile is shown by module when the iteration has either
  * ontology/modules/modules.json   {"modules": [{"id", "title", "description", "terms": [...]}]}
                                    terms are qnames, "*" patterns allowed (exact names win);
  * or RDF files under ontology/modules/: a term belongs to the file that declares it (the one
    with the most triples about it if several do, then the smallest one); owl:imports shells
    claim nothing and vanish.
Terms no module claims go to a "Not in a module" group. Without either, the profile is not
modular: one flat diagram, and the page hides everything that is about modules.

X-DigCheck status (the "XDC" figures). Per CQ and per shape, from the last iteration's
validation/xdigcheck_dashboard.json if present, else from the portal's Markdown exports
(competency-questions-report-*.md, shacl-report-*.md). The four header figures are those of
scripts/make_badges.py; when they come from an older iteration the page says so.

What is drawn (Graffoo notation): classes = yellow boxes, individuals = pink, object properties =
blue arrows, data properties = green, subClassOf = black hollow arrow. An arrow class -> property
-> class is drawn where the data uses it (with counts per dataset), plus the declared domain /
range pairs. A resource with several types is anchored, for a given property, on: the declared
domain (or range) if it has it, else its type in the property's module, else its most specific
and most used type.

Needs rdflib (pip install rdflib).
"""
from __future__ import annotations

import argparse
import collections
import datetime
import fnmatch
import json
import logging
import re
import subprocess
import sys
import textwrap
from pathlib import Path

try:
    from rdflib import BNode, Graph, Literal, Namespace, URIRef
    from rdflib.collection import Collection
    from rdflib.namespace import DC, DCTERMS, OWL, RDF, RDFS, SKOS, XSD
except ImportError:
    sys.exit("rdflib is missing: pip install rdflib")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_badges  # noqa: E402 -- the report discovery and the header figures

logging.getLogger("rdflib").setLevel(logging.ERROR)  # literals rdflib cannot cast (year -700) are kept as is
SH = Namespace("http://www.w3.org/ns/shacl#")
MAX_VALUES = 30      # values kept per concept scheme of a dataset (the most used ones)
MAX_UNDECLARED = 40  # undeclared KG classes / properties listed (the most used ones)
RDF_FORMATS = {".ttl": "turtle", ".n3": "n3", ".nt": "nt", ".rdf": "xml", ".owl": "xml",
               ".xml": "xml", ".jsonld": "json-ld"}
META_NS = (str(RDF), str(RDFS), str(OWL), str(XSD), str(SH))
OTHER = "other"
PREFIX_RE = re.compile(r"^\s*PREFIX\s+([A-Za-z0-9_-]*):\s*<([^>]+)>", re.I | re.M)
QNAME_RE = re.compile(r"(?<![A-Za-z0-9_<:/#-])([A-Za-z][A-Za-z0-9_-]*)?:([A-Za-z_][A-Za-z0-9_.-]*)")


# ── Files ────────────────────────────────────────────────────────────────

def rdf_files(folder: Path, recursive: bool) -> list[Path]:
    if not folder.is_dir():
        return []
    files = folder.rglob("*") if recursive else folder.glob("*")
    return sorted(f for f in files if f.is_file() and f.suffix.lower() in RDF_FORMATS
                  and not f.name.lower().startswith("catalog"))


def load(path: Path) -> Graph | None:
    """Parse an RDF file, trying the format of its extension first; None (with a note) if none fits."""
    first = RDF_FORMATS[path.suffix.lower()]
    for fmt in dict.fromkeys([first, "turtle", "xml"]):
        try:
            return Graph().parse(path, format=fmt)
        except Exception:  # noqa: BLE001 -- any parser error: try the next format
            continue
    print(f"  ! {path.name}: not readable as RDF, skipped")
    return None


def natural(name: str) -> list:
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", name)]


def last_iteration(root: Path) -> Path:
    its = make_badges.iteration_dirs(root)
    if not its:
        sys.exit(f"no iterations/iterN folder in {root}")
    return max(its, key=lambda kd: kd[0])[1]


def repo_url(root: Path) -> str:
    try:
        url = subprocess.run(["git", "-C", str(root), "remote", "get-url", "origin"], capture_output=True,
                             text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""
    url = re.sub(r"^git@([^:]+):", r"https://\1/", url)
    return re.sub(r"\.git$", "", url) if url.startswith("http") else ""


# ── Ontology ─────────────────────────────────────────────────────────────

def qname(g: Graph, term) -> str:
    try:
        return g.namespace_manager.qname(term)
    except Exception:  # noqa: BLE001 -- an IRI no prefix covers
        return str(term)


def text_of(g: Graph, s, *preds) -> str:
    for p in preds:
        values = sorted(g.objects(s, p), key=lambda o: (getattr(o, "language", None) not in (None, "en"), str(o)))
        if values:
            return " ".join(str(values[0]).split())
    return ""


def kind_of(g: Graph, term) -> str:
    types = set(g.objects(term, RDF.type))
    if OWL.Class in types or RDFS.Class in types:
        return "class"
    if OWL.ObjectProperty in types:
        return "object"
    if OWL.DatatypeProperty in types:
        return "data"
    if OWL.AnnotationProperty in types:
        return "annotation"
    if RDF.Property in types:
        return "property"
    return "individual"


def read_ontology(it: Path) -> tuple[Graph, list[Path]]:
    """The ontology of the iteration: the RDF file(s) directly in ontology/ (the template wants
    exactly one), else everything under ontology/modules/."""
    folder = it / "ontology"
    files = rdf_files(folder, recursive=False) or rdf_files(folder / "modules", recursive=True)
    onto, used, headed = Graph(), [], []
    for f in files:
        g = load(f)
        if g is None:
            continue
        used.append(f)
        if (None, RDF.type, OWL.Ontology) in g:
            headed.append(f)
        for prefix, ns in g.namespaces():
            onto.bind(prefix, ns, override=False)
        onto += g
    if not used:
        sys.exit(f"{folder}: no readable ontology file")
    if len(used) > 1:
        print(f"  ! {len(used)} ontology files merged: {', '.join(f.name for f in used)}")
    used.sort(key=lambda f: f not in headed)  # the file that carries the owl:Ontology header first
    return onto, used


def plan_modules(it: Path, onto: Graph, terms: list, meta: dict) -> tuple[list, dict, bool]:
    """The modules of the profile and term -> module id. Returns (modules, owner, modular)."""
    mod_dir = it / "ontology" / "modules"
    rel = lambda f: f.relative_to(it).as_posix()  # noqa: E731
    modules, owner = [], {}

    plan_file = mod_dir / "modules.json"
    if plan_file.is_file():
        plan = json.loads(plan_file.read_text(encoding="utf-8"))["modules"]
        twice = []
        for term in terms:
            q = qname(onto, term)
            exact = [m["id"] for m in plan if q in m.get("terms", ())]
            globbed = [m["id"] for m in plan
                       if any("*" in p and fnmatch.fnmatchcase(q, p) for p in m.get("terms", ()))]
            hits = exact or globbed
            if hits:
                owner[term] = hits[0]
                if len(hits) > 1:
                    twice.append(q)
        if twice:
            print(f"  ! {len(twice)} terms claimed by several modules (first one kept): {', '.join(twice[:6])}")
        for m in plan:
            file = next(iter(sorted(mod_dir.rglob(f"{m['id']}.*"))), plan_file)
            modules.append({"id": m["id"], "title": m.get("title") or m["id"],
                            "description": m.get("description", ""), "file": rel(file)})
    else:
        claims = collections.defaultdict(dict)  # term -> {module index: triples about it}
        files = []
        for f in rdf_files(mod_dir, recursive=True):
            g = load(f)
            if g is None:
                continue
            node = next((s for s in g.subjects(RDF.type, OWL.Ontology) if isinstance(s, URIRef)), None)
            files.append({"file": rel(f), "stem": f.stem,
                          "title": (text_of(g, node, DCTERMS.title, RDFS.label, DC.title) if node else "") or f.stem,
                          "description": text_of(g, node, DCTERMS.description, RDFS.comment) if node else ""})
            for term in terms:
                if (term, RDF.type, None) in g:
                    claims[term][len(files) - 1] = len(list(g.predicate_objects(term)))
        size = collections.Counter(i for by in claims.values() for i in by)  # terms each file declares
        for term, by in claims.items():  # most triples about it; if several, the smallest (most specific) file
            owner[term] = max(by, key=lambda i: (by[i], -size[i], -i))
        kept = sorted(set(owner.values()))
        stems = collections.Counter(files[i]["stem"] for i in kept)
        ids = {i: files[i]["stem"] if stems[files[i]["stem"]] == 1 else files[i]["file"] for i in kept}
        owner = {t: ids[i] for t, i in owner.items()}
        modules = [{"id": ids[i], "title": files[i]["title"], "description": files[i]["description"],
                    "file": files[i]["file"]} for i in kept]

    if not modules:  # not modular: one flat group, which the page does not show as a module
        owner = dict.fromkeys(terms, "ontology")
        return [{"id": "ontology", "title": meta["title"], "description": meta["description"],
                 "file": meta["ontology_file"]}], owner, False
    if any(t not in owner for t in terms):
        modules.append({"id": OTHER, "title": "Not in a module",
                        "description": "Terms of the ontology that no module claims.",
                        "file": meta["ontology_file"]})
        for t in terms:
            owner.setdefault(t, OTHER)
    return modules, owner, True


def closure(g: Graph, pred) -> dict:
    """term -> itself and everything it is (transitively) a `pred` of."""
    up = collections.defaultdict(set)
    for s, o in g.subject_objects(pred):
        if isinstance(s, URIRef) and isinstance(o, URIRef):
            up[s].add(o)
    out = {}

    def walk(t, seen):
        for parent in up.get(t, ()):
            if parent not in seen:
                seen.add(parent)
                walk(parent, seen)
        return seen

    for t in set(up) | {o for os_ in up.values() for o in os_}:
        out[t] = walk(t, {t})
    return out


# ── Data usage ───────────────────────────────────────────────────────────

class Usage:
    """How the instance data uses the profile, per dataset."""

    def __init__(self, onto: Graph, owner: dict, kinds: dict):
        self.onto, self.owner, self.kinds = onto, owner, kinds
        self.supers = closure(onto, RDFS.subClassOf)
        self.domain = {p: set(onto.objects(p, RDFS.domain)) for p in onto.subjects(RDFS.domain, None)}
        self.range = {p: set(onto.objects(p, RDFS.range)) for p in onto.subjects(RDFS.range, None)}
        self.edges = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
        self.dataprops = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
        self.term_count = collections.defaultdict(collections.Counter)  # term -> {slug: n}
        self.cotypes = collections.defaultdict(collections.Counter)
        self.used_classes, self.used_props = set(), set()
        self.triples = {}
        self.schemes = {}  # slug -> {scheme IRI: {"label", "origin", "values": [(label, uses)]}}

    def add(self, slug: str, data: Graph) -> None:
        self.triples[slug] = len(data)
        types = collections.defaultdict(set)
        for s, o in data.subject_objects(RDF.type):
            if isinstance(o, URIRef):
                types[s].add(o)
        freq = collections.Counter(t for ts in types.values() for t in ts)
        for t, n in freq.items():
            self.term_count[t][slug] += n
            self.used_classes.add(t)
        both = collections.Counter()
        for ts in types.values():
            for a in ts:
                for b in ts:
                    if a != b:
                        self.cotypes[a][b] += 1
                        both[(a, b)] += 1
        memo = {}

        def generic(t, cands):
            """t is a declared superclass of another candidate, or a type of another module that
            every instance of another candidate also has."""
            for u in cands:
                if u == t:
                    continue
                if t in self.supers.get(u, ()):
                    return True
                if (self.owner.get(t) != self.owner.get(u) and both[(u, t)] == freq[u] and freq[t] > freq[u]):
                    return True
            return False

        def anchor(resource, p, declared):
            ts = types.get(resource)
            if not ts:
                return None
            key = (frozenset(ts), p, id(declared))
            if key not in memo:
                cands = set(ts)
                wanted = declared.get(p, ())
                hit = {t for t in cands if self.supers.get(t, {t}) & set(wanted)}
                if hit:
                    cands = hit
                else:
                    same = {t for t in cands if self.owner.get(t) and self.owner.get(t) == self.owner.get(p)}
                    cands = same or cands
                specific = {t for t in cands if not generic(t, cands)}
                memo[key] = max(specific or cands, key=lambda t: (freq[t], str(t)))
            return memo[key]

        concepts = set(data.subjects(SKOS.inScheme, None))
        used = collections.Counter()  # concept -> triples that point to it from outside the schemes
        for s, p, o in data:
            if p == RDF.type:
                continue
            if o in concepts and s not in concepts:
                used[o] += 1
            self.term_count[p][slug] += 1
            self.used_props.add(p)
            source = anchor(s, p, self.domain)
            if source is None:
                continue
            if isinstance(o, Literal):
                dt = o.datatype or (RDF.langString if o.language else XSD.string)
                self.dataprops[(source, p, dt)][slug][0] += 1
            elif self.kinds.get(o) == "individual":
                self.edges[(source, o)][p][slug] += 1
            else:
                target = None if isinstance(o, BNode) and o not in types else anchor(o, p, self.range)
                if target is not None:
                    self.edges[(source, target)][p][slug] += 1
                else:
                    self.dataprops[(source, p, "IRI")][slug][0] += 1

        schemes = {}
        for c, scheme in data.subject_objects(SKOS.inScheme):
            if not isinstance(scheme, URIRef):
                continue
            info = schemes.get(str(scheme))
            if info is None:
                info = schemes[str(scheme)] = {
                    "label": text_of(data, scheme, SKOS.prefLabel) or str(scheme).rstrip("/").rsplit("/", 1)[-1],
                    "origin": next((o for o in data.objects(scheme, DCTERMS.type) if isinstance(o, URIRef)), None),
                    "values": []}
            info["values"].append((text_of(data, c, SKOS.prefLabel) or str(c).rstrip("/").rsplit("/", 1)[-1], used[c]))
        self.schemes[slug] = schemes

    def undeclared(self, q) -> dict:
        """Classes and properties the data uses but the ontology does not declare."""
        def rows(found):
            out = [(q(t), sum(self.term_count[t].values())) for t in found
                   if t not in self.owner and not str(t).startswith(META_NS)]
            out.sort(key=lambda r: (-r[1], r[0]))
            return {"n": len(out), "top": [list(r) for r in out[:MAX_UNDECLARED]]}
        return {"classes": rows(self.used_classes), "props": rows(self.used_props)}


# ── Competency questions ─────────────────────────────────────────────────

def cq_terms(text: str, known: set) -> list:
    body = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))
    prefixes = dict(PREFIX_RE.findall(body))
    rest = PREFIX_RE.sub("", body)
    used = {prefixes[pfx or ""] + local for pfx, local in QNAME_RE.findall(rest) if (pfx or "") in prefixes}
    used |= set(re.findall(r"<([^<>\s]+)>", rest))
    return sorted(u for u in used if u in known)


def query_body(text: str) -> str:
    lines = [ln for ln in text.splitlines() if not re.match(r"\s*PREFIX\s", ln, re.I)]
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#")):
        lines.pop(0)
    return "\n".join(lines).strip()


def read_cqs(it: Path, known: dict, owner_of: dict, module_order: list) -> list:
    """One entry per cq/**/*.rq; the question is the first comment line ("# CQ1 -- Title")."""
    cqs, seen = [], set()
    files = sorted((it / "cq").rglob("*.rq"), key=lambda f: (len(f.relative_to(it).parts), natural(f.name)))
    for f in files:
        text = f.read_text(encoding="utf-8-sig", errors="replace")
        head = next((ln.lstrip("# ").strip() for ln in text.splitlines() if ln.strip()), "")
        first = next((ln for ln in text.splitlines() if ln.strip()), "")
        cid = f.stem if f.stem not in seen else f.relative_to(it / "cq").with_suffix("").as_posix()
        seen.add(cid)
        terms = [known[u] for u in cq_terms(text, set(known))]
        mods = {owner_of[t] for t in terms}
        cqs.append({"id": cid, "level": "general", "file": f.relative_to(it).as_posix(),
                    "question": head if first.lstrip().startswith("#") and head else cid,
                    "modules": [m for m in module_order if m in mods], "terms": terms, "query": query_body(text)})
    return cqs


# ── SHACL shapes ─────────────────────────────────────────────────────────

def shape_path(g: Graph, node, name) -> str:
    if isinstance(node, URIRef):
        return name(node)
    for pred, fmt in ((SH.inversePath, "^{}"), (SH.zeroOrMorePath, "{}*"), (SH.oneOrMorePath, "{}+"), (SH.zeroOrOnePath, "{}?")):
        inner = next(g.objects(node, pred), None)
        if inner is not None:
            return fmt.format(shape_path(g, inner, name))
    alt = next(g.objects(node, SH.alternativePath), None)
    if alt is not None:
        return "|".join(shape_path(g, x, name) for x in Collection(g, alt))
    if (node, RDF.first, None) in g:
        return "/".join(shape_path(g, x, name) for x in Collection(g, node))
    return "(path)"


def shape_facets(g: Graph, node, name, seen: set, nested: bool = True) -> list:
    """The constraints of a shape node, as short readable lines."""
    def show(o) -> str:
        if isinstance(o, Literal):
            return str(o) if o.datatype not in (None, XSD.string) else json.dumps(str(o), ensure_ascii=False)
        seen.add(o)
        return name(o)

    def one(pred):
        return next(g.objects(node, pred), None)

    def many(lo, hi) -> str:
        if lo is not None and hi is not None:
            return f"exactly {lo}" if str(lo) == str(hi) else f"{lo} to {hi}"
        return f"at least {lo}" if lo is not None else f"at most {hi}" if hi is not None else ""

    def inner(n) -> str:
        return ", ".join(shape_facets(g, n, name, seen)) or "anything"

    out = []
    n = many(one(SH.minCount), one(SH.maxCount))
    if n:
        out.append(f"{n} value{'' if n.endswith(' 1') else 's'}")
    for qvs in g.objects(node, SH.qualifiedValueShape):
        n = many(one(SH.qualifiedMinCount), one(SH.qualifiedMaxCount)) or "some"
        out.append(f"{n} value{'' if n.endswith(' 1') else 's'} with: {inner(qvs)}")
    for pred, label in ((SH.datatype, "datatype"), (SH["class"], "class"), (SH.node, "conforms to"),
                        (SH.hasValue, "has value"), (SH.pattern, "pattern"), (SH.minInclusive, "≥"),
                        (SH.maxInclusive, "≤"), (SH.minExclusive, ">"), (SH.maxExclusive, "<"),
                        (SH.minLength, "min length"), (SH.maxLength, "max length"),
                        (SH.lessThan, "less than"), (SH.equals, "equals"), (SH.disjoint, "disjoint with")):
        for o in sorted(g.objects(node, pred), key=str):
            out.append(f"{label} {show(o)}")
    for o in g.objects(node, SH.nodeKind):
        out.append(f"node kind {str(o).rsplit('#', 1)[-1]}")
    for o in g.objects(node, SH["in"]):
        out.append("one of: " + ", ".join(show(x) for x in Collection(g, o)))
    for o in g.objects(node, SH.languageIn):
        out.append("language in: " + ", ".join(str(x) for x in Collection(g, o)))
    if one(SH.uniqueLang) is not None:
        out.append("one value per language")
    for pred, word in ((SH["or"], " or "), (SH["and"], " and "), (SH.xone, " xor ")):
        for o in g.objects(node, pred):
            out.append(word.join(f"({inner(x)})" for x in Collection(g, o)))
    for o in g.objects(node, SH["not"]):
        out.append(f"not ({inner(o)})")
    if one(SH.closed) is not None and str(one(SH.closed)) == "true":
        out.append("closed")
    if nested:
        for o in g.objects(node, SH.property):
            path = next(g.objects(o, SH.path), None)
            if isinstance(path, URIRef):
                seen.add(path)
            out.append(f"{shape_path(g, path, name)}: {', '.join(shape_facets(g, o, name, seen)) or 'any value'}")
    return out


def shape_values(g: Graph, node, name) -> tuple:
    """The IRIs a property shape allows as values (sh:in, sh:hasValue) and the classes it asks for
    (sh:class), nested shapes included: what links a property to a value list."""
    values, classes, todo, done = set(), set(), [node], set()
    while todo:
        n = todo.pop()
        if n in done:
            continue
        done.add(n)
        for lst in g.objects(n, SH["in"]):
            values.update(x for x in Collection(g, lst) if isinstance(x, URIRef))
        values.update(o for o in g.objects(n, SH.hasValue) if isinstance(o, URIRef))
        classes.update(o for o in g.objects(n, SH["class"]) if isinstance(o, URIRef))
        for pred in (SH.qualifiedValueShape, SH.node):
            todo += [o for o in g.objects(n, pred) if isinstance(o, BNode)]
        for pred in (SH["or"], SH["and"], SH.xone):
            for lst in g.objects(n, pred):
                todo += [x for x in Collection(g, lst) if isinstance(x, BNode)]
    return sorted(name(v) for v in values), sorted(name(c) for c in classes)


def description_of(g: Graph, node) -> str:
    """The Turtle of one node and of the blank nodes it reaches (a shape of a file that has several)."""
    sub = Graph()
    for prefix, ns in g.namespaces():
        sub.bind(prefix, ns)
    todo, done = [node], set()
    while todo:
        n = todo.pop()
        if n in done:
            continue
        done.add(n)
        for p, o in g.predicate_objects(n):
            sub.add((n, p, o))
            if isinstance(o, BNode):
                todo.append(o)
    text = sub.serialize(format="turtle")
    return "\n".join(ln for ln in text.splitlines() if not re.match(r"\s*@prefix\s", ln)).strip()


def read_shapes(it: Path, known: dict) -> list:
    """The SHACL node shapes of the iteration (shapes/**), hand-written ones first."""
    shapes, ids = [], set()
    root = it / "shapes"

    def level_of(f: Path) -> str:
        parts = f.relative_to(root).parts
        return parts[0] if len(parts) > 1 else ""

    for f in sorted(rdf_files(root, recursive=True), key=lambda f: (level_of(f) != "manual", level_of(f), natural(f.name))):
        g = load(f)
        if g is None:
            continue
        raw = f.read_text(encoding="utf-8-sig", errors="replace")

        def name(term, g=g) -> str:
            return known.get(str(term)) or qname(g, term)

        lines = raw.splitlines()
        note = []
        while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#")):
            note.append(lines.pop(0).lstrip().lstrip("#").strip())
        body = "\n".join(ln for ln in lines if not re.match(r"\s*@prefix\s", ln)).strip()
        rel = f.relative_to(it).as_posix()
        nodes = sorted({s for s in [*g.subjects(RDF.type, SH.NodeShape), *g.subjects(SH.targetClass, None)]
                        if isinstance(s, URIRef)}, key=str)
        for shape in nodes:
            seen = set()

            def sev(node, g=g):
                o = next(g.objects(node, SH.severity), None)
                return str(o).rsplit("#", 1)[-1] if o is not None else "Violation"

            targets = sorted(set(g.objects(shape, SH.targetClass)), key=str)
            if (shape, RDF.type, RDFS.Class) in g or (shape, RDF.type, OWL.Class) in g:
                targets = sorted({*targets, shape}, key=str)  # implicit class target
            seen.update(targets)
            props = []
            for ps in g.objects(shape, SH.property):
                path = next(g.objects(ps, SH.path), None)
                if isinstance(path, URIRef):
                    seen.add(path)
                row = {"path": shape_path(g, path, name), "facets": shape_facets(g, ps, name, seen), "severity": sev(ps)}
                msg = text_of(g, ps, SH.message)
                if msg:
                    row["message"] = msg
                allowed, classes = shape_values(g, ps, name)
                if allowed:
                    row["in"] = allowed
                if classes:
                    row["cls"] = classes
                props.append(row)
            # the order of the file: by the position of the property shape's first path mention
            where = {r["path"]: body.find("sh:path " + r["path"]) for r in props}
            props.sort(key=lambda r: (where[r["path"]] if where[r["path"]] >= 0 else 1 << 30,
                                      r["severity"] != "Violation", r["path"]))
            sparql = []
            for c in g.objects(shape, SH.sparql):
                select = str(next(g.objects(c, SH.select), ""))
                seen.update(URIRef(u) for u in cq_terms(
                    "\n".join(f"PREFIX {p}: <{ns}>" for p, ns in g.namespaces()) + "\n" + select, set(known)))
                sparql.append({"message": text_of(g, c, SH.message),
                               "select": "\n".join(ln.rstrip() for ln in textwrap.dedent(select).strip("\n").splitlines())})
            sid = name(shape)
            while sid in ids:
                sid += "'"
            ids.add(sid)
            shapes.append({
                "id": sid, "iri": str(shape), "level": level_of(f), "file": rel,
                "label": text_of(g, shape, RDFS.label, SH.name), "note": " ".join(x for x in note if x) if len(nodes) == 1 else "",
                "targets": [name(t) for t in targets], "target_iris": [str(t) for t in targets],
                "severity": sev(shape), "message": text_of(g, shape, SH.message),
                "props": props, "node": shape_facets(g, shape, name, seen, nested=False), "sparql": sparql,
                "terms": sorted({known[str(t)] for t in seen if str(t) in known}),
                "turtle": body if len(nodes) == 1 else description_of(g, shape)})
    return shapes


def value_lists(onto: Graph, owner: dict, kinds: dict, q, usage: Usage, shapes: list) -> list:
    """The SKOS concept schemes of the ontology: their concepts, with where the data and the shapes
    use them. Named individuals that are in no scheme (enumerations of a class) are not vocabularies."""
    groups = {}
    for t in sorted(owner, key=str):
        if kinds[t] == "individual":
            for key in onto.objects(t, SKOS.inScheme):
                if isinstance(key, URIRef):
                    groups.setdefault(key, []).append(t)
    out = []
    for key, members in sorted(groups.items(), key=lambda kv: str(kv[0])):
        names = [q(m) for m in members]
        uses = collections.defaultdict(collections.Counter)      # (class, property) -> {slug: n}
        member_use = collections.defaultdict(collections.Counter)
        for (source, o), props in usage.edges.items():
            if o in members and source in owner:
                for p, by in props.items():
                    uses[(q(source), q(p))].update(by)
                    member_use[q(o)].update(by)
        constrained = []
        for sh in shapes:
            for row in sh["props"]:
                if set(row.get("in", ())) & set(names) or q(key) in row.get("cls", ()):
                    constrained.append({"shape": sh["id"], "path": row["path"],
                                        "extra": [v for v in row.get("in", ()) if v not in names]})
        out.append({
            "id": q(key), "iri": str(key), "module": owner.get(key) or owner[members[0]],
            "label": text_of(onto, key, SKOS.prefLabel, RDFS.label, DCTERMS.title),
            "def": text_of(onto, key, SKOS.definition, RDFS.comment, DCTERMS.description),
            "members": names,
            "uses": [{"s": s, "p": p, "n": sum(by.values()), "by": dict(sorted(by.items()))}
                     for (s, p), by in sorted(uses.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))],
            "member_use": {m: {"n": sum(by.values()), "by": dict(sorted(by.items()))} for m, by in sorted(member_use.items())},
            "shapes": constrained})
    return out


# ── X-DigCheck status ────────────────────────────────────────────────────

def sections(path: Path) -> list[tuple[str, str]]:
    """(heading, body) of each `## ` section of a Markdown report."""
    out, head, body = [], None, []
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        if line.startswith("## "):
            if head is not None:
                out.append((head, "\n".join(body)))
            head, body = line[3:].strip(), []
        elif head is not None:
            body.append(line)
    if head is not None:
        out.append((head, "\n".join(body)))
    return out


def xdc_status(root: Path, it: Path, cqs: list, shapes: list) -> dict:
    """Attach `xdc` to each CQ and shape X-DigCheck reported on; return the header summary."""
    rel = lambda p: p.relative_to(root).as_posix()  # noqa: E731
    figures = [{"title": b["title"], "message": b["message"], "colour": b["colour"],
                "iteration": b["iteration"], "current": b["iteration"] in (None, it.name),
                "report": rel(b["report"]) if b["report"] else None}
               for b in make_badges.build_badges(root)]
    sources = []

    def figure(title, message, colour, report):
        for f in figures:
            if f["title"] == title:
                f.update(message=message, colour=colour, iteration=it.name, current=True, report=rel(report))

    dash = it / "validation" / "xdigcheck_dashboard.json"
    if dash.is_file():
        d = json.loads(dash.read_text(encoding="utf-8"))
        by_cq = {c["id"]: c for c in d.get("cqs", [])}
        for c in cqs:
            hit = by_cq.get(c["id"])
            if hit and hit.get("status"):
                st = {"ok": "ok", "no_results": "warn", "error": "error"}.get(hit["status"], hit["status"])
                c["xdc"] = {"status": st, "count": hit.get("count")}
        by_shape = collections.defaultdict(list)
        for s in d.get("shapes", []):
            by_shape[s.get("shape")].append(s)
        for s in shapes:
            hits = by_shape.get(s["iri"])
            if hits:
                sts = {h.get("status") for h in hits}
                st = "fail" if "fail" in sts else "pass" if "pass" in sts else "nodata"
                s["xdc"] = {"status": st, "violations": sum(h.get("violations") or 0 for h in hits)}
        if by_cq:
            ok = sum(c.get("status") == "ok" for c in by_cq.values())
            figure("CQs", f"{ok}/{len(by_cq)} answered",
                   make_badges.ratio_colour(100 * ok / len(by_cq), 100, 50, make_badges.RED), dash)
        pairs = d.get("shapes", [])
        checked = [s for s in pairs if s.get("status") in ("pass", "fail")]
        if checked:
            passing = sum(s["status"] == "pass" for s in checked)
            figure("SHACL", f"{passing}/{len(checked)} passing",
                   make_badges.RED if passing < len(checked) else make_badges.GREEN, dash)
        sources.append(rel(dash))
        return {"figures": figures, "sources": sources, "computed": (d.get("iteration") or {}).get("computed_at", "")}

    # the portal's Markdown exports of this iteration
    found = make_badges.latest_reports(root, "cq", it.name)
    if found:
        by_title = {}
        for head, body in sections(found[0][0]):
            m = re.match(r"CQ\d+\s+—\s+(.*)", head)
            st = re.search(r"\*\*Status:\*\*\s*([^(\n]+)", body)
            if not (m and st):
                continue
            label = st.group(1).strip()
            n = re.match(r"(\d+) result", label)
            status = "ok" if n else "warn" if label.startswith("No results") else "error" if "error" in label.lower() else "none"
            by_title[make_badges.norm(m.group(1))] = {"status": status, "count": int(n.group(1)) if n else 0}
        for c in cqs:
            hit = by_title.get(make_badges.norm(c["question"])) or by_title.get(make_badges.norm(c["question"].split(" -- ")[-1]))
            if hit:
                c["xdc"] = hit
        if not by_title:  # a table with one row per CQ: | CQ | Status | Rows | ...
            for table in make_badges.read_tables(found[0][0]):
                cols = {make_badges.norm(h): i for i, h in enumerate(table[0])}
                if "cq" not in cols or "status" not in cols:
                    continue
                by_id = {}
                for r in table[1:]:
                    if len(r) != len(table[0]):
                        continue
                    word = make_badges.norm(r[cols["status"]])
                    status = "ok" if word in ("ok", "pass") or r[cols["status"]].startswith("✅") else                         "error" if "error" in word else "warn"
                    rows = r[cols["rows"]] if "rows" in cols else ""
                    by_id[r[cols["cq"]].strip("`").lower()] = {"status": status, "count": int(rows) if rows.isdigit() else 0}
                for c in cqs:
                    if c["id"].lower() in by_id:
                        c["xdc"] = by_id[c["id"].lower()]
                by_title = by_id
                break
        if by_title:
            sources.append(rel(found[0][0]))
    found = make_badges.latest_reports(root, "shacl", it.name)
    if found:
        by_target = {}
        for _, body in sections(found[0][0]):
            uri = re.search(r"\*\*URI:\*\*\s*`([^`]+)`", body)
            st = re.search(r"\*\*Status:\*\*\s*(.+)", body)
            file = re.search(r"\*\*Shape file:\*\*\s*`([^`]+)`", body)
            if not (uri and st):
                continue
            label = st.group(1).strip()
            n = re.search(r"(\d+) violation", label)
            status = "pass" if label.startswith("✅") else "fail" if label.startswith("❌") else "nodata"
            hit = {"status": status, "violations": int(n.group(1)) if n else 0}
            by_target[(uri.group(1), Path(file.group(1)).name if file else "")] = hit
            by_target.setdefault((uri.group(1), ""), hit)
        for s in shapes:
            for t in s["target_iris"]:
                hit = by_target.get((t, Path(s["file"]).name)) or (by_target.get((t, "")) if len(
                    [x for x in shapes if t in x["target_iris"]]) == 1 else None)
                if hit:
                    s["xdc"] = hit
                    break
        if not by_target:  # a table with one row per shapes file: | Shapes file | Status | ...
            for table in make_badges.read_tables(found[0][0]):
                cols = {make_badges.norm(h): i for i, h in enumerate(table[0])}
                col = cols.get("shapes file", cols.get("shape file"))
                if col is None or "status" not in cols:
                    continue
                for r in table[1:]:
                    if len(r) != len(table[0]):
                        continue
                    cell, n = r[cols["status"]], re.search(r"(\d+) violation", r[cols["status"]])
                    word = make_badges.norm(cell).split(" ")[0] if make_badges.norm(cell) else ""
                    status = "pass" if cell.startswith("✅") or word in ("conforms", "pass", "ok", "yes") else                         "fail" if cell.startswith("❌") or word in ("fail", "violate", "violates", "violations", "no") else "nodata"
                    by_target[Path(r[col].strip("`")).name] = {"status": status, "violations": int(n.group(1)) if n else 0}
                for s in shapes:
                    if Path(s["file"]).name in by_target:
                        s["xdc"] = by_target[Path(s["file"]).name]
                break
        if by_target:
            sources.append(rel(found[0][0]))
    return {"figures": figures, "sources": sources, "computed": ""}


# ── Build ────────────────────────────────────────────────────────────────

def build(root: Path, it: Path, repo: str, branch: str) -> dict:
    onto, onto_files = read_ontology(it)
    for prefix, ns in {"rdf": RDF, "rdfs": RDFS, "xsd": XSD, "owl": OWL, "skos": SKOS, "dcterms": DCTERMS}.items():
        onto.bind(prefix, ns, override=False)
    headers = sorted((s for s in onto.subjects(RDF.type, OWL.Ontology) if isinstance(s, URIRef)), key=str)
    top = load(onto_files[0])
    header = next((s for s in top.subjects(RDF.type, OWL.Ontology) if isinstance(s, URIRef)), None) or (headers[0] if headers else None)
    meta = {"iteration": it.name, "ontology_file": onto_files[0].relative_to(it).as_posix(),
            "title": (text_of(onto, header, DCTERMS.title, DC.title, RDFS.label) if header else "") or root.name,
            "description": text_of(onto, header, DCTERMS.description, DC.description, RDFS.comment) if header else "",
            "version": text_of(onto, header, OWL.versionInfo) if header else "", "iri": str(header or "")}

    terms_ = sorted({s for s in onto.subjects(RDF.type, None) if isinstance(s, URIRef) and s not in headers}, key=str)
    modules, owner, modular = plan_modules(it, onto, terms_, meta)

    def q(term) -> str:
        return term if isinstance(term, str) and not isinstance(term, URIRef) else qname(onto, term)

    kinds = {t: kind_of(onto, t) for t in owner}
    terms = {}
    for t in terms_:
        info = {"iri": str(t), "kind": kinds[t], "module": owner[t],
                "label": text_of(onto, t, RDFS.label, SKOS.prefLabel),
                "def": text_of(onto, t, SKOS.definition, RDFS.comment)}
        defined = next(onto.objects(t, RDFS.isDefinedBy), None)
        if defined is not None:
            info["definedBy"] = str(defined)
        for key, pred in (("subClassOf", RDFS.subClassOf), ("subPropertyOf", RDFS.subPropertyOf),
                          ("domain", RDFS.domain), ("range", RDFS.range), ("inScheme", SKOS.inScheme)):
            values = sorted(q(o) for o in onto.objects(t, pred) if isinstance(o, URIRef))
            if values:
                info[key] = values
        if kinds[t] == "individual":
            info["types"] = sorted(q(o) for o in onto.objects(t, RDF.type)
                                   if isinstance(o, URIRef) and o not in (OWL.NamedIndividual, SKOS.Concept))
        flags = [name for name, cls in (("functional", OWL.FunctionalProperty), ("transitive", OWL.TransitiveProperty))
                 if (t, RDF.type, cls) in onto]
        if flags:
            info["flags"] = flags
        terms[q(t)] = info

    usage = Usage(onto, owner, kinds)
    collections_, slugs = [], set()
    for path in rdf_files(it / "rdf_data", recursive=True):
        print(f"  reading {path.name} ...", flush=True)
        data = load(path)
        if data is None:
            continue
        slug = path.stem if path.stem not in slugs else path.relative_to(it / "rdf_data").as_posix()
        slugs.add(slug)
        usage.add(slug, data)
        entry = {"slug": slug, "triples": usage.triples[slug], "title": path.relative_to(it).as_posix(), "use_case": ""}
        other = [{"name": info["label"], "iri": iri, **({"origin": q(info["origin"])} if info["origin"] is not None else {}),
                  "nvalues": len(info["values"]), "uses": sum(n for _, n in info["values"]),
                  "values": [list(v) for v in sorted(info["values"], key=lambda v: (-v[1], v[0].lower()))[:MAX_VALUES]]}
                 for iri, info in sorted(usage.schemes.get(slug, {}).items()) if URIRef(iri) not in owner]
        if other:
            entry["schemes"] = other
        collections_.append(entry)

    # declared domain / range pairs are drawn even when no data uses them yet
    for p in set(usage.domain) & set(owner):
        for d in usage.domain[p]:
            if kinds.get(d) != "class":
                continue
            ranges = usage.range.get(p) or ()
            for r in ranges:
                if kinds.get(r) == "class" and kinds[p] != "data":
                    usage.edges[(d, r)][p]  # noqa: B018 -- creates the empty entry
                elif not any(k[0] == d and k[1] == p for k in usage.dataprops):
                    usage.dataprops[(d, p, r)]  # noqa: B018

    edges = []
    for (s, o), props in sorted(usage.edges.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1]))):
        if s not in owner or o not in owner:
            continue
        plist = [{"p": q(p), "n": sum(by.values()), "by": dict(sorted(by.items()))}
                 for p, by in sorted(props.items(), key=lambda kv: (-sum(kv[1].values()), str(kv[0])))]
        edges.append({"s": q(s), "o": q(o), "kind": "object", "props": plist})
    for s, o in sorted(onto.subject_objects(RDFS.subClassOf), key=lambda so: (str(so[0]), str(so[1]))):
        if s in owner and o in owner:
            edges.append({"s": q(s), "o": q(o), "kind": "subclass", "props": []})
    for t in terms_:
        if kinds[t] != "individual":
            continue
        for o in sorted(onto.objects(t, SKOS.inScheme), key=str):
            if o in owner:
                edges.append({"s": q(t), "o": q(o), "kind": "member", "props": [{"p": "skos:inScheme", "n": 0, "by": {}}]})
        for o in sorted(onto.objects(t, RDF.type), key=str):
            if o in owner and o not in (SKOS.Concept, OWL.NamedIndividual):
                edges.append({"s": q(t), "o": q(o), "kind": "member", "props": [{"p": "rdf:type", "n": 0, "by": {}}]})

    dataprops = collections.defaultdict(list)
    for (s, p, dt), by in sorted(usage.dataprops.items(), key=lambda kv: tuple(map(str, kv[0]))):
        if s not in owner:
            continue
        counts = {slug: c[0] for slug, c in sorted(by.items())}
        dataprops[q(s)].append({"p": q(p), "dt": q(dt), "n": sum(counts.values()), "by": counts})
    for rows in dataprops.values():
        rows.sort(key=lambda r: (-r["n"], r["p"]))

    for t, by in usage.term_count.items():
        if q(t) in terms:
            terms[q(t)]["n"] = sum(by.values())
            terms[q(t)]["by"] = dict(sorted(by.items()))
    for t, others in usage.cotypes.items():
        if q(t) in terms:
            terms[q(t)]["cotypes"] = [[q(o), n] for o, n in others.most_common(8)]

    known = {t["iri"]: name for name, t in terms.items()}
    owner_of = {name: t["module"] for name, t in terms.items()}
    cqs = read_cqs(it, known, owner_of, [m["id"] for m in modules])
    shapes = read_shapes(it, known)
    xdc = xdc_status(root, it, cqs, shapes)
    for s in shapes:
        del s["target_iris"]

    for m in modules:
        m["terms"] = sorted(name for name, mid in owner_of.items() if mid == m["id"])
        m["cqs"] = [c["id"] for c in cqs if m["id"] in c["modules"]]
    vocabularies = value_lists(onto, owner, kinds, q, usage, shapes)

    if repo:
        tree = "tree" if "github.com" in repo else "src/branch"
        source = f"{repo}/{tree}/{branch}/{it.relative_to(root).as_posix()}"
    else:
        source = ""
    count = collections.Counter(t["kind"] for t in terms.values())
    meta.update({
        "modular": modular, "generated": datetime.date.today().isoformat(), "repo": repo, "source": source,
        "xdc": xdc, "undeclared": usage.undeclared(q) if collections_ else None,
        "counts": {"terms": len(terms), **count, "modules": len(modules) if modular else 0, "grids": 0,
                   "cqs": len(cqs), "shapes": len(shapes), "vocabularies": len(vocabularies),
                   "triples": sum(usage.triples.values())}})
    return {
        "meta": meta,
        "prefixes": {p: str(ns) for p, ns in sorted(onto.namespaces()) if any(t["iri"].startswith(str(ns)) for t in terms.values())},
        "collections": collections_, "modules": modules, "grids": [], "terms": terms,
        "edges": edges, "dataprops": dataprops, "cqs": cqs, "shapes": shapes, "vocabularies": vocabularies,
    }


def main() -> int:
    default_root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=default_root,
                    help="repository root holding iterations/ (default: this script's repo)")
    ap.add_argument("--out", type=Path, help="viewer folder (default: <root>/ap-viewer)")
    ap.add_argument("--repo-url", default=None, help="web URL of the repository, for the links to the sources "
                                                     "(default: the origin remote; '' for no links)")
    ap.add_argument("--branch", default="main")
    a = ap.parse_args()
    root = a.root.resolve()
    out = (a.out or root / "ap-viewer").resolve()
    it = last_iteration(root)
    if not (it / "ontology").is_dir():
        sys.exit(f"{it} is the last iteration but has no ontology/ folder")
    print(f"XDC-AP viewer data from {it.relative_to(root).as_posix()} (the last iteration)")
    data = build(root, it, a.repo_url if a.repo_url is not None else repo_url(root), a.branch)
    out.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (out / "data.json").write_text(payload + "\n", encoding="utf-8", newline="\n")
    (out / "data.js").write_text("window.AP_DATA = " + payload.replace("</", "<\\/") + ";\n", encoding="utf-8", newline="\n")
    c = data["meta"]["counts"]
    shape = f"{c['modules']} modules" if data["meta"]["modular"] else "not modular"
    print(f"{out.name}/data.js: {c['terms']} terms ({c.get('class', 0)} classes, {c.get('individual', 0)} individuals), "
          f"{len(data['edges'])} arrows, {shape}, {c['cqs']} CQs, {c['shapes']} SHACL shapes, "
          f"{c['triples']} data triples in {len(data['collections'])} datasets")
    for f in data["meta"]["xdc"]["figures"]:
        where = "" if f["current"] else f"  (from {f['iteration']}, not {it.name})"
        print(f"  XDC {f['title']:<17} {f['message']}{where}")
    if not (out / "index.html").is_file():
        print(f"! {out}/index.html is missing: the viewer page is not generated by this script")
    return 0


if __name__ == "__main__":
    sys.exit(main())
