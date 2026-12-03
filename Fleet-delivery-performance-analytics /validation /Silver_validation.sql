-- Databricks notebook source
SELECT COUNT(*) FROM logistics.logistics_schema.silver_drivers;


-- COMMAND ----------

SELECT COUNT(*) FROM logistics.logistics_schema.silver_vehicles;


-- COMMAND ----------

SELECT COUNT(*) FROM logistics.logistics_schema.silver_routes;


-- COMMAND ----------

SELECT COUNT(*) FROM logistics.logistics_schema.silver_deliveries;


-- COMMAND ----------

SELECT * FROM logistics.logistics_schema.silver_drivers_rejected;


-- COMMAND ----------

SELECT * FROM logistics.logistics_schema.silver_vehicles_rejected;


-- COMMAND ----------

SELECT * FROM logistics.logistics_schema.silver_routes_rejected;


-- COMMAND ----------

SELECT * FROM logistics.logistics_schema.silver_deliveries_rejected;


-- COMMAND ----------

SELECT
    validation_reason,
    COUNT(*) AS rejected_records
FROM logistics.logistics_schema.silver_deliveries_rejected
GROUP BY validation_reason
ORDER BY rejected_records DESC;


-- COMMAND ----------


SELECT
    (SELECT COUNT(*) FROM logistics.logistics_schema.bronze_deliveries)
        AS bronze_records,


    (SELECT COUNT(*) FROM logistics.logistics_schema.silver_deliveries)
        AS valid_records,


    (SELECT COUNT(*) FROM logistics.logistics_schema.silver_deliveries_rejected)
        AS rejected_records;


-- COMMAND ----------

