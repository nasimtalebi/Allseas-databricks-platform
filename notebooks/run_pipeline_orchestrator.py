# Databricks notebook orchestrator calling modular transformations from src/
from src.transformations.telemetry import clean_telemetry_df, enrich_with_active_vessels

silver_telemetry_tbl = "workspace.allseas_silver.vessel_telemetry_clean"
dim_vessel_tbl = "workspace.allseas_silver.dim_vessel"
gold_enriched_tbl = "workspace.allseas_gold.vessel_telemetry_enriched"

df_clean = clean_telemetry_df(spark.table(silver_telemetry_tbl))
df_enriched = enrich_with_active_vessels(df_clean, spark.table(dim_vessel_tbl))

df_enriched.write.format("delta").mode("overwrite").saveAsTable(gold_enriched_tbl)