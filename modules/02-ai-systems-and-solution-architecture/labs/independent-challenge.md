# Independent Challenge: ERP Invoice-Dispute Architecture

## Client Brief *(Fictional)*
A manufacturing enterprise wants an AI assistant for Accounts Payable analysts investigating supplier invoice discrepancies against SAP ERP purchase orders and vendor contracts. Contracts change quarterly, SAP OData endpoints throttle above 20 req/s, and analysts must never auto-release blocked invoices without controller sign-off.

## Your Task
Using [template-adr.md](./template-adr.md):
1. Choose between rules, RAG, and fine-tuning for matching line-item quantities (deterministic) vs. interpreting non-standard penalty clauses (RAG).
2. Define an idempotent JSON request/response contract for proposing an invoice release note with `correlation_id`, `idempotency_key`, and `sap_document_version`.
3. Draw a sequence diagram showing how the assistant degrades when SAP returns `429 Too Many Requests`.

## Pass Criteria
- Clearly separates deterministic arithmetic checks from RAG clause retrieval.
- Specifies bounded backoff + degraded read-only policy lookup on `429`.
- Includes explicit human controller approval boundary before any SAP write.
