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

@dp.materialized_view(name="silver_routes_validated")
def silver_routes_validated():


    df = spark.read.table("bronze_routes")


    df = clean_text(
        df,
        [
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type"
        ]
    )


    df = (
        df
        .withColumn("origin_hub_name", F.initcap("origin_hub_name"))
        .withColumn("destination_city", F.initcap("destination_city"))
        .withColumn("route_type", F.upper("route_type"))
    )


    for column_name in [
        "distance_km",
        "standard_hours"
    ]:


        df = to_number_safe(df, column_name, "double")


    df = add_duplicate_rule(df, "route_id")


    rules = [
        (
            F.col("route_id").isNotNull() &
            (F.col("route_id") != ""),
            "MISSING_ROUTE_ID"
        ),
        (
            F.col("origin_hub_id").isNotNull() &
            (F.col("origin_hub_id") != ""),
            "MISSING_HUB_ID"
        ),
        (
            F.col("destination_city").isNotNull() &
            (F.col("destination_city") != ""),
            "MISSING_DESTINATION"
        ),
        (
            F.col("distance_km").isNotNull() &
            (F.col("distance_km") > 0),
            "INVALID_DISTANCE"
        ),
        (
            F.col("route_type").isin(
                "CITY",
                "INTERCITY"
            ),
            "INVALID_ROUTE_TYPE"
        ),
        (
            F.col("standard_hours").isNotNull() &
            (F.col("standard_hours") > 0),
            "INVALID_STANDARD_HOURS"
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_ROUTE_ID"
        )
    ]


    return add_validation(df, rules)




@dp.materialized_view(name="silver_routes")
def silver_routes():


    return (
        spark.read.table("silver_routes_validated")
        .filter(F.col("record_status") == "VALID")
        .drop(
            "record_status",
            "validation_reason",
            "duplicate_count"
        )
    )




@dp.materialized_view(name="silver_routes_rejected")
def silver_routes_rejected():


    df = (
        spark.read.table("silver_routes_validated")
        .filter(F.col("record_status") == "REJECTED")
    )


    return add_rejection_metadata(df)
