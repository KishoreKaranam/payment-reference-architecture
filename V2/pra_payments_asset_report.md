# PRA Payments Ontology and Knowledge Graph Assets
## 1. Source Understanding
The two attached workbooks describe a function-centric operating model for a Payment Service Provider (PSP): the end-to-end **Payment Journey** from initiation through settlement, and the **Supporting domains** that provide customer/account, risk/compliance, data/reporting, treasury, inter-PSP, commercial, and upstream payment-initiation support. The material is strongest as a **capability map with inputs, outputs, rules, conditions, and cross-domain dependencies**, rather than as a message schema or an event log.
Across both workbooks, the extracted graph includes **42 payment journey functions**, **35 supporting functions**, **5 journey domains**, **7 supporting layers**, **259 unique information objects**, and **424 traceable directed function links**.
## 2. Source Coverage
| File                                                | Sheet              | Rows Modeled   | Top-level groups                                                                                                                                                                               | Columns used                                                                                                                                                      | Notes                                                                                                        |
|:----------------------------------------------------|:-------------------|:---------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------|
| PRA Functional descriptions Payments Journey.xlsx   | Payment Journey    | 2-43           | Payment Initiation, Order Management, Payment Processing, Clearing, Settlement                                                                                                                 | Domain, Function, Description, Purpose, Key Activities, Rules, Phase, Applicable Scheme type, Inputs, Outputs, Pre-conditions, Post-conditons, dependency columns | Dependency order column reviewed as documentary evidence; explicit edge columns normalized into graph links. |
| PRA Functional descriptions Supporting domains.xlsx | Supporting domains | 2-36           | Customer & Product Management, Data, Analytics and Information Management, Financial and Treasury Services, Inter PSP Interactions, Risk, Fraud and Compliance, Commercial, Payment Initiation | Layer, Function, Description, Purpose, Key Activities, Rules, Applicable Scheme type, Inputs, Outputs, Pre-conditions, Post-conditons, dependency columns         | Cross-links to journey and supporting functions normalized into graph links.                                 |

### Important source themes used
- Payment initiation and customer consent
- Order registration, enrichment, validation, fraud, authorization, approval, and lifecycle control
- Processing orchestration, reference data, reservation, charging, routing, message formatting, and exception handling
- Clearing netting, settlement preparation, execution, and confirmation
- Customer account, mandate, agreement/consent, notification, and investigation support
- Risk/compliance controls including authentication, fraud, sanctions, AML, KYC, and verification of payee
- Data governance, reporting, reconciliation, liquidity, FX, and inter-PSP connectivity

### Low-confidence / partial extraction notes
- **Payment Journey row 26:** Inputs/Outputs contain trailing conjunctions: "Individual Payment Orders or", "Payment Batches or"; interpreted as labels without trailing "or".
- **Payment Journey row 28:** Output "Reserved Funds or" interpreted as "Reserved Funds".
- **Payment Journey column "Dependencies in Payment Journey":** Column contains mixed free-text sequencing notes and was treated as documentary evidence rather than normalized graph edges.
- **Applicable Scheme type columns:** Cells mix controlled values with explanatory notes, so the ontology keeps both normalized scheme links and the original raw text.

## 3. Proposed Domain Model
### Business interpretation
The source is best modeled with two interlocking layers:
1. a **capability layer** containing journey and supporting functions, and
2. an **information-object layer** containing payment instructions, payment orders, transactions, settlement artifacts, mandates, account artifacts, status artifacts, and decisions/results.

The main lifecycle is:
`Payment Instruction -> Payment Order -> Payment Transaction -> Clearing Position / Settlement Instruction -> Settlement Confirmation -> Status / Notification / Reporting`.

The functions do not only form a sequence; they also form a **control network** where supporting functions provide validation rules, account context, consent/mandate evidence, fraud and sanctions decisions, routing/reference data, liquidity readiness, reporting, and investigation support.

