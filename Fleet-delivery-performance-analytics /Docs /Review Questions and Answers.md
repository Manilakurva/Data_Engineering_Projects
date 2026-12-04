## 3. Project Review Questions and Answers

### Data Engineering Concepts

**Q1. What is the main objective of this project?**

Answer: The main objective is to build an end-to-end Data Engineering pipeline to analyse fleet operations and delivery performance using Databricks.

**Q2. What is Medallion Architecture?**

Answer: Medallion Architecture is a data design approach that organises data into three layers: Bronze, Silver and Gold.

- Bronze: Raw data ingestion.
- Silver: Data cleaning and validation.
- Gold: Business-level aggregated data.

**Q3. Why did you use PySpark?**

Answer: PySpark helps process and transform large datasets using distributed computing. I used it for data ingestion, cleaning, validation and aggregation.

**Q4. What is Delta Lake?**

Answer: Delta Lake is a storage layer that provides reliable data management features, including ACID transactions, schema enforcement and data versioning.

**Q5. What is Auto Loader?**

Answer: Auto Loader is a Databricks feature used to incrementally and efficiently ingest new files from cloud storage into Delta tables.

### Data Quality and Transformation

**Q6. Why is data validation important?**

Answer: Data validation helps identify missing, duplicate and invalid records before using the data for business analysis.

**Q7. How did you handle duplicate records?**

Answer: I implemented duplicate detection using business keys. Duplicate-key records were identified and moved to rejected datasets.

**Q8. What is the difference between valid and rejected records?**

Answer: Valid records pass the defined data quality rules and move forward for analysis. Rejected records fail one or more validation rules and are stored separately with rejection reasons.

**Q9. What is data reconciliation?**

Answer: Data reconciliation verifies whether the number of records is consistent across different pipeline layers.

**Q10. Why did you preserve raw data in the Bronze Layer?**

Answer: Preserving raw data helps maintain the original source information and makes it easier to investigate data quality issues.

### Pipeline and Orchestration

**Q11. What is Lakeflow Spark Declarative Pipelines?**

Answer: It is a Databricks framework for defining and managing data pipelines with automatic dependency management.

**Q12. What is the purpose of Databricks Workflows?**

Answer: Databricks Workflows help schedule, orchestrate and monitor pipeline tasks.

**Q13. Why did you create separate Bronze, Silver and Gold tables?**

Answer: Separating the layers makes the pipeline easier to maintain, validate, troubleshoot and reuse.

### Business Analytics

**Q14. How do you calculate the on-time delivery rate?**

Answer:

On-time Delivery Rate = (On-time Deliveries / Total Delivered Deliveries) × 100

**Q15. How do you calculate delivery delay minutes?**

Answer:

Delay Minutes = Actual Delivery Time − Promised Delivery Time

**Q16. How do you calculate vehicle load utilisation?**

Answer:

Load Utilisation (%) = (Package Weight / Vehicle Capacity) × 100

**Q17. Why is driver performance analysis important?**

Answer: It helps identify drivers with frequent delays and understand how driver experience relates to delivery performance.

**Q18. Why is vehicle performance analysis important?**

Answer: It helps identify vehicles associated with frequent breakdowns, delivery delays and low capacity utilisation.

**Q19. What is the purpose of the Gold Layer?**

Answer: The Gold Layer provides business-ready aggregated data that can be used for reporting, dashboards and decision-making.

**Q20. What business improvements can be identified through this project?**

Answer:
- Improve route planning.
- Reduce traffic-related delays.
- Monitor driver performance.
- Schedule preventive vehicle maintenance.
- Improve vehicle capacity utilisation.
- Identify hubs with poor delivery performance.
