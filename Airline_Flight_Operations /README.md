# ✈️ Airline Flight Operations Analytics Platform
### End-to-End Data Engineering Project using Azure Databricks & Lakeflow Spark Declarative Pipelines

##  Project Overview

The Airline Flight Operations Analytics Platform is an end-to-end Data Engineering project developed using Azure Databricks and Lakeflow Spark Declarative Pipelines.

The main objective of this project is to build a data pipeline that processes raw airline flight data, cleans and transforms it, and generates meaningful business insights.

The project follows the **Medallion Architecture (Bronze, Silver, and Gold)** to organize data into different processing layers.

The final transformed data is used to analyze airline performance, flight delays, route performance, passenger details, ticket revenue, and data quality.

##  Project Objectives

- Build an end-to-end data pipeline using Azure Databricks.
- Implement Medallion Architecture (Bronze → Silver → Gold).
- Ingest raw airline flight data into the Bronze layer.
- Clean and validate data in the Silver layer.
- Create business-level summary tables in the Gold layer.
- Implement data quality checks and reconciliation.
- Analyze airline performance, flight delays, and route revenue.
- Build dashboards to present business insights.

##  Technologies Used

- Azure Databricks
- Lakeflow Spark Declarative Pipelines
- Databricks SQL
- SQL
- Medallion Architecture
- Power BI / Databricks Dashboards (based on the dashboard implementation)

##  Dataset Description

The project uses a synthetic airline flight dataset named:

`airline_flights_raw.csv`

**Dataset Information:**

| Description | Details |
|---|---|
| Total Records | 1,365 |
| Total Columns | 20 |
| Data Type | Airline Flight Operations |
| Coverage | Domestic flights in India |
| Year | 2025 |
| Airlines | 5 |
| Cities | 10 |
| Aircraft Types | ATR 72, Airbus A320, Boeing 737 |

### Dataset Columns

- flight_id
- flight_number
- airline
- aircraft_id
- aircraft_type
- flight_date
- day_of_week
- origin_city
- destination_city
- origin_region
- distance_km
- scheduled_departure
- actual_departure
- delay_minutes
- delay_reason
- seat_capacity
- passengers
- avg_fare
- ticket_revenue
- fuel_cost

Each row represents one flight operating on a particular date.

**Important:** `flight_id` uniquely identifies a flight record, whereas `flight_number` can repeat across different dates.

##  Data Architecture

This project follows the Medallion Architecture.

### 1. Bronze Layer – Raw Data Ingestion

The Bronze layer stores the raw airline flight data.

**Activities:**
- Ingest raw CSV data.
- Create a Bronze streaming table.
- Capture source file information.
- Add data ingestion timestamps.
- Preserve the original data for further processing.

**Table Name:** `bronze_airline_flights`

### 2. Silver Layer – Data Cleaning and Transformation

The Silver layer is responsible for cleaning and validating the raw data.

**Data Cleaning Activities:**
- Remove duplicate records using `flight_id`.
- Remove unnecessary whitespace.
- Standardize text formats.
- Handle missing airline and delay reason values.
- Calculate missing delay minutes.
- Calculate missing ticket revenue.
- Identify invalid passenger counts.
- Identify negative average fares.
- Separate valid and rejected records.

**Tables:**
- `silver_flights_clean`
- `silver_flights_rejected`

### 3. Gold Layer – Business-Level Aggregation

The Gold layer contains transformed and aggregated data for business analysis and reporting.

**Business Tables:**

| Table Name | Purpose |
|---|---|
| gold_monthly_flights | Monthly flight and revenue trends |
| gold_airline_summary | Airline performance analysis |
| gold_route_summary | Route-wise flight and revenue analysis |
| gold_delay_summary | Flight delay analysis |
| gold_data_quality | Data quality and validation summary |

## 🧹 Data Quality Rules

The following data quality rules are considered in this project:

| Data Quality Issue | Business Rule |
|---|---|
| Duplicate Flights | Identify duplicates using flight_id |
| Missing Airline | Replace with Unknown |
| Missing Delay Reason | Replace with Unknown |
| Missing Delay Minutes | Calculate using scheduled and actual departure |
| Missing Ticket Revenue | Calculate using passengers × average fare |
| Passengers Greater Than Capacity | Reject the record |
| Negative Passengers | Reject the record |
| Negative Average Fare | Reject the record |
| Negative Delay | Accept as an early departure |

### Delay Classification

| Delay Minutes | Delay Category |
|---|---|
| 0 to 15 minutes | On Time |
| 16 to 60 minutes | Minor Delay |
| Above 60 minutes | Major Delay |

Negative delay values are also considered On Time because the flight departed earlier than scheduled.

## 📊 Business Metrics

The following metrics are used for business analysis:

**1. Total Flights**

Total number of valid flight records.

