# Weather Pipeline

## Overview

This project is an end-to-end Data Engineering pipeline that extracts weather forecast data from the Open-Meteo API, processes it with Python, stores it in PostgreSQL, and models it with dbt for analytics and reporting.

The pipeline retrieves hourly weather data in JSON format, transforms it into a structured dataset, loads it into a warehouse table, and creates analytics-ready models for reporting.

The final output supports weather analysis such as temperature trends, wind speed behavior, and precipitation patterns.

---

## Architecture

API (Open-Meteo) → Python (Ingestion & Transformation) → PostgreSQL (Warehouse) → dbt (Modeling) → Reporting

---

## Data Source

This project uses the **Open-Meteo Forecast API** to retrieve hourly weather data.

Example API request:

```python id="0c3ayl"
url = "https://api.open-meteo.com/v1/forecast?latitude=22.15&longitude=-100.98&hourly=temperature_2m,precipitation,windspeed_10m&forecast_days=7"
```

The API returns JSON data containing hourly forecast values for:

* temperature
* precipitation
* wind speed

---

## Tech Stack

* **Python** – Data ingestion, transformation, and loading
* **Requests** – API consumption
* **JSON** – Raw data format
* **Pandas** – Data transformation and cleaning
* **PostgreSQL** – Data warehouse
* **psycopg2** – Database connection and inserts
* **dbt (Data Build Tool)** – Data modeling
* **SQL** – Analytical queries
* **Power BI / Reporting Layer** – Dashboarding and visualization

---

## Project Structure

```id="dtjlwm"
weather-pipeline/
│
├── data/
│   ├── raw/
│   │   └── weather_raw.json
│   └── processed/
│       └── weather_clean.csv
│
├── ingestion/
│   └── ingest.py
│
├── transformation/
│   └── transform.py
│
├── warehouse/
│   └── load.py
│
├── reporting/
│   └── dashboard.png
│
├── weather_dbt/
│   ├── analyses/│   
│   ├── macros/
│   ├── models/
│   │   └── weather/
│   │       ├── stg_weather.sql
│   │       ├── fct_weather.sql
│   │       ├── rpt_weather.sql
│   │       └── schema.yml
│   ├── seeds/
│   ├── snapshots/│   
│   └── dbt_project.yml
│
└── README.md
```

---

## Data Flow

### 1. Ingestion

* Weather forecast data is requested from the Open-Meteo API using `requests`
* The API response is returned in JSON format
* Raw data is stored in:
  `data/raw/weather_raw.json`

### 2. Transformation

* JSON data is parsed and converted into a structured tabular format
* Relevant hourly fields are extracted:

  * time
  * temperature
  * precipitation
  * windspeed
* Cleaned data is saved as:
  `data/processed/weather_clean.csv`

### 3. Load

* Processed weather data is loaded into PostgreSQL
* The warehouse table stores structured hourly weather records

### 4. Modeling with dbt

* dbt transforms raw warehouse data into analytical models
* Models are organized into staging, fact, and reporting layers

### 5. Reporting

* Final transformed datasets are used for reporting and dashboard creation

---

## dbt Models

### stg_weather

* Cleans and standardizes raw weather data
* Renames columns and ensures consistent data types
* Prepares source data for downstream models

### fct_weather

* Fact table at the hourly weather level
* Stores key measurements such as:

  * temperature
  * precipitation
  * wind speed
  * timestamp

### rpt_weather

* Reporting model with aggregated weather metrics
* Can be used to analyze:

  * average temperature
  * max/min temperature
  * average wind speed
  * precipitation behavior over time

---

## Dashboard

The dashboard can provide insights such as:

* Temperature trends over time
* Maximum and minimum temperatures
* Average wind speed
* Precipitation distribution
* Daily or hourly weather summaries

Dashboard file:
`reporting/dashboard.png`
![Dashboard](reporting/dashboard.png)

---

## How to Run

### 1. Install dependencies

```bash id="c4hftz"
pip install pandas requests psycopg2-binary dbt-postgres
```

### 2. Run ingestion

```bash id="pdkz4j"
python ingestion/ingest.py
```

### 3. Run transformation

```bash id="v5eo5h"
python transformation/transform.py
```

### 4. Load data into PostgreSQL

```bash id="3htwby"
python warehouse/load.py
```

### 5. Run dbt models

```bash id="fiisbl"
cd weather_dbt
dbt run
```

### 6. Run dbt tests 

```bash id="lywrj0"
dbt test
```

---

## Future Improvements

* Add incremental loading strategy
* Automate API extraction on a schedule
* Add dbt tests for data quality
* Containerize the project with Docker
* Add orchestration with Airflow or Prefect
* Improve logging and monitoring
* Add historical weather storage instead of forecast-only snapshots

---

## Key Concepts Demonstrated

* API-based data ingestion
* Working with JSON data in Python
* Data cleaning and transformation with Pandas
* Loading structured data into PostgreSQL
* Data modeling with dbt
* Building analytics-ready datasets
* Organizing a modular Data Engineering project
