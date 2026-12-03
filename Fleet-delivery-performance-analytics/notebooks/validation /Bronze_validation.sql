-- Databricks notebook source
SELECT COUNT(*)
FROM
  logistics.logistics_schema.bronze_drivers;

-- COMMAND ----------

SELECT COUNT(*)
FROM logistics.logistics_schema.bronze_vehicles;





-- COMMAND ----------

SELECT COUNT(*)
FROM logistics.logistics_schema.bronze_routes;



-- COMMAND ----------

SELECT COUNT(*)
FROM logistics.logistics_schema.bronze_deliveries;

-- COMMAND ----------

SELECT
    source_file_name,
    ingestion_timestamp,
    COUNT(*) AS total_records
FROM logistics.logistics_schema.bronze_deliveries
GROUP BY
    source_file_name,
    ingestion_timestamp;


-- COMMAND ----------