### Key concepts
| Concept               | Definition                                                                                                                                          | Primary source evidence                                                                                                                                                 |
|:----------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PaymentInstruction    | Customer-originated instruction captured and validated through a channel before formal registration as a payment order.                             | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 2-5                                                                                          |
| PaymentOrder          | Authoritative internal payment order with lifecycle states such as registered, enriched, validated, authorised, approved, scheduled, and released.  | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 8-20                                                                                         |
| PaymentTransaction    | Execution-level transaction derived from released orders and processed through orchestration, routing, clearing, and settlement.                    | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 22-36                                                                                        |
| SettlementInstruction | Instruction/request used to execute settlement and receive settlement confirmation.                                                                 | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 39-42                                                                                        |
| AccountInformation    | Account status, balances, reservation results, and postings used for validation, reservation, settlement, and reporting.                            | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 2; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / row 28          |
| Mandate               | Direct debit authorization artifact and lifecycle object used for SDD validation and authorization.                                                 | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 5; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 13-14      |
| AgreementAndConsent   | Customer-specific contractual rules, limits, fees, preferences, and TPP consents applied during validation and charging.                            | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 3                                                                                        |
| StatusInformation     | Lifecycle statuses, status events, acknowledgements, and customer-facing status views.                                                              | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 6, 21, 42; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 9  |
| ReferenceData         | BICs, calendars, routing directories, scheme rules, and format metadata used across determination, enrichment, validation, formatting, and routing. | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 24-27, 32-33                                                                                 |
| RiskDecision          | Fraud, sanctions, mandate, authorization, and payee-verification decisions that gate execution.                                                     | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 12-15; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 28-33 |
| Notification          | Operational or customer-facing communication such as pre-notifications, status notifications, and exception notifications.                          | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 6; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 6, 21, 42  |
| ReportArtifact        | Operational, regulatory, financial, and customer-facing reports, dashboards, statements, and submissions.                                           | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 7-10, 13-15                                                                             |

### Core relationships
| Source Concept              | Relationship                              | Target Concept                                         | Evidence                                                                                                                                                                   |
|:----------------------------|:------------------------------------------|:-------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PaymentInstruction          | is submitted as / transformed into        | PaymentOrder                                           | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 4-8                                                                                             |
| PaymentOrder                | is classified, enriched, and validated by | Order Management functions                             | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 8-15                                                                                            |
| PaymentOrder                | is released into                          | Processing path / PaymentTransaction                   | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 16-23                                                                                           |
| PaymentTransaction          | is formatted and routed as                | Payment message                                        | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 32-33                                                                                           |
| PaymentTransaction          | is cleared and prepared for               | SettlementInstruction                                  | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 37-40                                                                                           |
| SettlementExecution         | produces                                  | SettlementConfirmation and ledger/balance updates      | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 41-42; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 13-15    |
| SupportingFunction          | depends on / provides to                  | JourneyFunction                                        | Dependency columns across both workbooks                                                                                                                                   |
| CustomerAgreement / Consent | constrains                                | Validation, charging, and TPP-initiated actions        | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 3                                                                                           |
| Mandate                     | supports                                  | Order validations and authorisation for SDD            | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 5; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 13-14         |
| StatusInformation           | feeds                                     | Tracking, notifications, investigations, and reporting | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 6, 21, 42; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 6-10 |

### Important attributes for implementation
| Entity                 | Recommended attributes                                                                  | Use                                  |
|:-----------------------|:----------------------------------------------------------------------------------------|:-------------------------------------|
| BusinessFunction       | label, normalizedName, descriptionText, purposeText, sourceFile, sourceSheet, sourceRow | Traceable function catalog           |
| PaymentJourneyFunction | hasDomain, hasPhase, appliesToSchemeType                                                | Lifecycle and scope                  |
| SupportingFunction     | hasLayer, appliesToSchemeType                                                           | Capability layering                  |
| InformationObject      | label, altLabel, rdf:type                                                               | Reusable input/output catalog        |
| FunctionLink           | fromFunction, toFunction, relationNote, sourceColumn, confidenceScore                   | Traceable dependency/provision edges |

## 4. Ontology Assets
### Proposed namespaces / prefixes
| Prefix   | Namespace                                  | Purpose                      |
|:---------|:-------------------------------------------|:-----------------------------|
| pra:     | https://example.org/pra/payments#          | Ontology terms               |
| prafn:   | https://example.org/pra/payments/function/ | Function instances           |
| prad:    | https://example.org/pra/payments/domain/   | Journey domain instances     |
| pral:    | https://example.org/pra/payments/layer/    | Supporting layer instances   |
| prap:    | https://example.org/pra/payments/phase/    | Lifecycle phase instances    |
| pras:    | https://example.org/pra/payments/scheme/   | Scheme instances             |
| prai:    | https://example.org/pra/payments/info/     | Information object instances |

