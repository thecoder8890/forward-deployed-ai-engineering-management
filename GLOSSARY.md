# Shared Glossary & Conventions

Terms, acronyms, units, and naming conventions used across Modules 01–10.

## Acronyms & Core Terms

- **ADR (Architecture Decision Record):** A short, versioned document capturing one significant technical decision, its context, rejected alternatives, and conditions that would reverse the decision.
- **AHT (Average Handling Time):** Mean active time an analyst spends resolving a dispute case from pickup to closure (in minutes). Always pair with queue wait time and reopening rate.
- **AML (Anti-Money Laundering):** Regulatory controls and investigative workflows that detect and report suspicious financial activity.
- **CRM (Customer Relationship Management):** System of record for customer support cases, notes, and interaction history.
- **DPDP Act (Digital Personal Data Protection Act, 2023):** India's primary statutory framework governing processing of digital personal data.
- **ELT / ETL (Extract-Load-Transform / Extract-Transform-Load):** Data pipeline patterns for ingesting raw source records, validating schemas, and producing analytics- or retrieval-ready outputs.
- **ERP (Enterprise Resource Planning):** Core operational business systems (finance, billing, ledger, procurement).
- **FDE (Forward Deployed Engineer):** An engineer embedded with a client organization to scope ambiguous problems, build production systems, drive adoption, and feed learnings back into core products.
- **GDPR (General Data Protection Regulation):** European Union regulation governing personal data protection and privacy.
- **HIPAA (Health Insurance Portability and Accountability Act):** U.S. federal law governing Protected Health Information (PHI) for covered entities and business associates.
- **HITL (Human-in-the-Loop):** Architectural control requiring a verified human decision before executing a consequential action (such as writing a CRM case note).
- **IaC (Infrastructure as Code):** Declarative definitions (e.g., Terraform) for provisioning and versioning cloud resources repeatably.
- **NIST AI RMF (AI Risk Management Framework):** Voluntary U.S. National Institute of Standards and Technology framework organized around Govern, Map, Measure, and Manage functions.
- **RAG (Retrieval-Augmented Generation):** Architecture that retrieves relevant, versioned passages from an external knowledge base and supplies them as grounded context to a language model.
- **RCA (Root Cause Analysis):** Blameless post-incident investigation identifying systemic causes and preventive actions.
- **ReAct (Reason + Act):** Agentic loop alternating explicit reasoning traces, typed tool invocations, and observations.
- **ROI (Return on Investment):** Computed in this curriculum as `(Total Realized Benefit - Total Cost) / Total Cost`, expressed as a percentage.
- **SLO (Service Level Objective):** Measurable reliability or latency target (e.g., p95 latency ≤ 2,500 ms).

## Cross-Module Conventions

- **Currency & Minor Units:** Internal JSON/Python payloads store monetary amounts as integers in minor units (`amount_minor: 125000` with `currency: "INR"` = **INR 1,250.00**) to prevent floating-point rounding drift (analogous to Java `BigDecimal` or integer paise/cents).
- **Timestamps:** ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`) or explicit date (`YYYY-MM-DD`).
- **Canonical Case IDs:** `CASE-0042` (pending vs. settled duplicate-charge inquiry, `POL-DEMO` v2 s4.2) and `CASE-0043` (missing policy abstention case).
- **Fictional vs. Real Labeling:** All Meridian Retail Bank records, ticket timestamps, stakeholder quotes, and illustrative pricing rates are explicitly labeled as **fictional / synthetic**.
