# Forward Deployed AI Engineering and Management

An independent, self-study repository for software engineers (especially those coming from Java, Spring Boot, REST, Kafka, and SQL) who want to design, build, govern, and deliver enterprise AI systems as a **Forward Deployed Engineer (FDE)**.

> **Disclaimer:** This repository is independent teaching material aligned to the public 10-module structure of an Executive Post Graduate Certification in Forward Deployed AI Engineering & Management (125 hours total). It does not claim endorsement from any university or training provider and reproduces no proprietary lectures, graphics, or course content.

## What You Will Build: Card-Dispute Support Assistant

Across Modules 1–10, you will build and defend an enterprise **Card-Dispute Support Assistant** for a fictional retail bank (**Meridian Retail Bank**). A support analyst submits a redacted transaction summary and a question; the assistant retrieves the effective policy, cites the exact section, flags missing evidence, and drafts a proposed case note. **A human reviewer must approve any simulated case update.** The demo never moves money or modifies real accounts.

### Example Input (`CASE-0042`)

```json
{
  "case_id": "CASE-0042",
  "as_of": "2026-03-15",
  "question": "Was the customer charged twice?",
  "transactions": [
    {"id": "TX-100", "merchant": "DEMO-STORE", "amount_minor": 125000, "currency": "INR", "state": "pending"},
    {"id": "TX-101", "merchant": "DEMO-STORE", "amount_minor": 125000, "currency": "INR", "state": "settled"}
  ]
}
```

### Example Output (Draft Before Human Approval)

```json
{
  "case_id": "CASE-0042",
  "status": "needs_review",
  "summary": "One entry is pending and one is settled. The available records do not establish two settled charges.",
  "citations": [{"policy_id": "POL-DEMO", "version": 2, "section": "4.2"}],
  "missing_evidence": ["Final posting status of TX-100"],
  "approval_required": true,
  "case_note_written": false
}
```

When the applicable policy is absent (`CASE-0043`), the system returns `status: "insufficient_evidence"`, an empty `citations` list, requests policy review, and writes no case note.

## How Module Artifacts Feed the Capstone

```mermaid
flowchart LR
  M01["M01: Problem Charter & Metrics"] --> M02["M02: Architecture & CRM Contract"]
  M01 --> M07["M07: 12-Week Delivery Plan"]
  M01 --> M08["M08: 18-Month ROI Model"]
  M02 --> M03["M03: Policy ETL & Chunk Index"]
  M02 --> M05["M05: Agent & Approval Boundary"]
  M03 --> M04["M04: RAG Prototype & Eval Suite"]
  M04 --> M05
  M04 --> M06["M06: Service, CI & Rollback"]
  M05 --> M06
  M06 --> M07
  M06 --> M08
  M06 --> M09["M09: Security, Governance & Risk"]
  M07 --> M08
  M07 --> M10["M10: End-to-End FDE Capstone"]
  M08 --> M10
  M09 --> M10
```

*Text description:* Module 01 defines the problem charter and metrics that drive architecture (M02), delivery planning (M07), and economics (M08). M02 feeds the data pipeline (M03) and approval boundaries (M05). M03 feeds the RAG model and evaluation suite (M04), which feed the agent workflow (M05) and deployable service (M06). Operational checks and governance reviews from M06–M09 converge into the integrated executive capstone (M10).

## Curriculum Modules (125 Hours Total)

| # | Module | Hours | Focus | Entry Point |
|---|---|---:|---|---|
| — | **Optional Bridge** | Optional | Python & SQL for Java developers | [preparation/python-and-sql/README.md](./preparation/python-and-sql/README.md) |
| 01 | FDE Foundations & Client Solutioning | 10 | Discovery, stakeholders, metrics, charter | [Module 01](./modules/01-fde-foundations-and-client-solutioning/README.md) |
| 02 | AI System Engineering & Solution Architecture | 14 | RAG vs. fine-tuning, CRM integration, ADRs | [Module 02](./modules/02-ai-systems-and-solution-architecture/README.md) |
| 03 | Data Layer Engineering | 12 | Python/PySpark ETL, quality, lineage, chunking | [Module 03](./modules/03-data-layer-engineering/README.md) |
| 04 | Model Layer: Foundation Models to Production | 14 | Prompting, schema validation, 24-case RAG eval | [Module 04](./modules/04-foundation-models-to-production/README.md) |
| 05 | Agent Layer & Agentic Workflows | 14 | ReAct, tools, state isolation, human approval | [Module 05](./modules/05-agentic-workflows/README.md) |
| 06 | Cloud Deployment & Production Engineering | 12 | API service, Docker/cloud IaC, CI, rollback | [Module 06](./modules/06-cloud-deployment-and-production/README.md) |
| 07 | AI Process Engineering & Project Planning | 12 | Swimlanes, 12-week rolling-wave sprints, handoff | [Module 07](./modules/07-process-engineering-and-project-planning/README.md) |
| 08 | Costing, ROI & Economic Accountability | 10 | Unit economics, 18-month cash flow, pricing | [Module 08](./modules/08-costing-roi-and-economics/README.md) |
| 09 | Security, Legal Compliance & AI Governance | 12 | Prompt injection, EU AI Act/GDPR/HIPAA/DPDP, risk | [Module 09](./modules/09-security-compliance-and-governance/README.md) |
| 10 | Capstone: End-to-End FDE Engagement | 15 | Integrated demo, 10-slide pitch, viva, 100-pt rubric | [Module 10](./modules/10-end-to-end-fde-capstone/README.md) |

## First-Session Checklist

1. Read [SETUP.md](./SETUP.md) and confirm `python3 --version` (3.10+ supported; tested on Python 3.13.18).
2. Run repository validation:
   ```bash
   python3 shared/tools/validate_repo.py
   ```
3. Run the deterministic offline end-to-end demo:
   ```bash
   python3 shared/tools/run_demo.py
   ```
4. Take the 15-minute Python & SQL diagnostic in [preparation/python-and-sql/README.md](./preparation/python-and-sql/README.md) to decide whether to take or skip the bridge.
5. Review [STUDY-PLAN.md](./STUDY-PLAN.md), [CURRICULUM-MAP.md](./CURRICULUM-MAP.md), and [GLOSSARY.md](./GLOSSARY.md), then begin [Module 01](./modules/01-fde-foundations-and-client-solutioning/README.md).

## Key Repository Guides

- [CURRICULUM-MAP.md](./CURRICULUM-MAP.md) — Maps every curriculum topic to its module, lesson, exercise, evidence, and verification status.
- [STUDY-PLAN.md](./STUDY-PLAN.md) — Six-month self-study schedule totaling 125 hours (24 + 40 + 24 + 22 + 15).
- [SETUP.md](./SETUP.md) — Local setup on macOS/Linux, Java/PySpark prerequisites, and optional live integrations.
- [PROGRESS.md](./PROGRESS.md) — Live module completion, test, and verification tracker.
- [SOURCES.md](./SOURCES.md) — Primary documentation, regulatory sources, and verification log.
- [GLOSSARY.md](./GLOSSARY.md) — Shared definitions, units, and acronyms used across all 10 modules.
- [WORKFLOWS.md](./WORKFLOWS.md) — End-to-end engineering, operational, and governance workflows (with Mermaid diagrams) plus the 4 GitHub Actions CI/CD pipelines in [.github/workflows/](./.github/workflows/).
