# PRA GraphDB package

This package turns the Payments Reference Architecture ontology into a GraphDB-friendly deployment bundle with a production-style namespace layout and SHACL validation.

## Default namespace layout

Because no enterprise domain was supplied, the package uses a safe starter layout that follows a common `def / id / graph / shapes` pattern:

- ontology namespace: `https://data.example.com/def/pra#`
- ontology IRI: `https://data.example.com/def/pra`
- data IRI: `https://data.example.com/def/pra/data`
- instance namespace: `https://data.example.com/id/pra/`
- shape namespace: `https://data.example.com/shapes/pra#`
- named graph base: `https://data.example.com/graph/pra/`

Replace `data.example.com` with your real enterprise domain before production. A helper script is included for that.

## Files

- `pra_graphdb_core.ttl` — ontology schema only
- `pra_graphdb_instances.ttl` — populated instance data only
- `pra_graphdb_combined.ttl` — ontology + instance data in one Turtle file
- `pra_graphdb_shapes.ttl` — SHACL shapes
- `pra_graphdb_bundle.trig` — named-graph bundle for GraphDB import
- `pra_graphdb_queries.rq` — starter SPARQL queries
- `rewrite_pra_namespace.py` — helper to rewrite namespaces in one step

## Recommended GraphDB import path

1. Create a new repository with SHACL enabled if you want validation.
2. Import `pra_graphdb_bundle.trig`.
   - ontology graph: `<https://data.example.com/graph/pra/ontology>`
   - data graph: `<https://data.example.com/graph/pra/data>`
   - SHACL shapes graph: `<http://rdf4j.org/schema/rdf4j#SHACLShapeGraph>`
3. Run the queries in `pra_graphdb_queries.rq`.

## Alternative import path

If you do not want named graphs:

- import `pra_graphdb_core.ttl`
- import `pra_graphdb_instances.ttl`
- import `pra_graphdb_shapes.ttl` into the SHACL reserved graph `<http://rdf4j.org/schema/rdf4j#SHACLShapeGraph>`

## Shape design notes

The shapes are intentionally split between hard integrity rules and softer modelling-completeness warnings.

Hard constraints cover things such as:

- labels and modelling status on PRA elements
- domain/function ownership
- applicability assessment structure
- support-link structure and link consistency

Warnings are used where the source workbook is incomplete or intentionally not fully normalized. For example, the supporting domain `Payment Sales` lacks a description, purpose statement, and activity in the source data, so those checks are warnings rather than hard violations.

## Quick namespace rewrite

Example:

```bash
python rewrite_pra_namespace.py --root https://data.mybank.nl --outdir ./mybank-pra
```

That will rewrite all generated package files to:

- `https://data.mybank.nl/def/pra#`
- `https://data.mybank.nl/id/pra/`
- `https://data.mybank.nl/graph/pra/`
- `https://data.mybank.nl/shapes/pra#`

## Modelling counts in this package

- 4 main journey domains
- 29 supporting domains
- 43 business functions
- 96 applicability assessments
- 91 support links
- 6 business layers
- 5 payment schemes
- 65 business rules
- 157 activities
- 80 purpose statements
- 17 editorial notes
