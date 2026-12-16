# Allseas-databricks-platform
# Allseas Databricks Platform (Medallion Architecture)

A modular PySpark and Delta Lake data engineering project modeling marine vessel telemetry and operational enrichment following the **Bronze / Silver / Gold** Medallion architecture, governance practices, data quality gates, and CI/CD-ready structure.

## Architecture Overview
- **Bronze Layer:** Raw ingested telemetry and reference data with explicit schemas and metadata tracking.
- **Silver Layer:** Deduplicated, validated, and standardized datasets (`vessel_telemetry_clean`, `dim_vessel` with SCD Type 2 concepts) and DQ audit logging.
- **Gold Layer:** Analytics-ready enriched tables (`vessel_telemetry_enriched`) optimized for downstream BI and reporting.

## Project Structure
- `src/transformations/`: Reusable PySpark transformation functions (`telemetry.py`).
- `notebooks/`: Lightweight pipeline orchestrators (`run_pipeline_orchestrator.py`).
- `tests/`: Automated unit tests using `pytest` (`test_telemetry.py`).
- `databricks.yml`: Databricks Asset Bundle configuration for `dev` and `prod` targets.

## Running Unit Tests Locally
```bash
pytest -v
