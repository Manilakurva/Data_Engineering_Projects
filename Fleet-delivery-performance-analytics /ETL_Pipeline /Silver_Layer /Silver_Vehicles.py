from pyspark import pipelines as dp

from pyspark.sql import functions as F

from Silver_logistics_layer import (
    clean_text,
    to_date_safe,
    to_number_safe,
    add_duplicate_rule,
    add_validation,
    add_rejection_metadata
)

@dp.materialized_view(name="silver_vehicles_validated")
def silver_vehicles_validated():


    df = spark.read.table("bronze_vehicles")


    df = clean_text(
        df,
        [
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "vehicle_status"
        ]
    )


    df = (
        df
        .withColumn("registration_number", F.upper("registration_number"))
        .withColumn("vehicle_type", F.upper("vehicle_type"))
        .withColumn("hub_name", F.initcap("hub_name"))
        .withColumn("vehicle_status", F.upper("vehicle_status"))
    )


    df = to_date_safe(df, "purchase_date", "yyyy-MM-dd")
    df = to_number_safe(df, "capacity_kg", "double")


    df = add_duplicate_rule(df, "vehicle_id")


    rules = [
        (
            F.col("vehicle_id").isNotNull() &
            (F.col("vehicle_id") != ""),
            "MISSING_VEHICLE_ID"
        ),
        (
            F.col("registration_number").isNotNull() &
            (F.col("registration_number") != ""),
            "MISSING_REGISTRATION"
        ),
        (
            F.col("hub_id").isNotNull() &
            (F.col("hub_id") != ""),
            "MISSING_HUB_ID"
        ),
        (
            F.col("vehicle_type").isin(
                "BIKE",
                "VAN",
                "TRUCK"
            ),
            "INVALID_VEHICLE_TYPE"
        ),
        (
            F.col("capacity_kg").isNotNull() &
            (F.col("capacity_kg") > 0),
            "INVALID_CAPACITY"
        ),
        (
            F.col("purchase_date").isNotNull() &
            (F.col("purchase_date") <= F.current_date()),
            "INVALID_PURCHASE_DATE"
        ),
        (
            F.col("vehicle_status").isin(
                "ACTIVE",
                "MAINTENANCE",
                "RETIRED"
            ),
            "INVALID_VEHICLE_STATUS"
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_VEHICLE_ID"
        )
    ]


    return add_validation(df, rules)




@dp.materialized_view(name="silver_vehicles")
def silver_vehicles():


    return (
        spark.read.table("silver_vehicles_validated")
        .filter(F.col("record_status") == "VALID")
        .drop(
            "record_status",
            "validation_reason",
            "duplicate_count"
        )
    )




@dp.materialized_view(name="silver_vehicles_rejected")
def silver_vehicles_rejected():


    df = (
        spark.read.table("silver_vehicles_validated")
        .filter(F.col("record_status") == "REJECTED")
    )


    return add_rejection_metadata(df)
