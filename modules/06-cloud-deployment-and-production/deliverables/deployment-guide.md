# Deployment Guide — Meridian Dispute Assistant

## 1. Local Offline Execution (Verified)

Start the Python stdlib HTTP service from the repository root:

```bash
PORT=8080 python3 modules/06-cloud-deployment-and-production/src/service.py
```

Run the automated rollback rehearsal and unit test suite:

```bash
python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py
python3 -m unittest discover -s modules/06-cloud-deployment-and-production/tests -p "test_*.py" -v
```

## 2. Container Packaging (Manual Verification Required on Docker Host)

The [`Dockerfile`](../Dockerfile) packages the service as a non-root user (`appuser`) with a `/healthz` probe using Python's `http.client`:

```bash
docker build -f modules/06-cloud-deployment-and-production/Dockerfile -t meridian-dispute-assistant:1.0.0 .
docker run --rm -p 8080:8080 meridian-dispute-assistant:1.0.0
```

*Local status:* Docker is not installed in the verification environment; `Dockerfile` syntax is provided for Docker-enabled CI/CD runners and is marked untested locally.

## 3. Cloud Service Mapping (AWS / Azure / GCP)

| Capability | AWS | Azure | GCP | Local Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| Container Runtime | ECS Fargate / EKS | Azure Container Apps / AKS | Cloud Run / GKE | `service.py` (ThreadingHTTPServer) |
| Policy Index & Artifacts | S3 + OpenSearch / pgvector | Blob Storage + AI Search | Cloud Storage + AlloyDB/Vertex | `shared/data/policy_chunks.json` |
| Secrets & Keys | AWS Secrets Manager + KMS | Azure Key Vault | Secret Manager + Cloud KMS | `.env` (gitignored, never committed) |
| Identity | IAM Roles for Service Accounts | Managed Identity | Workload Identity | `AUTHORIZED_REVIEWERS` set |
| Telemetry | CloudWatch Logs + X-Ray | Azure Monitor + App Insights | Cloud Logging + Cloud Trace | `runtime.logs` + `/metrics` |
| IaC | Terraform (`infra/main.tf`) | Terraform (`infra/main.tf`) | Terraform (`infra/main.tf`) | Static HCL validation only |

## 4. Release Bundle Rule

Every production deployment promotes a single immutable [`release-manifest.json`](./release-manifest.json) that locks `app_version`, `prompt_template_version`, `model_id`, `policy_index_version`, and `approval_policy_version`. Rolling back reverts the entire bundle atomically.
