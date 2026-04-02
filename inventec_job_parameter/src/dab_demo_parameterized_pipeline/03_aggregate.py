# Databricks notebook source
catalog_name = dbutils.widgets.get("catalog_name")
print(f"Using catalog: {catalog_name}")
spark.sql(f"USE CATALOG {catalog_name}")

# Aggregate data
spark.sql("""
CREATE OR REPLACE TABLE default.event_summary AS
SELECT
  event_type,
  DATE(event_ts) AS event_date,
  COUNT(*) AS event_count
FROM default.raw_events
GROUP BY event_type, DATE(event_ts)
""")
print("Aggregate notebook completed successfully.")
