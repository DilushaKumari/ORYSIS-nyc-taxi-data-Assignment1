# 🚖 NYC Taxi Data Engineering Pipeline

## Overview

This project implements an end-to-end Data Engineering pipeline using the NYC Yellow Taxi Trip dataset (January 2023 – February 2023).

The pipeline automates data extraction, cleaning, transformation, loading into a PostgreSQL data warehouse designed with a Star Schema, and visualizes key business insights using Streamlit.

---

## Technologies Used

- Python 3
- PostgreSQL
- Docker
- Prefect
- Pandas
- SQLAlchemy
- Streamlit
- Plotly
- Apache Parquet
- Git

---

## Project Structure

```
ORYSIS/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── yellow_tripdata_2023-01.parquet
│   ├── yellow_tripdata_2023-02.parquet
│   ├── taxi_zone_lookup.csv
│   ├── data_dictionary_trip_records_yellow.pdf
│   ├── vendor_lookup.csv
│   ├── payment_type_lookup.csv
│   ├── rate_lookup.csv
│   └── location_lookup.csv
│
├── logs/
│   └── etl.log
│
├── output/
│   └── negative_fare_records.csv
│
├── screenshots/
│   ├── dashboard.png
│   ├── prefect-flow.png
│ 
│
├── scripts/
│   ├── db.py
│   ├── prefect_flow.py
│   ├── etl.py
│   ├── clean_data.py
│   ├── load_fact.py
│   ├── load_dimensions.py
│   ├── load_date_time.py
│   └── logger_config.py
│
├── sql/
│   ├── schema.sql
│   └── analytics_queries.sql
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
└── setup.sh
```
---
## Reference Data

The project uses the following reference files to create and populate the dimension tables:

- `data_dictionary_trip_records_yellow.pdf` – Used as the reference document to create:
  - `vendor_lookup.csv`
  - `payment_type_lookup.csv`
  - `rate_lookup.csv`

- `taxi_zone_lookup.csv` – Used to generate `location_lookup.csv`.

The generated lookup CSV files are used to populate the following dimension tables:

- `dim_vendor`
- `dim_payment_type`
- `dim_rate`
- `dim_location`
---

# Project Workflow

```
Download Dataset
        │
        ▼
Extract Parquet Files
        │
        ▼
Clean Data
        │
        ▼
Transform Data
        │
        ▼
Load Dimension Tables
        │
        ▼
Load Fact Table
        │
        ▼
Prefect Orchestration
        │
        ▼
Streamlit Dashboard
```

---

# Data Cleaning

The ETL pipeline performs the following data quality checks:

- Keep only records belonging to the source month
- Remove invalid trip timestamps
- Remove duplicate records
- Remove negative trip distances
- Remove negative monetary values
- Replace NULL values
- Log every cleaning step

---

# Data Warehouse Design

Star Schema consists of:

Fact Table

- fact_taxi_trip

Dimension Tables

- dim_date
- dim_time
- dim_vendor
- dim_payment_type
- dim_rate
- dim_location

---

# Monitoring & Logging

The ETL pipeline implements structured Python logging to capture:

- ETL start time
- ETL completion time
- Number of records processed
- Number of records removed during data cleaning
- Error messages and exceptions
- Pipeline execution status

Log files are written to:

```text
logs/etl.log
```

A sample `logs/etl.log` file is included in this repository to demonstrate the structured logging output generated during a successful ETL pipeline execution.

The ETL pipeline is orchestrated using Prefect. Prefect records the execution status of each flow and task, making it easy to monitor pipeline execution and troubleshoot failures. A sample execution log is provided in the `screenshots/prefect_flow_log.jpg` image.

---

# Dashboard

The Streamlit dashboard provides:

### KPI Metrics

- Total Taxi Trips
- Total Revenue
- Total Distance
- Average Fare per Mile

### Visualizations

- Revenue by Payment Type
- Taxi Trips by Hour of Day

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/DilushaKumari/ORYSIS-nyc-taxi-data-Assignment1.git
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file.

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=nyc_taxi
DB_USER=postgres
DB_PASSWORD=password
```

---

## 5. Start PostgreSQL

This project uses a local PostgreSQL database.

Before running the ETL pipeline, ensure that:

- PostgreSQL is installed and running.
- The target database has been created.
- The connection details in the `.env` file are correctly configured.

Example `.env` configuration:

```text
DB_HOST=localhost
DB_PORT=5432
DB_NAME=nyc_taxi
DB_USER=postgres
DB_PASSWORD=your_password
```

Once the database connection is configured, execute the SQL script below to create the Star Schema (fact and dimension tables):

```text
sql/schema.sql
```

This script creates:

- `fact_taxi_trip`
- `dim_date`
- `dim_time`
- `dim_vendor`
- `dim_payment_type`
- `dim_rate`
- `dim_location`

After creating the schema, run the Prefect ETL pipeline to load the data into the warehouse.

## 6. Create Database Schema

Execute

```
sql/schema.sql
```

---

## 7. Run ETL Pipeline

```bash
python scripts/prefect_flow.py
```

---

## 8. Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

# Assignment Tasks Covered

| Task | Status |
|------|--------|
| Bash Automation | ✅ |
| PostgreSQL (Local Installation) | ✅ |
| Star Schema Design | ✅ |
| Python ETL | ✅ |
| Prefect Orchestration | ✅ |
| Logging & Monitoring | ✅ |
| SQL Analytics | ✅ |
| Streamlit Dashboard | ✅ |

---

# Author

Dilusha Kumari