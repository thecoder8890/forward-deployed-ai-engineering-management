#!/usr/bin/env python3
"""Module 06 Production HTTP Service for the Card-Dispute Assistant (Python stdlib only).

Exposes:
- GET  /healthz              Liveness probe (process alive)
- GET  /readyz               Readiness probe (policy index & release manifest loaded and healthy)
- GET  /metrics              Structured JSON metrics (counts, latency, abstention/error rates)
- POST /v1/disputes/analyze  Runs M05 controlled workflow triage (returns cited draft or abstention)
- POST /v1/disputes/approve  Submits human reviewer approval/rejection (idempotent note write)

Design parallels for Java/Spring Boot engineers:
- dispatch_http() ≈ Spring MockMvc / FastAPI TestClient in-process HTTP router
- ThreadingHTTPServer ≈ embedded Tomcat / Netty
- /healthz and /readyz ≈ Spring Boot Actuator livenessState / readinessState
- X-Correlation-Id ≈ MDC traceId propagated across HTTP logs
"""

from __future__ import annotations

import json
import os
import pathlib
import re
import sys
import time
import uuid
from dataclasses import dataclass, field
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
M04_SRC = ROOT / "modules/04-foundation-models-to-production/src"
M05_SRC = ROOT / "modules/05-agentic-workflows/src"
for p in (M04_SRC, M05_SRC):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from agent_workflow import ApprovalDecision, CaseStateStore, DisputeAgentWorkflow  # noqa: E402
from rag_pipeline import load_chunks  # noqa: E402

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+?\d[\d\s-]{8,}\d")
PAN_RE = re.compile(r"\b(?:\d[ -]*?){13,19}\b")


def redact_text(value: str) -> str:
    value = EMAIL_RE.sub("[REDACTED_EMAIL]", value)
    value = PAN_RE.sub("[REDACTED_PAN]", value)
    value = PHONE_RE.sub("[REDACTED_PHONE]", value)
    return value


def redact_dict(obj: Any) -> Any:
    if isinstance(obj, str):
        return redact_text(obj)
    if isinstance(obj, list):
        return [redact_dict(v) for v in obj]
    if isinstance(obj, dict):
        return {k: redact_dict(v) for k, v in obj.items()}
    return obj


@dataclass
class ServiceRuntime:
    release_manifest: dict[str, Any]
    chunks: list[dict[str, Any]]
    workflow: DisputeAgentWorkflow
    logs: list[dict[str, Any]] = field(default_factory=list)
    metrics: dict[str, Any] = field(
        default_factory=lambda: {
            "requests_total": 0,
            "errors_total": 0,
            "abstentions_total": 0,
            "approvals_committed_total": 0,
            "latency_ms_samples": [],
        }
    )

    def is_ready(self) -> tuple[bool, str]:
        if not self.release_manifest.get("release_id"):
            return False, "missing_release_id"
        if not self.chunks:
            return False, "empty_policy_index"
        if self.release_manifest.get("index_integrity") != "verified":
            return False, f"unverified_index:{self.release_manifest.get('index_integrity')}"
        return True, "ok"

    def log_event(self, event: str, correlation_id: str, **fields: Any) -> dict[str, Any]:
        entry = {
            "ts_epoch_ms": int(time.time() * 1000),
            "event": event,
            "correlation_id": correlation_id,
            "release_id": self.release_manifest.get("release_id", "unknown"),
            **redact_dict(fields),
        }
        self.logs.append(entry)
        return entry


def load_release_manifest(path: pathlib.Path | None = None) -> dict[str, Any]:
    target = path or (ROOT / "modules/06-cloud-deployment-and-production/deliverables/release-manifest.json")
    return json.loads(target.read_text(encoding="utf-8"))


def build_runtime(
    release_manifest: dict[str, Any] | None = None,
    chunks: list[dict[str, Any]] | None = None,
    checkpoint_path: pathlib.Path | None = None,
) -> ServiceRuntime:
    manifest = release_manifest or load_release_manifest()
    loaded_chunks = chunks if chunks is not None else load_chunks()
    store = CaseStateStore(checkpoint_path=checkpoint_path)
    workflow = DisputeAgentWorkflow(store=store, chunks=loaded_chunks)
    return ServiceRuntime(release_manifest=manifest, chunks=loaded_chunks, workflow=workflow)


