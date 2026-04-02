# Databricks notebook source
catalog_name = dbutils.widgets.get("catalog_name")
print(f"Using catalog: {catalog_name}")
spark.sql(f"USE CATALOG {catalog_name}")

# Ingest raw data
spark.sql("""
CREATE TABLE IF NOT EXISTS default.raw_events (
  event_id STRING,
  event_type STRING,
  event_ts TIMESTAMP,
  payload STRING
)
""")
print("Ingest notebook completed successfully.")
