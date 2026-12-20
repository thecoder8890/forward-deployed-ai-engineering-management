# Module 09 One-Page Revision

## Key Decisions

- **Trust Boundaries First:** Redact PII (`email`, `PAN`, `phone`) before AI inference or log emission; never give the AI layer write/refund tools.
- **Defense-in-Depth Against Prompt Injection:** Combine pattern screening (`detect_prompt_injection`), zero write handles, and fail-closed HITL approval.
- **RBAC + Tenant Isolation + SoD:** Separate `analyst`, `senior_reviewer`, and `platform_admin`; block cross-tenant reads and self-approval.
- **Applicability Before Compliance:** Apply India DPDP + RBI IT Governance + NIST AI RMF; mark HIPAA N/A; never claim legal compliance from unit tests alone.

## Common Mistakes

1. Treating a system-prompt instruction as a hard security boundary.
2. Claiming "100% compliant" with irrelevant frameworks (e.g., HIPAA for banking) or without DPO/Legal sign-off.
3. Allowing an analyst or platform admin to self-approve CRM writes.
4. Forgetting to redact free-text fields (`question`, `merchant_memo`) before logging.

## Five Interview Questions & Concise Answers

1. **How do you defend an enterprise RAG agent against indirect prompt injection?**
   Never rely on prompt wording alone: screen untrusted inputs, remove write/financial tools from the LLM layer, and enforce a deterministic fail-closed human approval gate before any state mutation.
2. **What is the difference between RBAC and Separation of Duties (SoD)?**
   RBAC verifies the actor's role is permitted to perform an action (`senior_reviewer` can approve); SoD ensures the approver is not the same individual who authored the draft.
3. **Why does NIST AI RMF fit enterprise FDE delivery well?**
   Its four functions (*Govern, Map, Measure, Manage*) map directly to scope/owners, data inventory, automated eval/security benchmarks, and rollback/kill-switch controls.
4. **How do you answer a client asking if your pilot is "legally compliant"?**
   Show verified technical controls and evidence matrices for engineering requirements, clearly state which regulations apply, and note that formal legal compliance requires DPO/Legal sign-off.
5. **What belongs in a Conditional Approval memo for a banking pilot?**
   Verified test evidence, explicit residual risks, a blast-radius cap (20 analysts, advisory only), an immediate `read_only` kill-switch, and pending external sign-offs (`CTL-07`).