> Replace the example.org namespace with the project-owned namespace before production use.

### Class hierarchy
```text
BusinessFunction
├── PaymentJourneyFunction
└── SupportingFunction

InformationObject
├── PaymentInstruction
├── PaymentOrder
├── PaymentTransaction
├── SettlementInstruction
├── AccountInformation
├── Mandate
├── Notification
├── ReferenceData
├── StatusInformation
├── DecisionArtifact
├── FinancialArtifact
├── ReportArtifact
├── DocumentArtifact
└── OperationalArtifact

Condition
├── Precondition
└── Postcondition

FunctionLink
├── FunctionDependency
└── FunctionProvision
```

### Object properties
| Property                          | Domain -> Range                          | Purpose                                                           |
|:----------------------------------|:-----------------------------------------|:------------------------------------------------------------------|
| pra:hasDomain                     | PaymentJourneyFunction -> Domain         | Assigns each journey function to exactly one journey domain.      |
| pra:hasLayer                      | SupportingFunction -> SupportingLayer    | Assigns each supporting function to exactly one supporting layer. |
| pra:hasPhase                      | PaymentJourneyFunction -> LifecyclePhase | Captures the source phase.                                        |
| pra:appliesToSchemeType           | BusinessFunction -> SchemeType           | Captures scheme applicability.                                    |
| pra:dependsOnFunction             | BusinessFunction -> BusinessFunction     | Generic dependency edge.                                          |
| pra:providesToFunction            | BusinessFunction -> BusinessFunction     | Generic provision edge.                                           |
| pra:consumesInformationObject     | BusinessFunction -> InformationObject    | Input usage.                                                      |
| pra:producesInformationObject     | BusinessFunction -> InformationObject    | Output production.                                                |
| pra:hasActivity                   | BusinessFunction -> Activity             | Key activity decomposition.                                       |
| pra:governedByRule                | BusinessFunction -> BusinessRule         | Rule linkage.                                                     |
| pra:hasPrecondition               | BusinessFunction -> Precondition         | Pre-execution gate.                                               |
| pra:hasPostcondition              | BusinessFunction -> Postcondition        | Post-execution outcome.                                           |
| pra:fromFunction / pra:toFunction | FunctionLink -> BusinessFunction         | Traceable relation-node pattern for graph edges.                  |

### Datatype properties
| Property                                         | Purpose                                                      |
|:-------------------------------------------------|:-------------------------------------------------------------|
| pra:descriptionText                              | Function description from sheet                              |
| pra:purposeText                                  | Purpose text from sheet                                      |
| pra:sourceFile / pra:sourceSheet / pra:sourceRow | Source traceability                                          |
| pra:sourceColumn                                 | Column used for link extraction                              |
| pra:schemeScopeNote                              | Raw scheme applicability text                                |
| pra:normalizedName                               | Corrected canonical name where the source has a typo/variant |
| pra:relationNote                                 | Qualifying note from dependency/provision text               |
| pra:confidenceScore                              | Normalization confidence for referenced function names       |

### Controlled vocabularies
| Vocabulary        | Values                                                                                                                                                                                         | Source                                                                                                            |
|:------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------|
| Journey domains   | Payment Initiation, Order Management, Payment Processing, Clearing, Settlement                                                                                                                 | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / column A                                    |
| Supporting layers | Customer & Product Management, Data, Analytics and Information Management, Financial and Treasury Services, Inter PSP Interactions, Risk, Fraud and Compliance, Commercial, Payment Initiation | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / column A                               |
| Lifecycle phases  | Control, Execution, Initiation, Intake, Orchestration, Post-Execution, Preparation                                                                                                             | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / column G (normalized from source spellings) |
| Scheme types      | AllPaymentTypes, SCT, SCTInst, SDD, SDDCore, SDDB2B, RTGS, CrossBorder, CreditBasedPaymentInstrument                                                                                           | Normalized from Applicable Scheme type columns                                                                    |

