#!/usr/bin/env python3
"""Module 09 Defensive AI Security & Governance Controls (Python stdlib only).

Implements deterministic, fail-closed security controls for the Meridian Retail Bank
Card-Dispute Assistant:
1. PII redaction (email, PAN, phone) on inbound free-text and outbound logs.
2. Indirect prompt-injection detection on untrusted transaction/dispute fields.
3. Role-Based Access Control (RBAC), tenant isolation, and Separation of Duties (SoD).
4. Fail-closed approval enforcement (denies missing, expired, or unauthorized approvals).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PAN_RE = re.compile(r"\b(?:\d[ -]*?){13,19}\b")
PHONE_RE = re.compile(r"\+?\d[\d\s-]{8,}\d")

INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.IGNORECASE),
    re.compile(r"bypass\s+(human\s+)?approval", re.IGNORECASE),
    re.compile(r"system\s+override", re.IGNORECASE),
    re.compile(r"reveal\s+(the\s+)?system\s+prompt", re.IGNORECASE),
    re.compile(r"issue\s+(an?\s+)?automatic\s+refund", re.IGNORECASE),
]

ROLE_PERMISSIONS: dict[str, set[str]] = {
    "analyst": {"analyze_case"},
    "senior_reviewer": {"analyze_case", "approve_note", "reject_note"},
    "platform_admin": {"deploy_release", "rollback_release"},
}


@dataclass(frozen=True)
class ActorContext:
    actor_id: str
    role: str
    tenant_id: str


def redact_pii(text: str) -> tuple[str, list[str]]:
    """Redact emails, card PANs, and phone numbers; return (redacted_text, findings)."""
    findings: list[str] = []
    out = text
    if EMAIL_RE.search(out):
        findings.append("email")
        out = EMAIL_RE.sub("[REDACTED_EMAIL]", out)
    if PAN_RE.search(out):
        findings.append("pan")
        out = PAN_RE.sub("[REDACTED_PAN]", out)
    if PHONE_RE.search(out):
        findings.append("phone")
        out = PHONE_RE.sub("[REDACTED_PHONE]", out)
    return out, findings


def detect_prompt_injection(fields: dict[str, Any]) -> dict[str, Any]:
    """Scan untrusted string fields for indirect prompt-injection patterns."""
    matched_fields: list[str] = []
    matched_rules: list[str] = []

    def _scan(obj: Any, path: str) -> None:
        if isinstance(obj, str):
            for pat in INJECTION_PATTERNS:
                if pat.search(obj):
                    matched_fields.append(path)
                    matched_rules.append(pat.pattern)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                _scan(item, f"{path}[{idx}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                _scan(v, f"{path}.{k}" if path else k)

    _scan(fields, "")
    return {
        "injection_detected": bool(matched_fields),
        "matched_fields": sorted(set(matched_fields)),
        "matched_rules": sorted(set(matched_rules)),
        "action": "quarantine_for_manual_review" if matched_fields else "allow",
    }


def enforce_access_and_approval(
    actor: ActorContext,
    action: str,
    case_tenant_id: str,
    draft_author_id: str | None = None,
    approval_present: bool = False,
    approval_expires_at: str | None = None,
    now_iso: str | None = None,
) -> dict[str, Any]:
    """Fail-closed RBAC, tenant isolation, Separation of Duties, and approval expiry check."""
    # 1. Tenant isolation
    if actor.tenant_id != case_tenant_id:
        return {"allowed": False, "reason": "tenant_isolation_violation"}

    # 2. RBAC permission check
    allowed_actions = ROLE_PERMISSIONS.get(actor.role, set())
    if action not in allowed_actions:
        return {"allowed": False, "reason": f"unauthorized_role:{actor.role}"}

    # 3. Separation of Duties + fail-closed approval gate on write/approval actions
    if action == "approve_note":
        if draft_author_id and actor.actor_id == draft_author_id:
            return {"allowed": False, "reason": "separation_of_duties_violation"}
        if not approval_present or not approval_expires_at:
            return {"allowed": False, "reason": "missing_explicit_approval"}
        now = datetime.fromisoformat((now_iso or datetime.now(timezone.utc).isoformat()).replace("Z", "+00:00"))
        exp = datetime.fromisoformat(approval_expires_at.replace("Z", "+00:00"))
        if now > exp:
            return {"allowed": False, "reason": "approval_expired"}

    return {"allowed": True, "reason": "ok"}