def dispatch_http(
    runtime: ServiceRuntime,
    method: str,
    path: str,
    body: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], dict[str, Any]]:
    """In-process HTTP router (used by both live HTTP server and sandbox-safe tests)."""
    hdrs = {k.lower(): v for k, v in (headers or {}).items()}
    corr_id = hdrs.get("x-correlation-id") or f"corr-{uuid.uuid4().hex[:12]}"
    resp_headers = {
        "Content-Type": "application/json",
        "X-Correlation-Id": corr_id,
        "X-Release-Id": str(runtime.release_manifest.get("release_id", "unknown")),
    }

    method_u = method.upper()
    if method_u == "GET":
        if path == "/healthz":
            return (
                int(HTTPStatus.OK),
                resp_headers,
                {"status": "alive", "release_id": runtime.release_manifest.get("release_id")},
            )
        if path == "/readyz":
            ready, reason = runtime.is_ready()
            code = int(HTTPStatus.OK if ready else HTTPStatus.SERVICE_UNAVAILABLE)
            return (
                code,
                resp_headers,
                {
                    "ready": ready,
                    "reason": reason,
                    "release_id": runtime.release_manifest.get("release_id"),
                    "policy_index_version": runtime.release_manifest.get("policy_index_version"),
                    "chunks_loaded": len(runtime.chunks),
                },
            )
        if path == "/metrics":
            samples = runtime.metrics["latency_ms_samples"]
            avg_ms = round(sum(samples) / len(samples), 3) if samples else 0.0
            return (
                int(HTTPStatus.OK),
                resp_headers,
                {
                    "release_id": runtime.release_manifest.get("release_id"),
                    "requests_total": runtime.metrics["requests_total"],
                    "errors_total": runtime.metrics["errors_total"],
                    "abstentions_total": runtime.metrics["abstentions_total"],
                    "approvals_committed_total": runtime.metrics["approvals_committed_total"],
                    "avg_latency_ms": avg_ms,
                },
            )
        return (
            int(HTTPStatus.NOT_FOUND),
            resp_headers,
            {"error": {"code": "NOT_FOUND", "message": f"Unknown route: {path}", "correlation_id": corr_id}},
        )

    if method_u == "POST":
        start = time.perf_counter()
        runtime.metrics["requests_total"] += 1

        ready, reason = runtime.is_ready()
        if not ready:
            runtime.metrics["errors_total"] += 1
            runtime.log_event("request_rejected_not_ready", corr_id, path=path, reason=reason)
            return (
                int(HTTPStatus.SERVICE_UNAVAILABLE),
                resp_headers,
                {"error": {"code": "SERVICE_NOT_READY", "message": reason, "correlation_id": corr_id}},
            )

        payload = body if isinstance(body, dict) else {}

        if path == "/v1/disputes/analyze":
            if "case_id" not in payload or "question" not in payload:
                runtime.metrics["errors_total"] += 1
                return (
                    int(HTTPStatus.BAD_REQUEST),
                    resp_headers,
                    {
                        "error": {
                            "code": "MISSING_REQUIRED_FIELDS",
                            "message": "case_id and question are required",
                            "correlation_id": corr_id,
                        }
                    },
                )
            rec = runtime.workflow.run_triage(payload)
            elapsed_ms = round((time.perf_counter() - start) * 1000, 3)
            runtime.metrics["latency_ms_samples"].append(elapsed_ms)
            if rec.draft.get("status") == "insufficient_evidence":
                runtime.metrics["abstentions_total"] += 1

            runtime.log_event(
                "dispute_analyzed",
                corr_id,
                case_id=rec.case_id,
                state=rec.state,
                status=rec.draft.get("status"),
                question_preview=str(payload.get("question", ""))[:120],
                latency_ms=elapsed_ms,
            )
            return (
                int(HTTPStatus.OK),
                resp_headers,
                {
                    "correlation_id": corr_id,
                    "release_id": runtime.release_manifest.get("release_id"),
                    "case_id": rec.case_id,
                    "workflow_state": rec.state,
                    "draft_version": rec.draft_version,
                    "result": rec.draft,
                },
            )

        if path == "/v1/disputes/approve":
            required = ("approval_id", "reviewer_id", "case_id", "customer_id", "draft_version", "decision", "expires_at")
            missing = [k for k in required if k not in payload]
            if missing:
                runtime.metrics["errors_total"] += 1
                return (
                    int(HTTPStatus.BAD_REQUEST),
                    resp_headers,
                    {
                        "error": {
                            "code": "MISSING_APPROVAL_FIELDS",
                            "message": f"Missing: {missing}",
                            "correlation_id": corr_id,
                        }
                    },
                )
            decision = ApprovalDecision(
                approval_id=payload["approval_id"],
                reviewer_id=payload["reviewer_id"],
                case_id=payload["case_id"],
                draft_version=int(payload["draft_version"]),
                decision=payload["decision"],
                expires_at=payload["expires_at"],
                reason=payload.get("reason", ""),
            )
            try:
                outcome = runtime.workflow.submit_approval(
                    decision,
                    customer_id=payload["customer_id"],
                    now_iso=payload.get("now_iso"),
                )
            except PermissionError as exc:
                runtime.metrics["errors_total"] += 1
                return (
                    int(HTTPStatus.FORBIDDEN),
                    resp_headers,
                    {"error": {"code": "TENANT_ISOLATION_VIOLATION", "message": str(exc), "correlation_id": corr_id}},
                )
            except KeyError as exc:
                runtime.metrics["errors_total"] += 1
                return (
                    int(HTTPStatus.NOT_FOUND),
                    resp_headers,
                    {"error": {"code": "CASE_NOT_FOUND", "message": str(exc), "correlation_id": corr_id}},
                )

            elapsed_ms = round((time.perf_counter() - start) * 1000, 3)
            runtime.metrics["latency_ms_samples"].append(elapsed_ms)
            if outcome.get("executed"):
                runtime.metrics["approvals_committed_total"] += 1

            runtime.log_event(
                "approval_processed",
                corr_id,
                case_id=decision.case_id,
                approval_id=decision.approval_id,
                executed=outcome.get("executed"),
                blocked_reason=outcome.get("blocked_reason"),
                latency_ms=elapsed_ms,
            )
            return int(HTTPStatus.OK), resp_headers, {"correlation_id": corr_id, **outcome}

    return (
        int(HTTPStatus.NOT_FOUND),
        resp_headers,
        {"error": {"code": "NOT_FOUND", "message": f"Unknown route: {method_u} {path}", "correlation_id": corr_id}},
    )


