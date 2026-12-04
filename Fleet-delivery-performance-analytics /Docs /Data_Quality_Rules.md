## 1. Data Quality Rules

Data quality rules were implemented in the Silver Layer to ensure that only valid and reliable records move forward for business analysis.

### Drivers Dataset
- Driver ID must not be null or blank.
- Driver name must be available.
- Required driver details must be valid.
- Duplicate driver IDs are rejected.
- Invalid records are moved to the rejected table.

### Vehicles Dataset
- Vehicle ID must not be null or blank.
- Vehicle registration number must be valid.
- Vehicle type must belong to the permitted values.
- Vehicle capacity must be a valid positive numeric value.
- Duplicate vehicle IDs are rejected.

### Routes Dataset
- Route ID must not be null or blank.
- Origin and destination must be available.
- Route distance must be a valid positive numeric value.
- Route type must contain an accepted value.
- Duplicate route IDs are rejected.

### Deliveries Dataset
- Delivery ID must not be null or blank.
- Driver ID, vehicle ID and route ID must be available.
- Dispatch and promised delivery timestamps must be valid.
- Promised delivery time must be later than dispatch time.
- Delivery status must belong to the accepted status values.
- Package weight must be a valid positive numeric value.
- Actual delivery time must be checked against delivery status.
- Delivered records must have a valid actual delivery timestamp.
- Failed or in-transit deliveries may have a missing actual delivery timestamp.
- Duplicate delivery IDs are rejected.

### Common Data Quality Checks

- Remove unwanted spaces from text fields.
- Standardise text formats and naming conventions.
- Convert dates, timestamps and numeric columns into appropriate data types.
- Handle missing and invalid values.
- Identify duplicate business keys.
- Maintain rejected records with validation reasons.
- Preserve source data in the Bronze Layer.

**Rejected Records:** Records that fail validation are stored separately with rejection details and validation reasons for further investigation.

---

