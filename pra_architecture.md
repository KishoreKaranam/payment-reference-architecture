# Payment Reference Architecture (PRA) — Architecture Document

> **Version:** 1.0 | **Date:** 2026-06-22 | **Status:** Draft  
> **Namespace placeholder:** `https://example.org/pra#` — replace with enterprise namespace before production.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Architecture Principles](#2-architecture-principles)
3. [Ontology Architecture](#3-ontology-architecture)
4. [Payment Journey Architecture](#4-payment-journey-architecture)
5. [Supporting Domains Architecture](#5-supporting-domains-architecture)
6. [Information Object Model](#6-information-object-model)
7. [Scheme Coverage Matrix](#7-scheme-coverage-matrix)
8. [Knowledge Graph Architecture](#8-knowledge-graph-architecture)
9. [Deployment Architecture](#9-deployment-architecture)
10. [Governance Model](#10-governance-model)
11. [Extension Roadmap](#11-extension-roadmap)

---

## 1. Project Overview

The **Payment Reference Architecture (PRA)** is a function-centric, ontology-backed operating model for a Payment Service Provider (PSP). It captures the end-to-end payment lifecycle — from customer instruction through clearing and settlement — together with all supporting capabilities, rules, and scheme applicability assessments, in a queryable, machine-readable knowledge graph.

### Goals

| Goal | Description |
|---|---|
| **Single source of truth** | One governed model for all payment functions, rules, and domain relationships |
| **Scheme-aware** | Explicit applicability per payment scheme (SCT, SCT Inst, SDD, Cross Border, RTGS) |
| **Queryable** | SPARQL-ready graph for impact analysis, gap queries, and compliance reporting |
| **Extensible** | Client overlays, versioning, and extension points built in |
| **Traceable** | Every element linked back to source workbook row and sheet |

### Scope Summary

| Asset | Count |
|---|---|
| Main journey domains | 5 |
| Journey business functions | 42 |
| Supporting domains | 29 |
| Supporting layers | 7 |
| Business rules | 197 |
| Key activities | 381 |
| Purpose statements | 80 |
| Scheme applicability assessments | 96 |
| Information object instances | 259 |
| Traceable function links (edges) | 424 |

---

## 2. Architecture Principles

```
┌─────────────────────────────────────────────────────────────┐
│                    ARCHITECTURE PRINCIPLES                   │
├───────────────────┬─────────────────────────────────────────┤
│ Canonical Core    │ Main journey domains from slide deck are │
│                   │ authoritative; workbook rows map to them │
├───────────────────┼─────────────────────────────────────────┤
│ First-class       │ Domain and BusinessFunction are OWL      │
│ Elements          │ individuals, not ad-hoc annotations      │
├───────────────────┼─────────────────────────────────────────┤
│ Reified           │ ApplicabilityAssessment and SupportLink  │
│ Relations         │ are nodes so they carry metadata         │
├───────────────────┼─────────────────────────────────────────┤
│ Dual Convenience  │ Direct shortcut properties AND reified   │
│ + Reification     │ link nodes provided for flexibility      │
├───────────────────┼─────────────────────────────────────────┤
│ Source            │ sourceFile, sourceSheet, sourceRow on    │
│ Traceability      │ every instance for full audit trail      │
├───────────────────┼─────────────────────────────────────────┤
│ Client Isolation  │ Client overlays live in separate named   │
│                   │ graphs; core IP remains uncontaminated   │
└───────────────────┴─────────────────────────────────────────┘
```

---

## 3. Ontology Architecture

### 3.1 Class Hierarchy

```
owl:Thing
└── pra:PRAElement
    ├── pra:Domain
    │   ├── pra:MainJourneyDomain       (Order Management, Payment Processing,
    │   │                                Clearing, Settlement, Payment Initiation)
    │   └── pra:SupportingDomain        (29 supporting capability domains)
    │
    ├── pra:BusinessFunction            (Journey and supporting functions)
    │
    ├── pra:Activity                    (Key activities per function/domain)
    ├── pra:BusinessRule                (Governing rules per domain)
    ├── pra:PurposeStatement            (Business purpose per domain)
    │
    ├── pra:ApplicabilityAssessment     (Reified scheme applicability)
    ├── pra:ApplicabilityStatus         (Applicable | Critical | NotApplicable)
    │
    ├── pra:PaymentScheme               (SCT, SCT Inst, SDD, CrossBorder, RTGS)
    ├── pra:BusinessLayer               (7 supporting layers)
    ├── pra:OperationalContext          (Channel, PSP, Payment User, Inter-PSP)
    ├── pra:SupportLink                 (Reified support relationship node)
    ├── pra:EditorialNote               (Backlog / non-canonical workbook rows)
    │
    └── pra:KnowledgeAsset
        ├── pra:ClientOverlay           (Client-specific extensions)
        └── pra:ExternalStandard        (PSD2, ISO 20022, SEPA rulebooks)
```

### 3.2 Key Object Properties

```
pra:hasFunction          Domain         ──►  BusinessFunction
pra:isFunctionOf         BusinessFunction──►  Domain
pra:hasActivity          PRAElement     ──►  Activity
pra:governedBy           PRAElement     ──►  BusinessRule
pra:hasPurposeStatement  PRAElement     ──►  PurposeStatement
pra:hasLayer             SupportingDomain──►  BusinessLayer
pra:supportsDomain       SupportingDomain──►  MainJourneyDomain
pra:supportsFunction     SupportingDomain──►  BusinessFunction
pra:assesses             ApplicabilityAssessment ──►  PRAElement
pra:forScheme            ApplicabilityAssessment ──►  PaymentScheme
pra:hasStatus            ApplicabilityAssessment ──►  ApplicabilityStatus
pra:hasSupportLink       SupportingDomain──►  SupportLink
pra:fromSupportingDomain SupportLink    ──►  SupportingDomain
pra:toMainJourneyDomain  SupportLink    ──►  MainJourneyDomain
pra:toBusinessFunction   SupportLink    ──►  BusinessFunction
pra:dependsOn            PRAElement     ──►  PRAElement
pra:inContext            PRAElement     ──►  OperationalContext
```

### 3.3 Key Datatype Properties

| Property | Type | Purpose |
|---|---|---|
| `rdfs:label` | xsd:string | Human-readable name |
| `dcterms:description` | xsd:string | Full description text |
| `pra:modellingStatus` | xsd:string | canonical / workbook-derived / editorial-note |
| `pra:sourceRow` | xsd:integer | Workbook row number |
| `pra:sourceSheet` | xsd:string | Workbook sheet name |
| `pra:notes` | xsd:string | Free-text modelling notes |

---

## 4. Payment Journey Architecture

### 4.1 End-to-End Flow

```mermaid
flowchart LR
  subgraph PI["💳 Payment Initiation"]
    direction TB
    PIC[Payment Instruction\nCapture] --> PIV[Instruction\nValidation]
    PIV --> PRC[Review &\nConfirmation]
    PRC --> PIS[Instruction\nSubmission]
    PIS --> PIAF[Acknowledgement\n& Feedback]
    PIAF --> PST[Payment Status\nTracking]
  end

  subgraph OM["📋 Order Management"]
    direction TB
    OR[Order\nRegistration] --> BS[Batch\nSupport]
    OR --> PTD[Payment Type\nDetermination]
    PTD --> OE[Order\nEnrichment]
    OE --> RC[Reachability\nChecks]
    RC --> OV[Order\nValidations]
    OV --> FC[Fraud\nCheck]
    FC --> AH[Authorisation\nHandling]
    AH --> OA[Order\nApproval]
    OA --> POLC[Payment Order\nLifecycle Control]
    POLC --> IPR[Internal Payments\nRouting]
    POLC --> OS[Order\nScheduling]
    POLC --> POM[Payment Order\nMaintenance]
    OR --> SR[Status\nReporting]
    OV --> SR
    POLC --> SR
  end

  subgraph PP["⚙️ Payment Processing"]
    direction TB
    DPT[Process Type\nDetermination] --> WO[Workflow\nOrchestration]
    WO --> SDM[Static Data\nManagement]
    WO --> VDD[Value Date\nDetermination]
    WO --> BD[Bulking &\nDebulking]
    WO --> COT[Cut-off Times\n& 24/7]
    WO --> AR[Account\nReservation]
    AR --> CH[Charging]
    WO --> PMF[Payment Message\nFormatting]
    PMF --> PRE[Payment Routing\nEngine]
    WO --> RPP[Revolving Payments\nProcessing]
    WO --> TEH[Transaction Exception\nHandling]
    WO --> RT[R-transaction\nProcessing]
    WO --> BAM[Business Activity\nMonitoring]
    WO --> ASS[Account Switching\nService]
  end

  subgraph C["🔄 Clearing"]
    direction TB
    IIPV[Incoming Instruction\nProcessing & Validation] --> CPN[Clearing Processing\nNetting]
    CPN --> SP[Settlement\nPreparation]
    SP --> OTP[Outgoing Transaction\nProcessing]
  end

  subgraph S["🏦 Settlement"]
    direction TB
    ISI[Incoming Settlement\nInstruction] --> SE[Settlement\nExecution]
    SE --> SC[Settlement\nConfirmation]
  end

  PIS --> OR
  IPR --> DPT
  PRE --> IIPV
  OTP --> ISI
  SC --> SR
  SR --> PST

  style PI fill:#E3F2FD,stroke:#1565C0
  style OM fill:#E8F5E9,stroke:#2E7D32
  style PP fill:#FFF3E0,stroke:#E65100
  style C  fill:#F3E5F5,stroke:#6A1B9A
  style S  fill:#FCE4EC,stroke:#880E4F
```

### 4.2 Journey Domains Summary

| Domain | Key Functions | Phase Coverage |
|---|---|---|
| **Payment Initiation** | Capture, Validate, Review, Submit, Acknowledge, Track | Initiation, Post-Execution |
| **Order Management** | Register, Determine Type, Enrich, Validate, Fraud Check, Authorise, Approve, Orchestrate, Schedule | Intake, Preparation, Control, Orchestration, Post-Execution |
| **Payment Processing** | Process Type Determination, Orchestration, Reservation, Charging, Formatting, Routing, Exceptions | Orchestration, Execution, Post-Execution |
| **Clearing** | Instruction Validation, Netting, Settlement Prep, Outgoing Processing | Intake, Execution, Preparation |
| **Settlement** | Incoming Instruction, Execution, Confirmation | Intake, Execution, Post-Execution |

### 4.3 Information Object Lifecycle

```
Customer Input
     │
     ▼
PaymentInstruction  ──── (Capture, Validate, Submit) ────────────────────────────┐
     │                                                                            │
     ▼                                                                            ▼
PaymentOrder  ──────── (Register, Enrich, Validate, Approve, Schedule) ──► PaymentTransaction
     │                                                                            │
     │                                                              (Format, Route, Clear)
     │                                                                            │
     ▼                                                                            ▼
StatusInformation ◄──────────────────────────────────────────── SettlementInstruction
     │                                                                            │
     ▼                                                              (Execute, Confirm)
Notification / ReportArtifact                                                     │
                                                                                  ▼
                                                                   SettlementConfirmation
                                                                   + AccountInformation update
```

---

## 5. Supporting Domains Architecture

### 5.1 Layer Structure

```mermaid
graph TD
  subgraph CORE["🔷 MAIN JOURNEY"]
    PI2[Payment\nInitiation]
    OM2[Order\nManagement]
    PP2[Payment\nProcessing]
    CL2[Clearing]
    SE2[Settlement]
  end

  subgraph CPM["👤 Customer & Product Management"]
    CAM[Customer Accounts\nManagement]
    CAGM[Customer Agreement\nManagement]
    CSI[Customer Support\n& Investigations]
    MM[Mandate\nManagement]
    NM[Notification\nManagement]
  end

  subgraph DAIM["📊 Data, Analytics & Information Mgmt"]
    DIM[Data & Information\nManagement]
    DAR[Data Analytics\n& Reporting]
    DM[Document\nManagement]
    PSR[Payment Services\nReporting]
  end

  subgraph FTS["💰 Financial & Treasury Services"]
    CB[Customer\nBilling]
    FX[Foreign Exchange\nManagement]
    FR[Financial\nReporting]
    PAR[Payments Accounts\nReporting]
    REC[Reconciliation]
  end

  subgraph IPI["🌐 Inter-PSP Interactions"]
    CNM[Correspondent Network\nManagement]
    LM[Liquidity\nManagement]
    MIG[Market Infrastructure\nGateway]
    IPII[PSP Inter-PSP\nInvestigations]
    RM[Risk\nManagement]
    IPCB[Inter-PSP Charging\n& Billing]
    SP[Swift\nProcessing]
  end

  subgraph RFC["🛡️ Risk, Fraud & Compliance"]
    AA[Authentication &\nAuthorisation]
    FM[Fraud\nManagement]
    RSM[Regulatory Sanctions\nManagement]
    TM[Transaction Monitoring\nAML]
    VOP[Verification\nof Payee]
    CM[Client Monitoring\nKYC]
  end

  subgraph COM["🏷️ Commercial"]
    PM[Product\nManagement]
    NIC[NFRs & Integrity\nChecks]
    PS[Payment\nSales]
  end

  subgraph PINIT["🔗 Payment Initiation Support"]
    ARP[Accounts Receivable\nProcessing]
    APP[Accounts Payable\nProcessing]
    TCM[Treasury & Cash\nManagement]
    MMP[Mandate Management\nProcessing]
    DDPN[Direct Debit\nPre-Notification]
  end

  CPM --> CORE
  DAIM --> CORE
  FTS --> CORE
  IPI --> CORE
  RFC --> CORE
  COM --> CORE
  PINIT --> CORE
```

### 5.2 Supporting Domain — Main Journey Mapping

```
LAYER                          SUPPORTS JOURNEY DOMAINS
─────────────────────────────────────────────────────────────────────
Customer & Product Mgmt  ───►  Order Management, Payment Processing
Data, Analytics & Info   ───►  All journey domains (cross-cutting)
Financial & Treasury     ───►  Payment Processing, Settlement
Inter-PSP Interactions   ───►  Clearing, Settlement, Routing
Risk, Fraud & Compliance ───►  Order Management, Payment Processing
Commercial               ───►  Payment Initiation, Order Management
Payment Initiation Spt   ───►  Payment Initiation, Order Management
```

### 5.3 High-Connectivity Hubs

The following domains / functions are structural hubs in the graph (highest in + out degree):

| Function | Out | In | Type | Layer / Domain |
|---|---|---|---|---|
| Order Validations | 11 | 10 | Journey | Order Management |
| Payment Order Lifecycle Control | 11 | 7 | Journey | Order Management |
| **Customer Accounts Management** | 10 | 5 | Support | Customer & Product Mgmt |
| Data & Information Management | 8 | 21 | Support | Data, Analytics & Info |
| Order Registration | 8 | 10 | Journey | Order Management |
| Payment Type Determination | 8 | 8 | Journey | Order Management |
| NFRs and Integrity Checks | 8 | 7 | Support | Commercial |
| Payment Instruction Capture | 8 | 6 | Journey | Payment Initiation |
| Risk Management | 8 | 1 | Support | Inter-PSP Interactions |
| Product Management | 7 | 13 | Support | Commercial |
| Liquidity Management | 7 | 10 | Support | Inter-PSP Interactions |
| Status Reporting | 6 | 17 | Journey | Order Management |
| Settlement Confirmation | 6 | 14 | Journey | Settlement |

---

## 6. Information Object Model

### 6.1 Core Object Hierarchy

```
InformationObject
├── PaymentInstruction         Customer-originated instruction (pre-order)
├── PaymentOrder               Authoritative internal order (registered → released)
├── PaymentTransaction         Execution-level transaction (processing → clearing)
├── SettlementInstruction      Request to execute settlement at MI
├── AccountInformation         Balances, reservations, posting results
├── Mandate                    SDD authorization artifact (SEPA pain.008)
├── AgreementAndConsent        Contractual terms, limits, TPP consents (PSD2)
├── StatusInformation          Lifecycle statuses, ACKs, customer-facing views
├── ReferenceData              BICs, calendars, routing dirs, scheme rules
├── RiskDecision               Fraud, sanctions, VoP, mandate, auth decisions
├── Notification               Pre-notifications, alerts, confirmations
├── ReportArtifact             Regulatory, financial, operational reports
├── DocumentArtifact           Mandates, agreements, archived records
└── OperationalArtifact        Cut-off signals, batch files, queue state
```

### 6.2 Payment Order Lifecycle States

```
REGISTERED ──► ENRICHED ──► VALIDATED ──► FRAUD-CHECKED
                                               │
                                               ▼
                                          AUTHORISED ──► APPROVED
                                                              │
                                                              ▼
                                                    SCHEDULED ──► RELEASED
                                                                       │
                                                                       ▼
                                                               IN-PROCESSING
                                                                       │
                                                                       ▼
                                                              SETTLED / REJECTED
```

---

## 7. Scheme Coverage Matrix

| Supporting Domain | SCT | SCT Inst | SDD | Cross Border | RTGS |
|---|:---:|:---:|:---:|:---:|:---:|
| Customer Accounts Management | ✅ | ✅ | ✅ | ✅ | — |
| Customer Agreement Management | ✅ | ✅ | ✅ | ✅ | — |
| Customer Support & Investigations | ✅ | ✅ | ✅ | ✅ | — |
| **Mandate Management** | ❌ | ❌ | ✅ | ❌ | — |
| Notification Management | ✅ | ✅ | ✅ | ✅ | — |
| Data & Information Management | ✅ | ✅ | ✅ | ✅ | — |
| Data Analytics & Reporting | ✅ | ✅ | ✅ | ✅ | — |
| Liquidity Management | ✅ | ✅ | ✅ | ✅ | — |
| Market Infrastructure Gateway | ✅ | ✅ | ✅ | ✅ | — |
| Correspondent Network Management | ✅ | ✅ | ✅ | ✅ | — |
| Authentication & Authorisation | ✅ | ✅ | ✅ | ✅ | — |
| Fraud Management | ✅ | ✅ | ✅ | ✅ | — |
| Financial Reporting | ✅ | ✅ | ✅ | ✅ | — |
| Foreign Exchange Management | ✅ | ✅ | ✅ | ✅ | — |
| Customer Billing | ✅ | ✅ | ✅ | ✅ | — |
| NFRs and Integrity Checks | ✅ | ✅ | ✅ | ✅ | — |

> ✅ Applicable | ❌ Not Applicable | — Not assessed

---

## 8. Knowledge Graph Architecture

### 8.1 File Structure

```
Payment Reference Architecture/
│
├── pra_core_ontology.ttl          # OWL ontology — classes, properties, metamodel
├── pra_instances.ttl              # All instance data (domains, functions, rules, activities)
├── pra_combined.ttl               # Convenience import of ontology + instances
├── pra_ontology_notes.md          # Modelling decisions, SPARQL starters, backlog
│
├── pra_graphdb_package/
│   ├── pra_graphdb_bundle.trig    # Named-graph TriG bundle for GraphDB import
│   ├── pra_graphdb_combined.ttl   # GraphDB-optimised combined TTL
│   ├── pra_graphdb_core.ttl       # Core ontology for GraphDB
│   ├── pra_graphdb_instances.ttl  # Instances for GraphDB
│   ├── pra_graphdb_shapes.ttl     # SHACL validation shapes
│   ├── pra_graphdb_queries.rq     # SPARQL query library
│   ├── pra_graphdb_README.md      # GraphDB setup instructions
│   ├── pra_graphdb_sanity_check.txt
│   └── rewrite_pra_namespace.py   # Namespace migration utility
│
└── V2/
    ├── pra_payments_ontology.ttl      # V2 extended ontology (ISO 20022 ready)
    ├── pra_payments_graph.ttl         # V2 full graph (Turtle)
    ├── pra_payments_graph.jsonld      # V2 full graph (JSON-LD)
    ├── pra_payments_shacl.ttl         # V2 SHACL shapes
    ├── pra_payments_sample_queries.rq # V2 SPARQL query library
    ├── pra_payments_edge_list.csv     # 424 function links (tabular)
    ├── pra_payments_function_catalog.csv
    ├── pra_payments_information_objects.csv
    ├── pra_payments_graph_overview.mmd
    └── pra_payments_asset_report.md
```

### 8.2 Named Graph Structure

```
┌─────────────────────────────────────────────────────────────┐
│                  KNOWLEDGE GRAPH STRUCTURE                   │
├─────────────────────────────┬───────────────────────────────┤
│ https://example.org/pra     │ Ontology / schema graph        │
│ https://example.org/pra/data│ Instance data graph            │
├─────────────────────────────┼───────────────────────────────┤
│  Future:                    │                               │
│  .../client/acme            │ Client-specific overlay graph  │
│  .../v2/data                │ Next version instance graph    │
└─────────────────────────────┴───────────────────────────────┘
```

### 8.3 Ontology Namespaces

| Prefix | Namespace | Purpose |
|---|---|---|
| `pra:` | `https://example.org/pra#` | Ontology terms (classes, properties) |
| `prai:` | `https://example.org/pra/instance/` | All instance IRIs |
| `rdfs:` | `http://www.w3.org/2000/01/rdf-schema#` | Labels, comments |
| `owl:` | `http://www.w3.org/2002/07/owl#` | OWL constructs |
| `dcterms:` | `http://purl.org/dc/terms/` | Description, dates |
| `prov:` | `http://www.w3.org/ns/prov#` | Provenance (`wasDerivedFrom`) |
| `skos:` | `http://www.w3.org/2004/02/skos/core#` | Alt labels, concept links |
| `xsd:` | `http://www.w3.org/2001/XMLSchema#` | Typed literals |

### 8.4 Key SPARQL Query Patterns

#### Find all supporting domains critical for a scheme
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?domain ?scheme WHERE {
  ?d a pra:SupportingDomain ;
     rdfs:label ?domain ;
     pra:hasApplicabilityAssessment ?a .
  ?a pra:forScheme/rdfs:label ?scheme ;
     pra:hasStatus pra:Critical .
} ORDER BY ?domain
```

#### Find all rules mentioning PSD2
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX dcterms: <http://purl.org/dc/terms/>

SELECT ?domain ?ruleText WHERE {
  ?d a pra:SupportingDomain ;
     rdfs:label ?domain ;
     pra:governedBy ?rule .
  ?rule dcterms:description ?ruleText .
  FILTER(CONTAINS(LCASE(STR(?ruleText)), "psd2"))
} ORDER BY ?domain
```

#### Find supporting domains that reinforce Settlement Confirmation
```sparql
PREFIX pra: <https://example.org/pra#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?supportingDomain WHERE {
  ?sd a pra:SupportingDomain ;
      rdfs:label ?supportingDomain ;
      pra:supportsFunction ?f .
  ?f rdfs:label "Settlement Confirmation" .
} ORDER BY ?supportingDomain
```

---

## 9. Deployment Architecture

### 9.1 Component View

```
┌─────────────────────────────────────────────────────────────────────┐
│                       PRA DEPLOYMENT STACK                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────┐     ┌────────────────────┐                    │
│  │  Source Files    │     │  VS Code Workspace  │                    │
│  │  (.ttl .rq .csv) │────►│  + GitHub Repo      │                    │
│  └──────────────────┘     └────────────────────┘                    │
│           │                                                          │
│           ▼                                                          │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                  GraphDB Triple Store                         │   │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐  │   │
│  │  │ Ontology Graph │  │ Instance Graph │  │ Client Overlay │  │   │
│  │  │ (schema)       │  │ (data)         │  │ Graph (future) │  │   │
│  │  └────────────────┘  └────────────────┘  └────────────────┘  │   │
│  │          SPARQL Endpoint  /  SHACL Validation                 │   │
│  └──────────────────────────────────────────────────────────────┘   │
│           │                                                          │
│           ▼                                                          │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │             Query & Reporting Layer                           │   │
│  │   SPARQL queries (.rq)   │   JSON-LD export   │  CSV export   │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### 9.2 GraphDB Import Order

1. Load `pra_graphdb_core.ttl` into named graph `https://example.org/pra`
2. Load `pra_graphdb_instances.ttl` into named graph `https://example.org/pra/data`
3. Load `pra_graphdb_shapes.ttl` for SHACL validation
4. Alternatively: import `pra_graphdb_bundle.trig` as a single TriG bundle (all named graphs in one file)

### 9.3 SHACL Shapes Summary

| Shape | Constraint |
|---|---|
| `pra:BusinessFunctionShape` | Requires `rdfs:label`, `dcterms:description`, `pra:sourceFile`, `pra:sourceSheet`, `pra:sourceRow` |
| `pra:PaymentJourneyFunctionShape` | Requires exactly 1 `pra:hasDomain` and exactly 1 phase |
| `pra:SupportingFunctionShape` | Requires exactly 1 `pra:hasLayer` |
| `pra:InformationObjectShape` | Requires at least 1 `rdfs:label` |

---

## 10. Governance Model

### 10.1 Modelling Status Tags

Every instance carries `pra:modellingStatus` with one of:

| Status | Meaning |
|---|---|
| `canonical` | Agreed, stable element from the slide deck taxonomy |
| `workbook-derived` | Derived from workbook; mapped to canonical where possible |
| `editorial-note` | Backlog item, editorial instruction, or renaming suggestion — NOT in production graph |

### 10.2 Operational Contexts

| Context | IRI | Description |
|---|---|---|
| Payment User Context | `prai:paymentUserContext` | PSU-facing channel zone |
| Channel Interface | `prai:channelInterface` | API / digital channel boundary |
| PSP Context | _(implicit)_ | Internal PSP processing zone |
| Inter-PSP Context | `prai:interPspInteractions` layer | Correspondent and MI connectivity zone |

### 10.3 Provenance Pattern

All instances use `prov:wasDerivedFrom` to link to the source knowledge asset:

```turtle
prai:customerAccountsManagement
    prov:wasDerivedFrom prai:supportingDomainsWorkbook .

prai:clearingOutgoingInstructionProcessing
    prov:wasDerivedFrom prai:productDevelopmentPresentation .
```

---

## 11. Extension Roadmap

### Priority Extensions

| Extension | Description | Impact |
|---|---|---|
| **Standard References** | Link elements to PSD2/PSD3, ISO 20022, SEPA rulebooks, SWIFT | Compliance traceability |
| **Dependency Relations** | Explicit `pra:dependsOn` between journey functions | Impact analysis |
| **Versioning / Validity Intervals** | `dcterms:valid`, `owl:versionInfo` per element | Future-state modelling |
| **Event Model** | `PaymentEvent`, `StatusEvent`, `FraudAlert`, `SettlementEvent` classes | Runtime instantiation |
| **Identifier Model** | `PaymentInstructionId`, `EndToEndId`, `MandateId` | Transaction-level KG |
| **Party Model** | `Debtor`, `Creditor`, `PSP`, `TPP`, `BeneficiaryBank` roles | Counterparty graph |
| **Decision Model** | Separate `FraudDecision`, `SanctionsDecision`, `VoPResult` classes | Control evidence |
| **Message Model** | ISO 20022 message types, versions, transport metadata | Schema alignment |
| **SLA / Cut-off Model** | `CutOffWindow`, `ServiceWindow`, `OperatingCalendar` | SLA monitoring |
| **Case Management** | `InvestigationCase`, `DisputeCase`, `ResolutionOutcome` | Operations support |
| **Requirements Layer** | `Requirement`, `Control`, `Decision`, `Template` | Agentic requirement gen |
| **Client Overlays** | Separate named graph per client | IP protection |

### Recommended Normalization Actions

| Source Label | Canonical Label | Reason |
|---|---|---|
| Business Activity Monotoring | Business Activity Monitoring | Misspelling |
| Payment Message Formatiing | Payment Message Formatting | Misspelling |
| Settlement Preperation | Settlement Preparation | Misspelling |
| Settlement Excecution | Settlement Execution | Misspelling |
| Reconcilliation | Reconciliation | Misspelling |
| `Product Management ` | Product Management | Trailing whitespace |

---

*Generated from `pra_core_ontology.ttl`, `pra_instances.ttl`, and `V2/pra_payments_asset_report.md`.*  
*Repository: [KishoreKaranam/payment-reference-architecture](https://github.com/KishoreKaranam/payment-reference-architecture)*
