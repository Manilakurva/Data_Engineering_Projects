# Airline Flight Operations Analytics Platform
## Business Review Questions and Answers

### Q1. Why do we keep raw data in the Bronze layer instead of cleaning it directly?

**Answer:**

We keep raw data in the Bronze layer because it preserves the original source data.

If any issues occur during data cleaning or transformation, we can refer back to the original data. It also helps with data auditing, troubleshooting, and reprocessing.

The Bronze layer acts as the foundation for the Silver and Gold layers.

---

### Q2. Why do we accept negative delay values but reject flights with more passengers than seat capacity?

**Answer:**

Negative delay means the flight departed earlier than its scheduled departure time. It is a valid situation, so we accept it and classify it as On Time.

However, if the passenger count is greater than the aircraft's seat capacity, the record is considered invalid because it violates a business rule.

Therefore, negative delays are accepted, but passenger counts exceeding seat capacity are rejected.

---

### Q3. Why do we use `flight_id` to identify duplicates instead of `flight_number`?

**Answer:**

We use `flight_id` because it uniquely identifies each flight record.

A `flight_number` can repeat on different dates because the same airline operates the same flight number regularly.

For example, the same flight number may operate on Monday and Tuesday. These are two different flight records.

Therefore, `flight_id` is the correct column for identifying duplicate records.

---

### Q4. How does TIMESTAMPDIFF calculate missing delay minutes? What happens if the timestamps are swapped?

**Answer:**

We use the SQL `TIMESTAMPDIFF` function to calculate the difference between scheduled departure and actual departure.

Formula:

```sql
TIMESTAMPDIFF(
    MINUTE,
    scheduled_departure,
    actual_departure
)
```

For example:

- Scheduled departure: 10:00 AM
- Actual departure: 10:30 AM
- Calculated delay: 30 minutes

If the actual departure is earlier than the scheduled departure, the result will be negative.

If we swap the timestamps, the result will have the opposite sign, which can lead to incorrect delay classification.

---

### Q5. Why do we calculate load factor using SUM(passengers) / SUM(seat_capacity) instead of taking the average of individual flight load factors?

**Answer:**

We use the ratio of total passengers to total seat capacity because flights may have different aircraft capacities.

The formula is:

```sql
(SUM(passengers) * 100.0) / SUM(seat_capacity)
```

This calculates the overall percentage of available seats occupied across all flights.

Taking the average of individual flight load factors gives every flight equal weight, even when their seat capacities are different.

Therefore, the ratio of totals gives a more accurate overall load factor.

---

### Q6. Why do we multiply by 100.0 instead of 100 when calculating percentages?

**Answer:**

We multiply by 100.0 to help ensure decimal-based percentage calculations.

In SQL, dividing two integer values can produce an integer result in some contexts, depending on the SQL engine and data types.

Using `100.0` helps retain decimal precision and avoids unintended integer arithmetic.

For example, a percentage can be displayed as 85.75% instead of being rounded to a whole number.

---

### Q7. Which airline has the best on-time performance, and what is the most common delay reason?

**Answer:**

To answer this question, we analyze the airline summary and delay summary data from the Gold layer.

The airline with the highest on-time percentage has the best on-time performance.

The most common delay reason is identified by counting flights for each delay reason and finding the highest count.

**My project results:**

- Best on-time airline: [Enter airline name from your query result]
- Highest on-time percentage: [Enter percentage]
- Most common delay reason: [Enter delay reason]

The actual results should be taken from the Gold tables after running the pipeline.

---

### Q8. Which dashboard tool did you choose, and why?

**Answer:**

I used [Power BI / Databricks Dashboards — enter the tool you actually used] to visualize the transformed Gold layer data.

The dashboard helps users understand airline operations through KPIs, charts, and visual reports.

It provides insights into:

- Total flights and passengers
- Ticket revenue
- Airline performance
- Route-wise revenue
- Flight delay analysis
- Data quality and reconciliation

The dashboard makes complex data easier to understand and supports business decision-making.

---

## Conclusion

Through this project, I learned how to build an end-to-end data pipeline using Azure Databricks and Lakeflow Spark Declarative Pipelines.

I gained practical experience in data ingestion, data cleaning, transformation, data quality validation, business aggregation, and dashboard development.

This project helped me understand how raw data can be transformed into meaningful business insights using Data Engineering concepts.