**2. Total Passengers**

Total passengers carried by all flights.

**3. Ticket Revenue**

Ticket Revenue = Passengers × Average Fare

**4. Load Factor Percentage**

Load Factor (%) = (Total Passengers / Total Seat Capacity) × 100

**5. On-Time Performance**

On-Time Percentage = (On-Time Flights / Total Flights) × 100

A flight is considered On Time when its delay is 15 minutes or less.

**6. Flight Delay Analysis**

Flights are categorized into:
- On Time
- Minor Delay
- Major Delay

##  Dashboard Development

The dashboard is designed to provide an overview of airline operations and business performance.

### Page 1 – Flight Operations Overview

Key metrics:
- Total Flights
- Total Passengers
- Ticket Revenue
- Delayed Flights
- Monthly Revenue Trends
- Airline-wise On-Time Performance

### Page 2 – Airline, Route & Delay Analysis

Analysis includes:
- Airline Performance
- Top 10 Routes by Revenue
- Flights by Delay Category
- Delay Reason Analysis

### Page 3 – Data Quality Analysis

Analysis includes:
- Total Bronze Records
- Total Clean Records
- Total Rejected Records
- Duplicate Records
- Data Quality Issues
- Data Reconciliation Status

##  Data Pipeline Flow

The complete data processing flow:

```text
       Raw Airline CSV Dataset
                 |
                 v
          Bronze Layer
        (Raw Data Ingestion)
                 |
                 v
          Silver Layer
      (Cleaning & Validation)
                 |
          +------+------+
          |             |
          v             v
     Clean Data    Rejected Data
          |
          v
          Gold Layer
     (Business Aggregation)
          |
          v
    Business Summary Tables
          |
          v
        Dashboard
          |
          v
     Business Insights
```

##  Business Requirements

| Requirement ID | Business Requirement |
|---|---|
| BR-01 | Analyze monthly flight trends |
| BR-02 | Analyze airline performance |
| BR-03 | Analyze route performance |
| BR-04 | Identify flight delays and delay reasons |
| BR-05 | Monitor data quality |
| BR-06 | Validate data reconciliation |
| BR-07 | Ensure pipeline repeatability |
| BR-08 | Develop an interactive dashboard |

##  Data Reconciliation

Data reconciliation is performed to validate the movement of records across the pipeline.

The main objective is to ensure that records are properly accounted for during data processing.

Expected source records: **1,365**

Expected clean records: **1,321** (reference value from the project requirements; verify against the actual pipeline output).

The rejected and duplicate counts should be updated using the actual validation results.

**Reconciliation Rule:**

Total Bronze Records = Clean Records + Rejected Records + Duplicate Records

For accurate reconciliation, duplicate, rejected, and clean records must be counted as separate, non-overlapping categories.

##  Project Repository Structure

```text
Airline-Flight-Operations-Analytics/
│
├── README.md
│
├── data/
│   └── airline_flights_raw.csv
│
├── pipeline/
│   ├── bronze/
│   │   └── bronze_transformation.sql
│   │
│   ├── silver/
│   │   └── silver_transformation.sql
│   │
│   └── gold/
│       └── gold_transformation.sql
│
├── validation/
│   └── reconciliation_queries.sql
│
├── docs/
│   ├── data_quality_rules.md
│   └── review_questions.md
│
└── images/
    ├── architecture.png
    ├── pipeline_lineage.png
    └── dashboard.png
```

*Note: Add the folders and files that you have actually created. You can update this structure as your project develops.*

##  Project Execution Steps

1. Upload the raw airline CSV dataset to the Databricks Volume.
2. Create the required catalog and schema.
3. Create the Bronze streaming table.
4. Build the Silver layer for cleaning and validation.
5. Create separate clean and rejected datasets.
6. Develop Gold business aggregation tables.
7. Perform data quality checks.
8. Execute reconciliation queries.
9. Connect the Gold tables to the dashboard.
10. Analyze the final business insights.

##  Key Learnings

Through this project, I gained practical experience in:

- Understanding end-to-end data engineering workflows.
- Implementing Medallion Architecture.
- Working with Lakeflow Spark Declarative Pipelines.
- Performing data ingestion and transformation.
- Applying SQL-based data cleaning techniques.
- Implementing data quality checks.
- Creating business-level aggregation tables.
- Understanding data reconciliation.
- Building dashboards for business reporting.

## Future Enhancements

- Automate pipeline execution and monitoring.
- Implement advanced data quality checks.
- Add real-time flight data ingestion.
- Improve pipeline performance.
- Add more business KPIs and visualizations.

##  Author

**Manila**

Data Engineering Learner | SQL | Python | Azure Databricks | Power BI

This project is part of my Data Engineering learning journey at **Innomatics Research Labs**.

---

⭐ If you find this project useful, feel free to explore the repository.