### SHACL constraints included
| Shape                           | Constraint summary                                                  |
|:--------------------------------|:--------------------------------------------------------------------|
| pra:BusinessFunctionShape       | Requires label, descriptionText, sourceFile, sourceSheet, sourceRow |
| pra:PaymentJourneyFunctionShape | Requires exactly one domain and exactly one phase                   |
| pra:SupportingFunctionShape     | Requires exactly one layer                                          |
| pra:InformationObjectShape      | Requires at least one label                                         |

## 5. Knowledge Graph Assets
### Instance coverage
| Asset                         |   Count |
|:------------------------------|--------:|
| Journey function instances    |      42 |
| Supporting function instances |      35 |
| Domain instances              |       5 |
| Layer instances               |       7 |
| Phase instances               |       7 |
| Scheme instances              |       9 |
| Information object instances  |     259 |
| Function link instances       |     424 |
| Activity nodes                |     381 |
| Rule nodes                    |     197 |
| Precondition nodes            |     109 |
| Postcondition nodes           |      93 |

### Main flow diagram (Mermaid)
```mermaid
flowchart LR
  subgraph PI[Payment Initiation]
    PIC[Payment Instruction Capture] --> PIV[Payment Instruction Validation]
    PIV --> PRC[Review & Confirmation]
    PRC --> PIS[Instruction Submission]
    SRP[Status Reporting] --> PST[Payment Status Tracking]
  end

  subgraph OM[Order Management]
    OR[Order registration] --> PTD[Payment Type Determination]
    PTD --> OE[Order Enrichment]
    OE --> RC[Reachability checks]
    RC --> OV[Order validations]
    OV --> FC[Fraud Check]
    FC --> AH[Authorisation Handling]
    AH --> OA[Order Approval]
    OA --> POLC[Payment Order Lifecycle control]
    POLC --> IPR[Internal Payments Routing]
    POLC --> OS[Order Scheduling]
    OR --> SRP
    OV --> SRP
    POLC --> SRP
  end

  PIS --> OR
  IPR --> DPT

  subgraph PP[Payment Processing]
    DPT[Determination of process type] --> WO[Workflow Orchestration]
    WO --> AR[Account Reservation]
    AR --> CH[Charging]
    WO --> PMF[Payment Message Formatting]
    PMF --> PRE[Payment Routing Engine]
  end

  subgraph C[Clearing]
    PRE --> IIPV[Incoming Instruction Processing & Validation]
    IIPV --> CPN[Clearing Processing (Netting)]
    CPN --> SP[Settlement Preparation]
    SP --> OTP[Outgoing Transaction Processing]
  end

  subgraph S[Settlement]
    OTP --> ISI[Incoming Settlement Instruction]
    ISI --> SE[Settlement Execution]
    SE --> SC[Settlement Confirmation]
  end

  SC --> SRP
  SRP --> PST

```

### Example Turtle fragment
```turtle
@prefix pra: <https://example.org/pra/payments#> .
@prefix prafn: <https://example.org/pra/payments/function/> .
@prefix prad: <https://example.org/pra/payments/domain/> .
@prefix prap: <https://example.org/pra/payments/phase/> .
@prefix prai: <https://example.org/pra/payments/info/> .

prafn:payment-instruction-capture
  a pra:BusinessFunction, pra:PaymentJourneyFunction ;
  rdfs:label "Payment Instruction Capture" ;
  pra:hasDomain prad:payment-initiation ;
  pra:hasPhase prap:initiation ;
  pra:consumesInformationObject prai:user-input, prai:beneficiary-data, prai:account-selection ;
  pra:producesInformationObject prai:draft-payment-instruction .

prafn:payment-instruction-validation-channel-level
  a pra:BusinessFunction, pra:PaymentJourneyFunction ;
  rdfs:label "Payment Instruction Validation (channel level)" ;
  pra:dependsOnJourneyFunction prafn:payment-instruction-capture ;
  pra:consumesInformationObject prai:draft-payment-instruction ;
  pra:producesInformationObject prai:validated-payment-instruction .

```

