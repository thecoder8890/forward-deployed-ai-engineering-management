"""Contract validator for Module 02 integration-contract.json (Python stdlib only)."""

from __future__ import annotations

import json
import pathlib
from typing import Any

CONTRACT_PATH = pathlib.Path(__file__).resolve().parents[1] / "deliverables" / "integration-contract.json"


def load_contract() -> dict[str, Any]:
    return json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))


def validate_analyze_request(payload: dict[str, Any], headers: dict[str, str]) -> list[str]:
    contract = load_contract()
    errors: list[str] = []

    for h in contract["headers"]["required"]:
        if not headers.get(h):
            errors.append(f"Missing required header: {h}")

    req = contract["analyze_request_schema"]
    for field in req["required_fields"]:
        if field not in payload or payload[field] in (None, ""):
            errors.append(f"Missing required field: {field}")

    txs = payload.get("transactions")
    if not isinstance(txs, list) or not txs:
        errors.append("transactions must be a non-empty list")
    else:
        allowed_states = set(req["allowed_states"])
        for idx, tx in enumerate(txs):
            for tf in req["transaction_required_fields"]:
                if tf not in tx:
                    errors.append(f"transactions[{idx}] missing field: {tf}")
            amt = tx.get("amount_minor")
            if not isinstance(amt, int) or amt < 0:
                errors.append(f"transactions[{idx}].amount_minor must be a non-negative integer")
            if tx.get("state") not in allowed_states:
                errors.append(f"transactions[{idx}].state invalid: {tx.get('state')}")

    return errors


def validate_draft_response(response: dict[str, Any]) -> list[str]:
    contract = load_contract()
    errors: list[str] = []
    schema = contract["draft_response_schema"]
    for field in schema["required_fields"]:
        if field not in response:
            errors.append(f"Response missing required field: {field}")
    if response.get("status") not in set(schema["allowed_statuses"]):
        errors.append(f"Invalid response status: {response.get('status')}")
    if response.get("case_note_written") is not False:
        errors.append("Pre-approval draft must have case_note_written=False")
    return errors
