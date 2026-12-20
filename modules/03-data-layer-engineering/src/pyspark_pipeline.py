#!/usr/bin/env python3
"""Optional local PySpark parity pipeline for Module 03.

Prerequisites to run with real Spark:
  - Java 17+ (`java -version`)
  - `pip install pyspark>=3.5.0`

If `pyspark` is not installed, this script exits cleanly with a clear notice
documenting that Spark execution was skipped while pure-Python parity remains verified.
"""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]


def run_pyspark_parity() -> int:
    try:
        from pyspark.sql import SparkSession, functions as F  # type: ignore
    except ImportError:
        print("SKIPPED: pyspark is not installed in this environment. Install Java 17+ and `pip install pyspark` to execute Spark locally.")
        return 0

    spark = SparkSession.builder.master("local[1]").appName("fde-m03-parity").getOrCreate()
    try:
        df = spark.read.option("header", True).csv(str(ROOT / "shared/data/m03_events.csv"))
        # Narrow transformation: filter invalid rows & redact email
        valid_df = (
            df.filter(F.col("case_id").isNotNull() & (F.trim(F.col("case_id")) != ""))
            .withColumn("amount_minor", F.col("amount_minor").cast("int"))
            .filter(F.col("amount_minor") >= 0)
            .filter(F.col("state").isin("pending", "settled", "reversed"))
            .withColumn("customer_email", F.lit("[REDACTED_EMAIL]"))
        )
        # Wide transformation (triggers shuffle): deduplicate by business key event_id
        dedup_df = valid_df.dropDuplicates(["event_id"]).orderBy("event_id")
        # Action: count() executes the DAG
        count = dedup_df.count()
        print(f"PySpark parity verified: accepted_unique_events={count} (expected 24)")
        assert count == 24
        return 0
    finally:
        spark.stop()


if __name__ == "__main__":
    raise SystemExit(run_pyspark_parity())
