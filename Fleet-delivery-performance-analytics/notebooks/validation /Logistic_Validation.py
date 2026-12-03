# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
tables = [
    "bronze_drivers",
    "bronze_vehicles",
    "bronze_routes",
    "bronze_deliveries",
    "silver_drivers",
    "silver_vehicles",
    "silver_routes",
    "silver_deliveries",
    "gold_delivery_performance",
    "gold_route_performance",
    "gold_driver_performance",
    "gold_vehicle_performance"
]


for table_name in tables:


    full_table_name = f"logistics.logistics_schema.{table_name}"


    df = spark.table(full_table_name)


    print(
        table_name,
        "Rows:",
        df.count()
    )


# COMMAND ----------

