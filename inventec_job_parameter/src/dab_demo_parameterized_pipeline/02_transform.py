# Databricks notebook source
catalog_name = dbutils.widgets.get("catalog_name")
print(f"Using catalog: {catalog_name}")
spark.sql(f"USE CATALOG {catalog_name}")

# Transform data
spark.sql("""
CREATE OR REPLACE VIEW default.transformed_events AS
SELECT
  event_id,
  event_type,
  event_ts,
  from_json(payload, 'struct<key:string, value:string>') AS parsed
FROM default.raw_events
""")
print("Transform notebook completed successfully.")
