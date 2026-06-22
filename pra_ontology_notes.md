# Payments Reference Architecture ontology draft
## What is in the model
- 1 ontology schema file and 1 populated instance file, plus a combined import file.
- 4 canonical main journey domains from the presentation.
- 43 business functions, combining canonical slide functions and workbook-derived support-function labels where the workbook used a more specific term.
- 29 canonical supporting domains from the workbook across the six business layers.
- 80 purpose statements, 157 activities, and 65 business rules parsed from the workbook.
- 96 scheme applicability assessments and 91 support-link relations.
- 17 editorial-note items preserved from non-canonical workbook rows.
## Core modelling choices
- **Domain** and **Business Function** are modelled as first-class ontology elements. The slide deck definitions were used as the semantic basis.
- **Main journey domains** are the canonical end-to-end domains: Order Management, Payment Processing, Clearing, and Settlement.
- **Supporting domains** are instances grouped under six business layers from the workbook.
- **Activities**, **purpose statements**, and **rules** are represented as separate nodes so they can be queried, linked, and governed instead of being left as one long text blob.
- **Applicability** is reified via `pra:ApplicabilityAssessment` so the model can capture `Applicable`, `Not applicable`, and `Critical`.
- **Support relationships** are represented twice: once as direct convenience links (`pra:supportsDomain`, `pra:supportsFunction`) and once as `pra:SupportLink` nodes that preserve the workbook wording.
- Where workbook wording did not exactly match the canonical slide taxonomy, the model either mapped to the canonical function using `skos:altLabel` or created a **workbook-derived** function under the resolved main domain.
## Recommended namespace treatment
The draft uses `https://example.org/pra#` as a safe placeholder. Replace it with your enterprise namespace before production use, for example an internal `data` or `ontology` domain.
## Suggested next refinements
1. Add explicit **standard references** to PSD2/PSD3, ISO 20022, SWIFT, SEPA rulebooks, and local schemes.
2. Add **dependency relations** between main-journey functions, not only support links from supporting domains.
3. Add **versioning / validity intervals** so the PRA can support future scheme-rule and architecture changes.
4. Add a **requirements layer** (`Requirement`, `Control`, `Decision`, `Template`) for agentic requirement generation.
5. Add **client overlays** as a separate named graph or separate instance namespace to protect the core IP.
## Starter SPARQL queries
### 1) Supporting domains that are critical for SDD
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?domain ?scheme WHERE {
  ?d a pra:SupportingDomain ; rdfs:label ?domain ; pra:hasApplicabilityAssessment ?a .
  ?a pra:forScheme ?s ; pra:hasStatus pra:Critical .
  ?s rdfs:label ?scheme .
}
ORDER BY ?domain
```

### 2) Supporting domains that reinforce Settlement Confirmation
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?supportingDomain WHERE {
  ?sd a pra:SupportingDomain ; rdfs:label ?supportingDomain ; pra:supportsFunction ?f .
  ?f rdfs:label "Settlement Confirmation" .
}
ORDER BY ?supportingDomain
```

### 3) Rules that mention PSD2
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX dcterms: <http://purl.org/dc/terms/>
SELECT ?domain ?ruleText WHERE {
  ?d a pra:SupportingDomain ; rdfs:label ?domain ; pra:governedBy ?rule .
  ?rule dcterms:description ?ruleText .
  FILTER(CONTAINS(LCASE(STR(?ruleText)), "psd2"))
}
ORDER BY ?domain
```

## Workbook rows treated as non-canonical
The workbook contains several rows that look like editorial instructions, backlog notes, renaming suggestions, or possible future functions rather than stable supporting-domain records. These were preserved as `pra:EditorialNote` instances instead of being promoted into the canonical layer/domain taxonomy.
