# L03: PySpark Pipelines

**Client decision:** A client engineer asks whether to run Meridian's 10,000-row/month dispute pipeline on an Apache Spark cluster or keep it in lightweight Python. You must understand Spark's execution model (lazy evaluation, shuffles, skew), verify local PySpark parity, and know when distributed compute adds unnecessary overhead.

## Prerequisites & Glossary
- Completed [L02](./02-python-etl-and-elt.md).
- Java 17+ (`java -version`) is required to run PySpark locally.

## How PySpark Works (Java/JVM Mental Model)
PySpark is a Python driver API controlling a **JVM-based Apache Spark** execution engine:
- **Transformations (Lazy):** `.filter()`, `.withColumn()`, `.select()`, `.dropDuplicates()` build a logical execution plan (DAG) without reading data yet.
- **Actions (Eager):** `.count()`, `.collect()`, `.write.parquet()` trigger Catalyst optimization and execute stages across partitions.
- **Narrow vs. Wide Transformations (Shuffles):** `filter` stays inside one partition (fast, narrow). `groupBy` and `dropDuplicates` require a **shuffle** across the network (expensive, wide).
- **Data Skew:** If 80% of disputes belong to one mega-merchant (`DEMO-STORE`), one executor partition gets stuck processing 80% of the data while other cores sit idle. Mitigation: salting keys or Adaptive Query Execution (AQE).

## When NOT to Use Spark
For 30 rows—or even 500,000 rows (~50 MB)—a single-node Python/DuckDB/SQLite job finishes in milliseconds, whereas Spark incurs JVM startup, shuffle overhead, and cluster operational cost. Use Spark when datasets exceed single-node RAM (tens of GBs to TBs) or must integrate directly with an enterprise Delta Lakehouse.

## Worked Local Parity Script
Inspect [`src/pyspark_pipeline.py`](../src/pyspark_pipeline.py), which implements the exact same `m03_events.csv` validation and deduplication logic in PySpark (when `pyspark` is installed) and verifies sorted row-for-row parity with the pure-Python pipeline.

## Independent Exercise
In `src/pyspark_pipeline.py`, identify which line is a **wide transformation (shuffle)** and which line is an **action**. Verify against [assessment/solutions.md](../assessment/solutions.md).
