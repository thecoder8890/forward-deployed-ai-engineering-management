# Environment Setup & Commands

Every core script, lab, unit test, and the offline end-to-end capstone demo in this repository runs using the **Python 3 standard library** with zero paid accounts or cloud credentials required.

## Tested Environment

- **OS:** macOS (also compatible with Linux / Ubuntu 22.04+)
- **Python:** Tested on `Python 3.13.18` (supports Python 3.10+)
- **Java (optional, for PySpark lab in Module 03):** `/usr/bin/java` (OpenJDK 17+ recommended for PySpark 3.5+)
- **Docker (optional, for container lab in Module 06):** Docker Desktop or Docker Engine 24+

## Quick Start (Zero External Dependencies)

From the repository root (`forward-deployed-ai-engineering-management/`):

```bash
# 1. Verify Python version
python3 --version

# 2. Validate repository structure, hours, links, and grading totals
python3 shared/tools/validate_repo.py

# 3. Run all core unit tests (standard library unittest)
python3 -m unittest discover -s . -p "test_*.py" -v

# 4. Run the deterministic offline end-to-end capstone demo
python3 shared/tools/run_demo.py
```

## Optional Virtual Environment & Extras

Only needed if you want to run the optional FastAPI server, PySpark local runner, pandas exercises, or live LLM provider integrations.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Optional Live LLM & Cloud Integrations

Copy `.env.example` to `.env` and populate keys only if you intentionally opt into live API calls:

```bash
cp .env.example .env
```

- **Cost safety:** Core tests and `shared/tools/run_demo.py` default to `FDE_MODE=offline` and never call paid APIs or provision cloud resources.
- **Estimated live API cost (if enabled):** Running the 24-case evaluation set against a mid-tier hosted LLM (~1,500 input tokens + ~350 output tokens per case) consumes roughly 36K input tokens and 8.4K output tokens per run—typically under USD 0.15 per run depending on provider pricing.
- **PySpark prerequisite (Module 03):** Requires Java 17 (`brew install openjdk@17` on macOS or `sudo apt-get install openjdk-17-jdk` on Ubuntu) and `pip install pyspark`. If PySpark is not installed, `modules/03-data-layer-engineering/src/pyspark_pipeline.py` documents the exact PySpark code and verifies parity against the pure-Python pipeline.
- **Docker prerequisite (Module 06):** If Docker is unavailable, Module 06 provides a local Python HTTP rehearsal (`modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py`) and documents which container-specific checks remain untested.

## Key Commands Reference

| Purpose | Command (run from repo root) |
|---|---|
| Validate repo structure & links | `python3 shared/tools/validate_repo.py` |
| Run validator self-tests | `python3 -m unittest shared/tools/test_validate_repo.py -v` |
| Run full offline capstone demo | `python3 shared/tools/run_demo.py` |
| Run bridge Python/SQL tests | `python3 -m unittest discover -s preparation/python-and-sql -p "test_*.py" -v` |
| Run Module 03 ETL pipeline | `python3 modules/03-data-layer-engineering/src/pipeline.py` |
| Run Module 04 RAG benchmark | `python3 modules/04-foundation-models-to-production/src/eval_runner.py` |
| Run Module 05 agent approval tests | `python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v` |
| Run Module 06 rollback rehearsal | `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py` |
| Run Module 08 ROI calculator | `python3 modules/08-costing-roi-and-economics/deliverables/calculator.py` |
| Run Module 09 security control tests | `python3 -m unittest discover -s modules/09-security-compliance-and-governance/tests -p "test_*.py" -v` |
