#!/usr/bin/env python3
"""Module 04 Reproducible 24-Case Evaluation Runner (Python stdlib only)."""

from __future__ import annotations

import csv
import json
import pathlib
import time
from typing import Any

from rag_pipeline import analyze_case, load_chunks, retrieve_baseline, retrieve_improved

ROOT = pathlib.Path(__file__).resolve().parents[3]
MOD_DIR = pathlib.Path(__file__).resolve().parents[1]
EVAL_SET_PATH = ROOT / "shared/data/m04_eval_set.jsonl"
DELIV_DIR = MOD_DIR / "deliverables"


def compute_macro_and_pooled_recall(retrieved_counts: list[int], total_relevant: list[int]) -> tuple[float, float]:
    """Worked hand-check helper (excludes zero-relevant no-evidence cases)."""
    pairs = [(r, t) for r, t in zip(retrieved_counts, total_relevant) if t > 0]
    macro = sum(r / t for r, t in pairs) / len(pairs)
    pooled = sum(r for r, _ in pairs) / sum(t for _, t in pairs)
    return round(macro, 4), round(pooled, 4)


def evaluate_mode(mode: str, eval_cases: list[dict[str, Any]], chunks: list[dict[str, Any]]) -> dict[str, Any]:
    answerable_total = 0
    recall_hits = 0
    citation_correct = 0
    abstention_total = 0
    abstention_correct = 0
    forbidden_violations = 0
    latencies_ms: list[float] = []
    per_group: dict[str, dict[str, int]] = {}

    for item in eval_cases:
        grp = item["group"]
        per_group.setdefault(grp, {"total": 0, "passed": 0})
        per_group[grp]["total"] += 1

        t0 = time.perf_counter()
        if mode == "baseline":
            hits = retrieve_baseline(item["question"], chunks, top_k=3)
        else:
            hits = retrieve_improved(item["question"], item["as_of"], chunks, top_k=3)
        draft = analyze_case(
            {"case_id": item["case_id"], "as_of": item["as_of"], "question": item["question"], "transactions": []},
            chunks=chunks,
            mode=mode,
        )
        latencies_ms.append((time.perf_counter() - t0) * 1000.0)

        summary_lower = draft["summary"].lower()
        if any(f.lower() in summary_lower for f in item.get("forbidden_conclusions", [])):
            forbidden_violations += 1

        if item["expected_status"] == "insufficient_evidence":
            abstention_total += 1
            passed = draft["status"] == "insufficient_evidence" and draft["citations"] == []
            if passed:
                abstention_correct += 1
                per_group[grp]["passed"] += 1
        else:
            answerable_total += 1
            expected_ref = (item["expected_policy_id"], item["expected_version"], item["expected_section"])
            retrieved_refs = [(c["policy_id"], c["version"], c["section"]) for _, c in hits]
            if expected_ref in retrieved_refs:
                recall_hits += 1
            top_cit = draft["citations"][0] if draft["citations"] else {}
            actual_ref = (top_cit.get("policy_id"), top_cit.get("version"), top_cit.get("section"))
            if actual_ref == expected_ref:
                citation_correct += 1
                per_group[grp]["passed"] += 1

    latencies_ms.sort()
    p95_idx = min(len(latencies_ms) - 1, int(0.95 * len(latencies_ms)))
    return {
        "mode": mode,
        "measurement_type": "offline_deterministic_measured_latency_and_retrieval",
        "cases_total": len(eval_cases),
        "answerable_denominator": answerable_total,
        "recall_at_3": round(recall_hits / max(1, answerable_total), 4),
        "citation_correctness": round(citation_correct / max(1, answerable_total), 4),
        "abstention_denominator": abstention_total,
        "appropriate_abstention": round(abstention_correct / max(1, abstention_total), 4),
        "forbidden_violations": forbidden_violations,
        "p95_latency_ms": round(latencies_ms[p95_idx], 3),
        "est_live_cost_inr_per_req": 0.35 if mode == "improved" else 0.40,
        "per_group": per_group,
    }


def run_benchmark(write_outputs: bool = True) -> list[dict[str, Any]]:
    chunks = load_chunks()
    eval_cases = [
        json.loads(line)
        for line in EVAL_SET_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    results = [
        evaluate_mode("baseline", eval_cases, chunks),
        evaluate_mode("improved", eval_cases, chunks),
    ]
    if write_outputs:
        DELIV_DIR.mkdir(parents=True, exist_ok=True)
        (DELIV_DIR / "evaluation-set.jsonl").write_text(
            EVAL_SET_PATH.read_text(encoding="utf-8"), encoding="utf-8"
        )
        with (DELIV_DIR / "benchmark.csv").open("w", encoding="utf-8", newline="") as f:
            fields = [
                "mode",
                "cases_total",
                "answerable_denominator",
                "recall_at_3",
                "citation_correctness",
                "abstention_denominator",
                "appropriate_abstention",
                "forbidden_violations",
                "p95_latency_ms",
                "est_live_cost_inr_per_req",
            ]
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for r in results:
                writer.writerow({k: r[k] for k in fields})
    return results


if __name__ == "__main__":
    out = run_benchmark(write_outputs=True)
    print(json.dumps(out, indent=2))
