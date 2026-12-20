# L03: Cloud Architecture & IaC

**Client decision:** Meridian Bank runs primarily on AWS, while another enterprise client uses Azure or GCP. You must map every architectural building block across all three clouds and write minimal Terraform IaC for AWS—without provisioning paid cloud resources.

## Cross-Cloud Capability Mapping

| Layer | AWS (Selected in `infra/main.tf`) | Microsoft Azure | Google Cloud (GCP) |
|---|---|---|---|
| **Container Compute** | ECS Fargate (private subnets) | Azure Container Apps | Cloud Run (VPC ingress) |
| **Policy & Artifact Storage** | Amazon S3 (versioned, SSE-KMS) | Azure Blob Storage | Cloud Storage (CMEK) |
| **Private Model Serving** | Amazon Bedrock (PrivateLink) | Azure OpenAI (Private Endpoint) | Vertex AI (Private Service Connect) |
| **Secrets Management** | AWS Secrets Manager | Azure Key Vault | Secret Manager |
| **Identity & AuthZ** | IAM Task Role (least privilege) | Managed Identity | Workload Identity / Service Account |
| **Observability** | CloudWatch Logs + X-Ray / OTel | Azure Monitor / App Insights | Cloud Logging + Cloud Trace |

## Minimal Terraform IaC (`infra/main.tf`)
Inspect [`infra/main.tf`](../infra/main.tf). It defines:
- A versioned, encrypted S3 bucket for policy chunks & release manifests.
- A least-privilege IAM role for the Fargate task.
- A CloudWatch log group with 30-day retention.
- **Cleanup rule:** Always run `terraform destroy` after any optional cloud sandbox test. *(Untested locally; no paid cloud resources are provisioned by this repository.)*

## Independent Exercise
Review `infra/main.tf` and list two AWS resources you would still need before running live production traffic (e.g., private VPC subnets + internal ALB).
