# Security Policy

## Reporting a vulnerability

If you discover a security vulnerability in **Rupe Magna RTI Ontology**, please report it
privately rather than opening a public issue.

- Email: celian.ringwald@unibo.it
- Include: a description of the vulnerability, steps to reproduce, affected version(s), and, if
  possible, a suggested fix or mitigation.

The Champion (see [MAINTAINERS.md](MAINTAINERS.md)) will acknowledge reports and coordinate a fix
as a high-priority responsibility. Please allow reasonable time for a fix to be released before
any public disclosure.

## Supported versions

| Version | Supported |
|---|---|
| main (unreleased) | ✅ |

No tagged release exists yet — see [CHANGELOG.md](CHANGELOG.md). This table will be updated once
a first version is released.

## Scope

This policy covers the ontology, SHACL shapes, SPARQL queries, and configuration declared in
this repository. It does not cover third-party services or vocabularies this component imports
(e.g. CIDOC CRM, ArCo, DCAT) unless the vulnerability originates in how this component uses them.