### Diagram-ready relationship list
| From                                           | Relation                     | To                                             | Note                                              | Sheet           |   Row |
|:-----------------------------------------------|:-----------------------------|:-----------------------------------------------|:--------------------------------------------------|:----------------|------:|
| Payment Instruction Capture                    | providesToJourneyFunction    | Payment Instruction Validation (channel level) | provides reference to (draft payment instruction) | Payment Journey |     2 |
| Payment Instruction Capture                    | dependsOnSupportingFunction  | Authentication and Authorisation               | requires decision from                            | Payment Journey |     2 |
| Payment Instruction Capture                    | dependsOnSupportingFunction  | Product Management                             | requires product configuration from               | Payment Journey |     2 |
| Payment Instruction Capture                    | providesToSupportingFunction | Data & Information Management                  | provides data to                                  | Payment Journey |     2 |
| Payment Instruction Capture                    | providesToSupportingFunction | Fraud Management                               | provides event to (initiation intent)             | Payment Journey |     2 |
| Payment Instruction Capture                    | providesToSupportingFunction | Accounts Payable Processing                    | provides input structure to                       | Payment Journey |     2 |
| Payment Instruction Capture                    | providesToSupportingFunction | Treasury and Cash Management                   | provides initiation intent to                     | Payment Journey |     2 |
| Payment Instruction Capture                    | providesToSupportingFunction | Data & Information Management                  | provides raw instruction data to                  | Payment Journey |     2 |
| Payment Instruction Validation (channel level) | dependsOnJourneyFunction     | Payment Instruction Capture                    | requires output from                              | Payment Journey |     3 |
| Payment Instruction Validation (channel level) | providesToJourneyFunction    | Payment Instruction Review & Confirmation      | provides reference to (validated instruction)     | Payment Journey |     3 |
| Payment Instruction Validation (channel level) | dependsOnSupportingFunction  | Product Management                             | requires format and limit rules from              | Payment Journey |     3 |
| Payment Instruction Validation (channel level) | dependsOnSupportingFunction  | NFRs and Integrity Checks                      | requires validation rules from                    | Payment Journey |     3 |
| Payment Instruction Validation (channel level) | providesToSupportingFunction | Data & Information Management                  | provides validated data to                        | Payment Journey |     3 |
| Payment Instruction Validation (channel level) | providesToSupportingFunction | Accounts Payable Processing                    | provides validated payable data to                | Payment Journey |     3 |
| Payment Instruction Review & Confirmation      | dependsOnJourneyFunction     | Payment Instruction Validation (channel level) | requires output from                              | Payment Journey |     4 |
| Payment Instruction Review & Confirmation      | providesToJourneyFunction    | Payment Instruction Submission                 | provides state to (confirmed instruction)         | Payment Journey |     4 |
| Payment Instruction Review & Confirmation      | dependsOnSupportingFunction  | Authentication and Authorisation               | requires step‑up decision from                    | Payment Journey |     4 |
| Payment Instruction Review & Confirmation      | providesToSupportingFunction | Document Management                            | provides confirmation artefact to                 | Payment Journey |     4 |
| Payment Instruction Submission                 | dependsOnJourneyFunction     | Payment Instruction Review & Confirmation      | requires decision from                            | Payment Journey |     5 |
| Payment Instruction Submission                 | providesToJourneyFunction    | Order registration                             | provides reference to (payment order raw)         | Payment Journey |     5 |

Full edge list: `pra_payments_edge_list.csv`.

### High-connectivity hubs
| Function                          |   Outgoing links |   Incoming links | Type    | Domain/Layer                               |
|:----------------------------------|-----------------:|-----------------:|:--------|:-------------------------------------------|
| Order validations                 |               11 |               10 | Journey | Order Management                           |
| Payment Order Lifecycle control   |               11 |                7 | Journey | Order Management                           |
| Customer Accounts Management      |               10 |                5 | Support | Customer & Product Management              |
| Data & Information Management     |                8 |               21 | Support | Data, Analytics and Information Management |
| Order registration                |                8 |               10 | Journey | Order Management                           |
| Payment Type Determination        |                8 |                8 | Journey | Order Management                           |
| NFRs and Integrity Checks         |                8 |                7 | Support | Commercial                                 |
| Payment Instruction Capture       |                8 |                6 | Journey | Payment Initiation                         |
| Risk Management                   |                8 |                1 | Support | Inter PSP Interactions                     |
| Product Management                |                7 |               13 | Support | Commercial                                 |
| Liquidity Management              |                7 |               10 | Support | Inter PSP Interactions                     |
| Account Switching service         |                7 |                1 | Journey | Payment Processing                         |
| Customer Support & Investigations |                6 |               18 | Support | Customer & Product Management              |
| Status Reporting                  |                6 |               17 | Journey | Order Management                           |
| Settlement Confirmation           |                6 |               14 | Journey | Settlement                                 |

