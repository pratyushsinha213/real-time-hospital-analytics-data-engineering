## Hospital Real-time Data Platform for Patient Flow and Bed Occupancy Analytics

**From:** Dr. Emily Carter – Chief Operations Officer, Midwest Health Alliance  
**To:** ABC Company – Data Engineering Solutions Partner  
**Subject:** Development of a Real-Time Data Platform for Patient Flow & Bed Occupancy Analytics

---

### 1. Business Background

> Midwest Health Alliance (MHA) is a network of 7 hospitals across the Midwest region. We face daily challenges in patient flow management, especially during high-demand periods such as seasonal flu outbreaks. We lack a centralized, real-time data system to monitor bed occupancy, patient admission/discharge patterns, and department load.

---

### 2. Business Objectives

- Monitor patient admissions to minimize waiting times.
- Identify department-level bottlenecks (e.g., Emergency, Surgery, ICU).
- Enable gender-based and age-based KPIs for demographic insights.
- Automate alerts in case of failures.

---

### 3. Functional Requirements

#### Data Sources

1. Real-time patient admission/discharge data from hospital registration systems.
2. Daily batch extracts from Electronic Health Records (EHR) systems.
3. Department metadata (capacity, staff numbers).

#### Data Processing & Storage

1. Store data in a Medallion architecture (Bronze → Silver → Gold).
2. Handle schema evolution when new patient attributes are introduced.
3. Implement Slowly Changing Dimension Type 2 (SCD2) for patient and department history.
4. Implement Star schema for storing the tables.

#### Analytics

1. Use Azure Synapse for analytics queries.
2. Build dashboards in Power BI with KPIs such as:
    - Current occupancy % by department
    - Gender-based occupancy distribution
    - Average length of stay per patient

---

### 4. Orchestration & Automation

- Use Azure Data Factory to automate:
    - Daily batch ingestion from EHR
    - Real-time processing triggers
    - Gold-layer refresh for dashboards

---

### 5. Data Quality

- Simulate realistic dirty data issues (e.g., missing admission times, duplicate patient IDs, wrong timestamps) and handle them in Silver layer processing.

---

### 6. Security & Compliance

- Role-based access control for different hospital departments.

---

### 7. Deliverables

- Fully functional Azure-based data pipeline.
- Power BI dashboard connected to live Synapse queries.
- Data quality & validation reports.
- Full project documentation (architecture, data models, Git repo).

---

### 8. Success Criteria

- Dashboards refresh often for real-time views.
- All pipelines fully automated via ADF.
- Schema changes do not cause downtime.
