from pyspark import pipelines as dp

from pyspark.sql import functions as F

from Silver_logistics_layer import (
    clean_text,
    to_date_safe,
    to_number_safe,
    add_duplicate_rule,
    add_validation,
    add_rejection_metadata,
    to_timestamp_safe
)

@dp.materialized_view(name="silver_deliveries_validated")
def silver_deliveries_validated():


    df = spark.read.table("bronze_deliveries")


    df = clean_text(
        df,
        [
            "delivery_id",
            "route_id",
            "driver_id",
            "vehicle_id",
            "delivery_status",
            "delay_reason"
        ]
    )


    df = (
        df
        .withColumn("delivery_status", F.upper("delivery_status"))
        .withColumn("delay_reason", F.upper("delay_reason"))
    )


    for column_name in [
        "dispatch_time",
        "promised_delivery_time",
        "actual_delivery_time"
    ]:


        df = to_timestamp_safe(
            df,
            column_name,
            "yyyy-MM-dd HH:mm:ss"
        )


    df = to_number_safe(df, "package_weight_kg", "double")


    df = add_duplicate_rule(df, "delivery_id")


    rules = [
        (
            F.col("delivery_id").isNotNull() &
            (F.col("delivery_id") != ""),
            "MISSING_DELIVERY_ID"
        ),
        (
            F.col("route_id").isNotNull() &
            (F.col("route_id") != ""),
            "MISSING_ROUTE_ID"
        ),
        (
            F.col("driver_id").isNotNull() &
            (F.col("driver_id") != ""),
            "MISSING_DRIVER_ID"
        ),
        (
            F.col("vehicle_id").isNotNull() &
            (F.col("vehicle_id") != ""),
            "MISSING_VEHICLE_ID"
        ),
        (
            F.col("dispatch_time").isNotNull(),
            "INVALID_DISPATCH_TIME"
        ),
        (
            F.col("promised_delivery_time").isNotNull() &
            (
                F.col("promised_delivery_time") >
                F.col("dispatch_time")
            ),
            "INVALID_PROMISED_TIME"
        ),
        (
            F.col("package_weight_kg").isNotNull() &
            (F.col("package_weight_kg") > 0),
            "INVALID_PACKAGE_WEIGHT"
        ),
        (
            F.col("delivery_status").isin(
                "DELIVERED",
                "FAILED",
                "IN_TRANSIT"
            ),
            "INVALID_DELIVERY_STATUS"
        ),
        (
            (
                (F.col("delivery_status") == "DELIVERED") &
                F.col("actual_delivery_time").isNotNull() &
                (
                    F.col("actual_delivery_time") >
                    F.col("dispatch_time")
                )
            ) |
            (
                F.col("delivery_status").isin(
                    "FAILED",
                    "IN_TRANSIT"
                ) &
                F.col("actual_delivery_time").isNull()
            ),
            "DELIVERY_STATUS_MISMATCH"
        ),
        (
            F.col("delay_reason").isNull() |
            F.col("delay_reason").isin(
                "TRAFFIC",
                "WEATHER",
                "VEHICLE_BREAKDOWN",
                "CUSTOMER_UNAVAILABLE",
                "ADDRESS_ISSUE"
            ),
            "INVALID_DELAY_REASON"
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_DELIVERY_ID"
        )
    ]


    return add_validation(df, rules)




@dp.materialized_view(name="silver_deliveries")
def silver_deliveries():


    return (
        spark.read.table("silver_deliveries_validated")
        .filter(F.col("record_status") == "VALID")
        .drop(
            "record_status",
            "validation_reason",
            "duplicate_count"
        )
    )




@dp.materialized_view(name="silver_deliveries_rejected")
def silver_deliveries_rejected():


    df = (
        spark.read.table("silver_deliveries_validated")
        .filter(F.col("record_status") == "REJECTED")
    )


    return add_rejection_metadata(df)