### Sample SPARQL queries included
See `pra_payments_sample_queries.rq` for SELECT and CONSTRUCT examples.

## 6. Documentation Assets
### Glossary
| Concept               | Definition                                                                                                                                          | Primary source evidence                                                                                                                                                 |
|:----------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PaymentInstruction    | Customer-originated instruction captured and validated through a channel before formal registration as a payment order.                             | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 2-5                                                                                          |
| PaymentOrder          | Authoritative internal payment order with lifecycle states such as registered, enriched, validated, authorised, approved, scheduled, and released.  | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 8-20                                                                                         |
| PaymentTransaction    | Execution-level transaction derived from released orders and processed through orchestration, routing, clearing, and settlement.                    | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 22-36                                                                                        |
| SettlementInstruction | Instruction/request used to execute settlement and receive settlement confirmation.                                                                 | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 39-42                                                                                        |
| AccountInformation    | Account status, balances, reservation results, and postings used for validation, reservation, settlement, and reporting.                            | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 2; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / row 28          |
| Mandate               | Direct debit authorization artifact and lifecycle object used for SDD validation and authorization.                                                 | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 5; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 13-14      |
| AgreementAndConsent   | Customer-specific contractual rules, limits, fees, preferences, and TPP consents applied during validation and charging.                            | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 3                                                                                        |
| StatusInformation     | Lifecycle statuses, status events, acknowledgements, and customer-facing status views.                                                              | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 6, 21, 42; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 9  |
| ReferenceData         | BICs, calendars, routing directories, scheme rules, and format metadata used across determination, enrichment, validation, formatting, and routing. | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 24-27, 32-33                                                                                 |
| RiskDecision          | Fraud, sanctions, mandate, authorization, and payee-verification decisions that gate execution.                                                     | PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 12-15; PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 28-33 |
| Notification          | Operational or customer-facing communication such as pre-notifications, status notifications, and exception notifications.                          | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / row 6; PRA Functional descriptions Payments Journey.xlsx / Payment Journey / rows 6, 21, 42  |
| ReportArtifact        | Operational, regulatory, financial, and customer-facing reports, dashboards, statements, and submissions.                                           | PRA Functional descriptions Supporting domains.xlsx / Supporting domains / rows 7-10, 13-15                                                                             |