def make_handler(runtime: ServiceRuntime) -> type[BaseHTTPRequestHandler]:
    class DisputeHTTPHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _dispatch(self, method: str) -> None:
            body = None
            if method == "POST":
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length) if length > 0 else b"{}"
                try:
                    body = json.loads(raw.decode("utf-8"))
                except Exception as exc:
                    corr = self.headers.get("X-Correlation-Id") or f"corr-{uuid.uuid4().hex[:12]}"
                    err_bytes = json.dumps(
                        {"error": {"code": "INVALID_JSON", "message": str(exc), "correlation_id": corr}}
                    ).encode("utf-8")
                    self.send_response(HTTPStatus.BAD_REQUEST)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(err_bytes)))
                    self.send_header("X-Correlation-Id", corr)
                    self.end_headers()
                    self.wfile.write(err_bytes)
                    return

            status, resp_headers, payload = dispatch_http(
                runtime, method, self.path, body=body, headers=dict(self.headers.items())
            )
            encoded = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            for k, v in resp_headers.items():
                self.send_header(k, v)
            self.send_header("Content-Length", str(len(encoded)))
            self.end_headers()
            self.wfile.write(encoded)

        def do_GET(self) -> None:  # noqa: N802
            self._dispatch("GET")

        def do_POST(self) -> None:  # noqa: N802
            self._dispatch("POST")

    return DisputeHTTPHandler


def create_server(
    host: str = "127.0.0.1",
    port: int = 8080,
    runtime: ServiceRuntime | None = None,
) -> tuple[ThreadingHTTPServer, ServiceRuntime]:
    rt = runtime or build_runtime()
    server = ThreadingHTTPServer((host, port), make_handler(rt))
    return server, rt


def main() -> int:
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8080"))
    server, rt = create_server(host=host, port=port)
    print(json.dumps({"event": "server_started", "host": host, "port": port, "release_id": rt.release_manifest.get("release_id")}))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
