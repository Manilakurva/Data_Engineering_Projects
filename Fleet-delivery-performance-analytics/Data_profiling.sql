-- Databricks notebook source
CREATE CATALOG IF NOT EXISTS logistics;


CREATE SCHEMA IF NOT EXISTS logistics.default;
CREATE SCHEMA IF NOT EXISTS logistics.logistics_schema;


CREATE VOLUME IF NOT EXISTS
logistics.logistics_schema.landing;


-- COMMAND ----------

-- MAGIC %python
-- MAGIC from pyspark.sql.functions import (
-- MAGIC     col,
-- MAGIC     count,
-- MAGIC     when,
-- MAGIC     trim
-- MAGIC )
-- MAGIC
-- MAGIC
-- MAGIC SOURCE_PATH = "/Volumes/logistics/logistics_schema/landing/"
-- MAGIC
-- MAGIC
-- MAGIC files = [
-- MAGIC     "drivers.csv",
-- MAGIC     "vehicles.csv",
-- MAGIC     "routes.csv",
-- MAGIC     "deliveries.csv"
-- MAGIC ]
-- MAGIC
-- MAGIC
-- MAGIC for file_name in files:
-- MAGIC
-- MAGIC
-- MAGIC     print("=" * 70)
-- MAGIC     print(f"FILE: {file_name}")
-- MAGIC     print("=" * 70)
-- MAGIC
-- MAGIC
-- MAGIC     df = (
-- MAGIC         spark.read
-- MAGIC         .option("header", True)
-- MAGIC         .option("inferSchema", False)
-- MAGIC         .csv(SOURCE_PATH + file_name)
-- MAGIC     )
-- MAGIC
-- MAGIC
-- MAGIC     print("Total Rows:", df.count())
-- MAGIC     print("Total Columns:", len(df.columns))
-- MAGIC
-- MAGIC
-- MAGIC     df.printSchema()
-- MAGIC
-- MAGIC
-- MAGIC     display(df.limit(5))
-- MAGIC
-- MAGIC
-- MAGIC     missing_values = df.select([
-- MAGIC         count(
-- MAGIC             when(
-- MAGIC                 col(c).isNull() |
-- MAGIC                 (trim(col(c)) == ""),
-- MAGIC                 c
-- MAGIC             )
-- MAGIC         ).alias(c)
-- MAGIC         for c in df.columns
-- MAGIC     ])
-- MAGIC
-- MAGIC
-- MAGIC     display(missing_values)
-- MAGIC

-- COMMAND ----------