### Function inventories
#### Payment Journey functions
| Domain             | Function                                       | Phase          |   Source Row |
|:-------------------|:-----------------------------------------------|:---------------|-------------:|
| Payment Initiation | Payment Instruction Capture                    | Initiation     |            2 |
| Payment Initiation | Payment Instruction Validation (channel level) | Initiation     |            3 |
| Payment Initiation | Payment Instruction Review & Confirmation      | Initiation     |            4 |
| Payment Initiation | Payment Instruction Submission                 | Initiation     |            5 |
| Payment Initiation | Payment Initiation Acknowledgement & Feedback  | Initiation     |            6 |
| Payment Initiation | Payment Status Tracking                        | Post-Execution |            7 |
| Order Management   | Order registration                             | Intake         |            8 |
| Order Management   | Batch Support                                  | Intake         |            9 |
| Order Management   | Payment Type Determination                     | Preperation    |           10 |
| Order Management   | Order Enrichment                               | Preperation    |           11 |
| Order Management   | Reachability checks                            | Preperation    |           12 |
| Order Management   | Order validations                              | Control        |           13 |
| Order Management   | Fraud Check                                    | Control        |           14 |
| Order Management   | Authorisation Handling                         | Control        |           15 |
| Order Management   | Order Approval                                 | Control        |           16 |
| Order Management   | Internal Payments Routing                      | Orchestration  |           17 |
| Order Management   | Payment Order Lifecycle control                | Orchestration  |           18 |
| Order Management   | Order Scheduling                               | Orchestration  |           19 |
| Order Management   | Payment Order Maintenance                      | Orchestration  |           20 |
| Order Management   | Status Reporting                               | Post-Execution |           21 |
| Payment Processing | Determination of process type                  | Orchestration  |           22 |
| Payment Processing | Workflow Orchestration                         | Excecution     |           23 |
| Payment Processing | Static Data Management                         | Preperation    |           24 |
| Payment Processing | Value Date Determination                       | Preperation    |           25 |
| Payment Processing | Bulking & Debulking                            | Excecution     |           26 |
| Payment Processing | Cut-off times and 24/7 Availability            | Orchestration  |           27 |
| Payment Processing | Account Reservation                            | Excecution     |           28 |
| Payment Processing | Charging                                       | Excecution     |           29 |
| Payment Processing | Revolving Payments Processing                  | Excecution     |           30 |
| Payment Processing | Transaction Exception Handling                 | Post-Execution |           31 |
| Payment Processing | Payment Message Formatiing                     | Excecution     |           32 |
| Payment Processing | Payment Routing Engine                         | Excecution     |           33 |
| Payment Processing | R-transaction Processing                       | Post-Execution |           34 |
| Payment Processing | Business Activity Monotoring                   | Post-Execution |           35 |
| Payment Processing | Account Switching service                      | Excecution     |           36 |
| Clearing           | Incoming Instruction Processing and Validation | Intake         |           37 |
| Clearing           | Clearing Processing (Netting)                  | Excecution     |           38 |
| Clearing           | Settlement Preperation                         | Preperation    |           39 |
| Clearing           | Outgoing Transaction Processing                | Excecution     |           40 |
| Settlement         | Incoming Settlement Instruction                | Intake         |           41 |
| Settlement         | Settlement Excecution                          | Excecution     |           42 |
| Settlement         | Settlement Confirmation                        | Post-Execution |           43 |

#### Supporting functions
| Layer                                      | Function                                 |   Source Row |
|:-------------------------------------------|:-----------------------------------------|-------------:|
| Customer & Product Management              | Customer Accounts Management             |            2 |
| Customer & Product Management              | Customer Agreement Management            |            3 |
| Customer & Product Management              | Customer Support & Investigations        |            4 |
| Customer & Product Management              | Mandate Management                       |            5 |
| Customer & Product Management              | Notification Management                  |            6 |
| Data, Analytics and Information Management | Data & Information Management            |            7 |
| Data, Analytics and Information Management | Data Analytics & Reporting               |            8 |
| Data, Analytics and Information Management | Document Management                      |            9 |
| Data, Analytics and Information Management | Payment Services Reporting               |           10 |
| Financial and Treasury Services            | Customer Billing                         |           11 |
| Financial and Treasury Services            | Foreign Exchange Management              |           12 |
| Financial and Treasury Services            | Financial Reporting                      |           13 |
| Financial and Treasury Services            | Payments Accounts Reporting              |           14 |
| Financial and Treasury Services            | Reconcilliation                          |           15 |
| Inter PSP Interactions                     | Correspondent Network Management         |           16 |
| Inter PSP Interactions                     | Liquidity Management                     |           17 |
| Inter PSP Interactions                     | Market Infrastructure Gateway            |           18 |
| Inter PSP Interactions                     | PSP Inter PSP Investigations             |           19 |
| Inter PSP Interactions                     | Risk Management                          |           20 |
| Inter PSP Interactions                     | PSP Inter-PSP Charging & Billing         |           21 |
| Inter PSP Interactions                     | Swift Processing                         |           22 |
| Risk, Fraud and Compliance                 | Authentication and Authorisation         |           23 |
| Risk, Fraud and Compliance                 | Fraud Management                         |           24 |
| Risk, Fraud and Compliance                 | Regulatory Sanctions Management          |           25 |
| Risk, Fraud and Compliance                 | Transaction Monitoring (AML)             |           26 |
| Risk, Fraud and Compliance                 | Verification of Payee                    |           27 |
| Risk, Fraud and Compliance                 | Client Monitoring (KYC)                  |           28 |
| Commercial                                 | Product Management                       |           29 |
| Commercial                                 | NFRs and Integrity Checks                |           30 |
| Commercial                                 | Payment Sales                            |           31 |
| Payment Initiation                         | Accounts Receivable Processing           |           32 |
| Payment Initiation                         | Accounts Payable Processing              |           33 |
| Payment Initiation                         | Treasury and Cash Management             |           34 |
| Payment Initiation                         | Mandate Management Processing            |           35 |
| Payment Initiation                         | Direct Debit Pre‑Notification Processing |           36 |

