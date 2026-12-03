# Fleet & Delivery Performance Analytics

## Project Overview

This project focuses on building an end-to-end Data Engineering pipeline for analysing fleet operations and delivery performance using Databricks.

The objective is to analyse delivery delays, route performance, driver efficiency, vehicle performance and fleet utilisation. The project uses delivery-related datasets to transform raw data into structured and meaningful business insights.

## Technologies Used

- Databricks
- PySpark
- Python
- Delta Lake
- Auto Loader
- Lakeflow Spark Declarative Pipelines
- Databricks Workflows
- Databricks AI/BI Dashboards
- Medallion Architecture

## Project Architecture

The project follows the Medallion Architecture:

- **Bronze Layer:** Ingests raw CSV files and stores the data in Delta tables.
- **Silver Layer:** Performs data cleaning, standardisation, validation and duplicate handling.
- **Gold Layer:** Creates business-level aggregated datasets for analytics and reporting.

## Dataset Description

The project uses four datasets:

1. Drivers
2. Vehicles
3. Routes
4. Deliveries

The datasets contain delivery information from January to June 2026.

## Dashboard Development

Created a Databricks AI/BI Dashboard with three pages:

### 1. Delivery Overview
- Total Deliveries
- On-time Delivery Rate
- Late Deliveries
- Average Delay Minutes
- Daily On-time Rate Trend
- Late Deliveries by Hub
- Delay Reasons
- City vs Intercity Performance

### 2. Routes and Drivers
- Total Routes
- Lowest Route On-time Rate
- Total Drivers
- Drivers Below 70% On-time
- Route Performance
- Driver Ranking
- Driver Experience Analysis

### 3. Vehicles and Fleet
- Total Vehicles
- Breakdown Delays
- On-time Rate
- Average Load Utilisation
- Vehicle Type Performance
- Late Deliveries by Vehicle Type
- Breakdown Delays by Vehicle
- Load Utilisation by Vehicle

## Key Dashboard Insights

- Total valid deliveries: 4,291
- On-time delivery rate shown in the dashboard: 72.5%
- Late deliveries: approximately 1.05K
- Average delay: 231.3 minutes
- Total vehicles: 32
- Breakdown delays: 207

## Project Outcome

This project helped me understand how to build a data pipeline using Databricks, transform raw data into analytics-ready datasets and create interactive dashboards to support business decision-making.

## Dashboard Preview

The dashboard PDF is available in the `dashboard` folder.
