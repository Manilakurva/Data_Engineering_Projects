-- Databricks notebook source
SELECT *
FROM logistics.logistics_schema.gold_delivery_performance
LIMIT 20


-- COMMAND ----------

SELECT *
FROM logistics.logistics_schema.gold_route_performance
LIMIT 20;


-- COMMAND ----------

SELECT *
FROM logistics.logistics_schema.gold_driver_performance
LIMIT 20;


-- COMMAND ----------

SELECT *
FROM logistics.logistics_schema.gold_vehicle_performance
LIMIT 20;


-- COMMAND ----------

SELECT
    COUNT(*) AS silver_deliveries
FROM logistics.logistics_schema.silver_deliveries;



-- COMMAND ----------

SELECT
    SUM(total_deliveries) AS gold_deliveries
FROM logistics.logistics_schema.gold_delivery_performance;

-- COMMAND ----------

SELECT
    COUNT(*) AS silver_late_deliveries
FROM logistics.logistics_schema.silver_deliveries
WHERE delivery_status = 'DELIVERED'
  AND actual_delivery_time > promised_delivery_time;





-- COMMAND ----------

SELECT
    SUM(late_deliveries) AS gold_late_deliveries
FROM logistics.logistics_schema.gold_delivery_performance;

-- COMMAND ----------