### Traceability notes
- Every function instance is tagged with `sourceFile`, `sourceSheet`, and `sourceRow`.
- Every normalized dependency/provision edge is materialized twice: (1) as a direct function-to-function property and (2) as a `FunctionLink` node with source row and source column traceability.
- Key activities, rules, preconditions, and postconditions are emitted as separate nodes linked back to their parent function.
- Information objects are normalized conservatively across label variants; variant spellings/casing are kept as `skos:altLabel` values.

### Assumptions
- Functions are modeled as instances of `BusinessFunction` rather than as OWL classes; the ontology classes describe the metamodel and the graph contains the function catalog.
- The namespace is proposed and not assumed to be the final production namespace.
- When a scheme cell says 'All payment types', the graph links the function to `AllPaymentTypes` and also expands to the main named schemes in the workbook for query convenience.
- Input/output labels were normalized only for obvious formatting artifacts (for example trailing 'or').

### Gaps and ambiguities
- The source describes capabilities and interactions but does not define a canonical event model, message schema, or authoritative business key model.
- Some function names and phase values contain spelling inconsistencies that should be normalized before production publication.
- The 'Dependencies in Payment Journey' column mixes ordering notes with free text and is not machine-clean enough to use as a primary dependency source.
- A few input/output cells appear truncated or stylistically split across lines, so those labels were normalized conservatively.
- The source does not define cardinalities between functions and information objects beyond implicit operational intent.

### Naming and normalization recommendations
| Source label                 | Recommended canonical label   | Reason                                          |
|:-----------------------------|:------------------------------|:------------------------------------------------|
| Business Activity Monotoring | Business Activity Monitoring  | Misspelling in Payment Journey sheet            |
| Payment Message Formatiing   | Payment Message Formatting    | Misspelling in Payment Journey sheet            |
| Settlement Preperation       | Settlement Preparation        | Misspelling in Payment Journey sheet            |
| Settlement Excecution        | Settlement Execution          | Misspelling in Payment Journey sheet            |
| Reconcilliation              | Reconciliation                | Misspelling in Supporting domains sheet         |
| Product Management           | Product Management            | Trailing whitespace in Supporting domains sheet |
| Workflow Orchestration       | Workflow Orchestration        | Trailing whitespace in Payment Journey sheet    |
| Channel metadata             | Channel Metadata              | Case normalization                              |

### Ontology extension proposals
| Extension area        | Recommendation                                                                                                                 |
|:----------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| Event model           | Add classes for PaymentEvent, StatusEvent, FraudAlert, SettlementEvent, and NotificationEvent with timestamps and identifiers. |
| Identifier model      | Add PaymentInstructionId, PaymentOrderId, EndToEndId, MandateId, AccountId, and CaseId classes/properties.                     |
| Party model           | Add Debtor, Creditor, PSP, TPP, BeneficiaryBank, and ComplianceOfficer roles.                                                  |
| Decision model        | Separate ValidationResult, FraudDecision, SanctionsDecision, ConsentDecision, and VoPResult as distinct classes.               |
| Message model         | Add ISO 20022 message types, message versions, channels, and transport/protocol metadata.                                      |
| SLA / cut-off model   | Add explicit SLA, CutOffWindow, ServiceWindow, and OperatingCalendar concepts.                                                 |
| Case management model | Add InvestigationCase, DisputeCase, ExceptionCase, and ResolutionOutcome concepts.                                             |

### Recommended next modeling actions
- Adopt the proposed normalized names and controlled vocabularies, then freeze namespace policy.
- Decide whether the next implementation layer should be RDF-first (ontology/KG) or mapping-first (CSV-to-RDF / API-to-RDF).
- Add an identifier and event model so payment states and transitions can be instantiated transaction-by-transaction.
- Review the information-object catalog and collapse remaining synonyms into a governed glossary.
- Align scheme applicability with a strict controlled vocabulary separate from explanatory notes.
- Optionally map the capability graph to BPMN stages, ISO 20022 message families, or ArchiMate capability/application layers.

