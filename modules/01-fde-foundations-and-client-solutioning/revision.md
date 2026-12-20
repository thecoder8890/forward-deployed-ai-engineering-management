# Module 01 One-Page Revision & Interview Prep

## Key Decisions to Remember
1. **Separate discovery from solutioning:** Never pitch an LLM before measuring wait time vs. active touch time vs. rework.
2. **Stratify every average:** Always break AHT into standard vs. complex to prevent Simpson's paradox.
3. **Pair speed metrics with quality guardrails:** Efficiency without reopening/citation guardrails creates hidden rework.
4. **Decouple read-only pilots from write authority:** Earn trust with shadow drafts before touching systems of record.

## Common Mistakes
- Measuring `closed_at - created_at` as analyst handling time (mixes customer wait with active work).
- Leaving refund or auto-write exclusions unwritten in the charter.
- Skipping IT/CRM Engineering and Compliance until after the prototype is built.

## 5 FDE Interview Questions & Concise Answers

1. **Q: How is an FDE different from a solutions architect or consultant?**  
   *A:* An FDE owns working production code, integrations, and measurable operational adoption inside the customer environment—not just architecture diagrams or advisory decks.
2. **Q: A sponsor wants to launch in 3 weeks, but Compliance blocks CRM writes. How do you proceed?**  
   *A:* Ship a read-only/draft-only shadow pilot in Week 3 to collect real citation and accuracy evidence, and gate CRM write enablement on objective evaluation thresholds signed by Compliance.
3. **Q: Handling time dropped 20% after launch, but repeat contacts rose 10%. Is the pilot succeeding?**  
   *A:* No—guardrail regression overrides speed gains. Pause rollout, audit reopened tickets for premature or unsupported advice, and stratify by ticket complexity to check for mix shift.
4. **Q: When would you recommend NOT building an AI solution?**  
   *A:* When discovery shows the bottleneck is deterministic—such as missing intake form fields, slow human approval queues, or broken CRM integrations—where a simple workflow fix delivers higher ROI with lower risk.
5. **Q: Who owns an incorrect AI recommendation in production?**  
   *A:* The FDE owns system reliability, grounding, and guardrails; Operations/Reviewers own final customer decisions under HITL; Compliance owns policy truth.
