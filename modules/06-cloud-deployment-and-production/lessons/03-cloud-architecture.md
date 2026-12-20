# L03 — Cloud Architecture Across AWS, Azure & GCP + Minimal IaC

## Client Decision

Meridian Retail Bank runs primarily on AWS (Mumbai `ap-south-1`), while its wealth subsidiary uses Azure and analytics uses GCP. How do you design a **cloud-portable deployment blueprint** and author minimal Terraform (`infra/main.tf`) without provisioning paid resources or hardcoding secrets?

## Terminology & First Principles

- **Portable Capability Mapping:** Design around six cloud-agnostic primitives—*Container Runtime, Versioned Artifact Storage, Secret Manager + KMS, Workload Identity (IAM), Structured Observability, and IaC*—so moving between AWS, Azure, and GCP swaps adapters rather than business logic.
- **Infrastructure as Code (IaC):** Declaring compute, environment variables, and IAM boundaries in Terraform (`infra/main.tf`) eliminates undocumented console click-ops.
- **Zero-Secret Rule:** Never commit API keys, DB passwords, or cloud access tokens into `.tf`, `.json`, or `.env` files; inject secret references via IAM roles / Workload Identity at runtime.

### Reference Cloud Deployment Topology

```mermaid
flowchart LR
    USER["Meridian Analysts<br/>(Corporate VPN / SSO)"] --> GW["API Gateway / ALB<br/>(TLS + X-Correlation-Id)"]
    GW --> SVC["Container Service<br/>(ECS Fargate / Cloud Run / ACA)<br/>Non-Root appuser"]
    SVC --> OBJ[("Object Storage<br/>(S3 / GCS / Blob)<br/>Immutable policy_chunks.json")]
    SVC --> SEC["Secret Manager + KMS<br/>(IAM / Workload Identity)"]
    SVC --> DB[("Managed PostgreSQL<br/>(CaseStateStore + Audit Log)")]
    SVC --> OBS["Centralized Telemetry<br/>(Redacted JSON Logs + Metrics)"]
```

## Cross-Cloud Service Mapping

| Capability | AWS | Azure | GCP | Local Offline Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| Container Runtime | ECS Fargate / EKS | Container Apps / AKS | Cloud Run / GKE | `src/service.py` |
| Artifact / Policy Store | S3 + OpenSearch | Blob + AI Search | GCS + AlloyDB | `shared/data/policy_chunks.json` |
| Secrets & Keys | Secrets Manager + KMS | Key Vault | Secret Manager + KMS | `.env` (gitignored) |
| Identity | IAM Task Role / IRSA | Managed Identity | Workload Identity | `AUTHORIZED_REVIEWERS` |
| Logs & Metrics | CloudWatch + X-Ray | Azure Monitor | Cloud Logging + Trace | `runtime.logs` + `/metrics` |

## Where It Fails & Anti-Patterns

1. **Click-Ops Production Changes:** Manually editing an environment variable in the AWS Console causes staging and production to diverge silently.
2. **Public S3 Buckets or Wide IAM (`*:*`):** Grants the AI container permission to delete policy buckets or read unrelated customer tables.

## Hands-On Exercise

Inspect [`../infra/main.tf`](../infra/main.tf) and verify that it declares clean input variables and outputs with zero embedded credentials or live provider calls.
