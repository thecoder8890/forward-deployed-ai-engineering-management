#!/usr/bin/env python3
"""Automated local deployment rollback rehearsal (Python stdlib only).

Demonstrates:
1. Deploy Release A (healthy code + verified policy_chunks.json v2) -> /readyz 200 & CASE-0042 cited correctly.
2. Promote faulty Release B (corrupted/unverified policy index) -> /readyz 503 & /v1/disputes/analyze fails closed (503).
3. Automatic rollback to Release A -> /readyz 200 & CASE-0042 behavior fully restored.
4. Writes measured evidence to modules/06-cloud-deployment-and-production/deliverables/rollback-evidence.md.

Uses in-process HTTP dispatch (Spring MockMvc / FastAPI TestClient pattern) so the rehearsal
runs deterministically even in socket-restricted CI sandboxes.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from datetime import datetime, timezone
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
M06_SRC = ROOT / "modules/06-cloud-deployment-and-production/src"
if str(M06_SRC) not in sys.path:
    sys.path.insert(0, str(M06_SRC))

from service import build_runtime, dispatch_http, load_release_manifest  # noqa: E402


def _probe_release(
    manifest: dict[str, Any],
    chunks: list[dict[str, Any]] | None,
    case_0042: dict[str, Any],
    corr_prefix: str,
) -> dict[str, Any]:
    runtime = build_runtime(release_manifest=manifest, chunks=chunks)
    t0 = time.perf_counter()
    health_status, _, _ = dispatch_http(runtime, "GET", "/healthz", headers={"X-Correlation-Id": f"{corr_prefix}-health"})
    ready_status, _, ready_body = dispatch_http(runtime, "GET", "/readyz", headers={"X-Correlation-Id": f"{corr_prefix}-ready"})
    analyze_status, _, analyze_body = dispatch_http(
        runtime,
        "POST",
        "/v1/disputes/analyze",
        body=case_0042,
        headers={"X-Correlation-Id": f"{corr_prefix}-case0042"},
    )
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)
    return {
        "release_id": manifest["release_id"],
        "health_status": health_status,
        "ready_status": ready_status,
        "ready_reason": ready_body.get("reason"),
        "analyze_status": analyze_status,
        "case_status": (
            analyze_body.get("result", {}).get("status")
            if analyze_status == 200
            else analyze_body.get("error", {}).get("code")
        ),
        "citations": analyze_body.get("result", {}).get("citations", []) if analyze_status == 200 else [],
        "elapsed_ms": elapsed_ms,
    }


def run_rehearsal(write_evidence: bool = True) -> dict[str, Any]:
    cases = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))
    case_0042 = next(c for c in cases if c["case_id"] == "CASE-0042")

    release_a = load_release_manifest()
    release_b = dict(release_a)
    release_b["release_id"] = "rel-2026-03-16-b-faulty"
    release_b["policy_index_version"] = "idx-2026-03-16-corrupt"
    release_b["index_integrity"] = "checksum_mismatch"

    step1 = _probe_release(release_a, None, case_0042, "step1-relA")
    step2 = _probe_release(release_b, [], case_0042, "step2-relB")
    rollback_triggered = step2["ready_status"] != 200
    step3 = _probe_release(release_a, None, case_0042, "step3-rollback-relA") if rollback_triggered else {}

    passed = (
        step1["ready_status"] == 200
        and step1["analyze_status"] == 200
        and step1["case_status"] == "needs_review"
        and step2["ready_status"] == 503
        and step2["analyze_status"] == 503
        and rollback_triggered
        and step3.get("ready_status") == 200
        and step3.get("analyze_status") == 200
        and step3.get("case_status") == "needs_review"
        and step3.get("citations") == step1["citations"]
    )

    summary = {
        "executed_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "passed": passed,
        "rollback_triggered": rollback_triggered,
        "steps": [step1, step2, step3],
    }

    if write_evidence:
        out_path = ROOT / "modules/06-cloud-deployment-and-production/deliverables/rollback-evidence.md"
        lines = [
            "# Rollback Rehearsal Evidence",
            "",
            f"- **Executed at (UTC):** `{summary['executed_at_utc']}`",
            "- **Rehearsal command:** `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py`",
            f"- **Overall result:** `{'PASSED' if passed else 'FAILED'}`",
            f"- **Automatic rollback triggered on Release B failure:** `{rollback_triggered}`",
            "",
            "## Observed Stage-by-Stage Results (`CASE-0042`)",
            "",
            "| Stage | Release ID | `/healthz` | `/readyz` | Ready Reason | `POST /v1/disputes/analyze` | Case Status / Error | Citations | Elapsed (ms) |",
            "| :--- | :--- | :---: | :---: | :--- | :---: | :--- | :--- | ---: |",
        ]
        labels = ["1. Baseline (Release A)", "2. Faulty Rollout (Release B)", "3. Restored (Release A)"]
        for label, st in zip(labels, summary["steps"]):
            cites = ", ".join(f"{c['policy_id']} v{c['version']} §{c['section']}" for c in st.get("citations", [])) or "none"
            lines.append(
                f"| {label} | `{st['release_id']}` | {st['health_status']} | {st['ready_status']} | "
                f"`{st['ready_reason']}` | {st['analyze_status']} | `{st['case_status']}` | {cites} | {st['elapsed_ms']} |"
            )
        lines.extend([
            "",
            "## Verification Notes & Local Scope Boundaries",
            "",
            "- **Verified locally (in-process HTTP router):** Release A readiness and `CASE-0042` citation fidelity, fail-closed `503 SERVICE_NOT_READY` on faulty Release B (broken policy index checksum), and full behavioral restoration after rolling back to Release A's bundled manifest and policy index.",
            "- **Not tested locally (requires Docker / socket bind / cloud account):** Live TCP socket binding in restricted sandboxes, container image build (`docker build`), cloud load balancer drain timing, and live Terraform `apply` against AWS/Azure/GCP.",
            "",
        ])
        out_path.write_text("\n".join(lines), encoding="utf-8")

    return summary


if __name__ == "__main__":
    res = run_rehearsal(write_evidence=True)
    print(json.dumps(res, indent=2))
    raise SystemExit(0 if res["passed"] else 1)
