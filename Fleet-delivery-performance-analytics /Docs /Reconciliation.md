## 2. Data Reconciliation

Data reconciliation ensures that records are properly accounted for across the Bronze and Silver Layers.

### Bronze vs Silver Record Counts

| Dataset | Bronze Records | Valid Records | Rejected Records |
|---|---:|---:|---:|
| Drivers | 47 | 37 | 10 |
| Vehicles | 38 | 29 | 9 |
| Routes | 25 | 21 | 4 |
| Deliveries | 4,440 | 4,291 | 149 |
| **Total** | **4,550** | **4,378** | **172** |

### Reconciliation Formula

**Bronze Records = Valid Silver Records + Rejected Silver Records**

Example:

Deliveries:

4,440 = 4,291 + 149

Drivers:

47 = 37 + 10

Vehicles:

38 = 29 + 9

Routes:

25 = 21 + 4

The reconciliation confirms that every Bronze record is accounted for in either the valid or rejected Silver dataset.

### Gold Layer Validation

The Gold Layer was checked against the expected business metrics.

| Validation Metric | Expected Result |
|---|---:|
| Total valid deliveries | 4,291 |
| Delivered records | 4,154 |
| Failed deliveries | 105 |
| In-transit deliveries | 32 |
| Late deliveries | 1,045 |
| Routes with deliveries | 24 |
| Drivers with deliveries | 40 |
| Vehicles with deliveries | 32 |
| Breakdown-related delays | 207 |

### Reconciliation Checks

- Verify Bronze, valid Silver and rejected Silver record counts.
- Ensure no records are lost during data transformation.
- Validate total delivery counts in Gold tables.
- Check delivery status counts.
- Verify route, driver and vehicle aggregations.
- Compare dashboard KPIs with Gold Layer results.

**Note:** A record can fail multiple validation rules. Therefore, the total number of rejection reasons can be greater than the number of rejected records.

---

