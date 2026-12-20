# L03 — Scaling with PySpark Pipelines & Data Skew

## Client Decision

Meridian's pilot processes 30 synthetic events and 10,000 monthly disputes cleanly in single-node Python. Next year, the card issuer wants to ingest **50 million historical card transactions** for enterprise analytics. When do you switch from Python to **PySpark**, and what JVM prerequisites and shuffle pitfalls must you manage?

## Terminology & First Principles

- **When Python Suffices (< ~1–5 GB):** Single-node Python/Pandas/DuckDB is faster to develop, cheaper to run, and simpler to debug (`src/pipeline.py`).
- **When PySpark Is Justified (> ~10–50 GB or distributed lakehouse):** Apache Spark partitions data across worker nodes, executes lazy DAG transformations, and writes columnar Parquet/Delta tables natively.
- **Narrow vs. Wide Transformations:**
  - *Narrow (`filter`, `withColumn`, `select`):* Execute in-memory per partition with zero network shuffle.
  - *Wide (`groupBy`, `join`, `dropDuplicates`):* Trigger a network **shuffle** across executors—the #1 cause of OOMs and straggler tasks under **data skew** (e.g., one mega-merchant like `DEMO-STORE` holding 40% of all rows).

*Java / Spring Boot Parallel:* PySpark is a Python API controlling a **JVM Spark driver/executor** via Py4J—that is why `JAVA_HOME` (JDK 11 or 17) is a hard prerequisite even though you write Python code!

### PySpark Lazy DAG Execution & Skew Mitigation

```mermaid
flowchart LR
    R["1. Read CSV / Parquet<br/>(Lazy DataFrame)"] --> N1["2. Narrow: Filter & Redact<br/>(No Shuffle — Partition Local)"]
    N1 --> W1{"3. Wide: Join / GroupBy<br/>(Network Shuffle)"}
    W1 -->|"Small Policy Table (<10 MB)"| BC["Broadcast Join<br/>(Avoids Shuffle Completely!)"]
    W1 -->|"Skewed Merchant Key"| SALT["Key Salting / AQE<br/>(Splits Hot Partition)"]
    BC --> WR["4. Action: Write Parquet / Delta<br/>(Triggers DAG Execution)"]
    SALT --> WR
```

## Worked Example — Parity Between `pipeline.py` and `src/pyspark_pipeline.py`

In [`../src/pyspark_pipeline.py`](../src/pyspark_pipeline.py):
- **Validation & Redaction (Narrow):** `F.when(F.col("amount_minor") < 0, "negative_amount_minor")` + `F.lit("[REDACTED_EMAIL]")`.
- **Policy Join (Broadcast):** Because `policies.json` is tiny (< 1 MB), wrapping it in `F.broadcast(policies_df)` ships a copy to each executor and eliminates a costly shuffle against 50M transactions.
- **Local Verification Boundary:** Running `pyspark_pipeline.py` requires installing `pyspark` and having `JDK 11/17` configured (`java -version`). Our offline test suite verifies parity using pure Python `pipeline.py` and explicitly marks PySpark execution as optional/untested locally.

## Where It Fails & Anti-Patterns

1. **Calling `.collect()` on 50M Rows:** Pulls the entire distributed dataset into the single JVM driver heap and crashes with `OutOfMemoryError`.
2. **Python UDFs Inside Hot Loops:** Serializing every row between JVM and Python workers via Py4J is 10–50× slower than built-in `pyspark.sql.functions` (`F.regexp_replace`, `F.sha2`).

## Hands-On Exercise

Inspect [`../src/pyspark_pipeline.py`](../src/pyspark_pipeline.py) and identify why `F.lit("[REDACTED_EMAIL]")` is preferred over a Python `@udf` for redacting `customer_email`.
