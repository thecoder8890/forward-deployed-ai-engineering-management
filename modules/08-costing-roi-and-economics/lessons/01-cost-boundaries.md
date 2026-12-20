# L01 — Cost Boundaries (Setup vs. Recurring)

## Client Decision

Meridian Retail Bank's CFO asks: *"Your demo works locally for free. What will this actually cost us to stand up in Month 0 and operate every month afterward?"*

## Separating Month-0 Setup from Monthly Run Costs

Enterprise AI budgets fail when teams count only LLM API tokens and omit engineering setup, security review, hosting, and ongoing policy/evaluation maintenance.

| Category | Timing | Examples | Meridian Base Case (Hypothetical) |
| :--- | :--- | :--- | ---: |
| **One-Time Setup (CapEx / Implementation)** | Month 0 | Data pipeline hardening, CRM integration, eval curation, security audit, champion training | **INR 300,000** |
| **Recurring Run Cost (OpEx)** | Monthly (M1–M18) | Container hosting, vector/index storage, model inference, structured log retention, monthly SME eval audit | **INR 30,000 / mo** |

*Java Service Parallel:* Just as a Spring Boot microservice has initial build/CI setup cost plus monthly ECS/RDS/CloudWatch OpEx, an AI service adds token/inference spend and monthly evaluation maintenance to OpEx.

## Total Cost Over Horizon $H$ Months

$$\text{Total Cost}_H = C_{\text{setup}} + (H \times C_{\text{monthly}})$$

*Numerical Example ($H = 18$ months):*
$$\text{Total Cost}_{18} = \text{INR } 300,000 + (18 \times \text{INR } 30,000) = \text{INR } 840,000$$

## Where It Fails

Omitting SME maintenance hours (re-validating prompts and policies when regulations change) causes real Year-1 OpEx to exceed budget by 30%–50%.

## Exercise

List two recurring costs that still exist even if Meridian runs an open-weights local model with INR 0 per-token API fees. Compare with [`../deliverables/assumptions.csv`](../deliverables/assumptions.csv).
