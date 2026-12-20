# Module 04 One-Page Revision & Interview Prep

## Key Decisions to Remember
1. **Separate retrieval from generation:** If the gold chunk isn't in top-k, fix retrieval; if it is, fix prompt/schema/verifier.
2. **State every denominator:** Exclude no-evidence cases from Recall@k; measure them with Appropriate Abstention Rate.
3. **Never tune on held-out data:** Keep a separate development set for prompt and threshold iteration.
4. **Distinguish measured vs. estimated:** Always label offline deterministic measurements separately from live LLM cost/latency estimates.

## 5 FDE Interview Questions & Concise Answers
1. **Q: How is macro Recall@k different from pooled Recall@k?**  
   *A:* Macro averages recall equally per question; pooled sums all retrieved relevant chunks divided by all total relevant chunks (giving more weight to multi-chunk questions).
2. **Q: Why isn't `temperature = 0` enough to stop hallucinations?**  
   *A:* Low temperature only picks the most probable tokens—if the prompt lacks relevant evidence, the model still confidently fabricates plausible-sounding rules.
3. **Q: How can retrieval improve while unsupported answers rise?**  
   *A:* Adding more/noisier passages can inject conflicting rules or distract the generator when claim-level grounding checks are absent.
4. **Q: What happens when a live LLM returns invalid JSON?**  
   *A:* Retry once with schema repair; if it still fails, fail closed—block CRM writes and show raw verified policy passages to the analyst.
5. **Q: How do you tell input-mix drift from model regression?**  
   *A:* Re-run the pinned held-out benchmark; if held-out scores hold steady while live abstentions spike, the cause is input-mix shift.
