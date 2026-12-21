# SDSA — Space Debris Safety Analysis

### An End-to-End Data Analytics Project

SDSA is a data analytics project focused on understanding space debris distribution, orbital congestion, satellite conjunction encounters, and satellite monitoring priorities.

The project uses Python for data engineering and analysis, MySQL for structured data storage, and Power BI for interactive visualization.

## Project Objectives

1. Identify orbital zones with high concentrations of space debris.
2. Analyze factors contributing to orbital congestion and potential collision risk.
3. Examine conjunction encounters and closest predicted approaches.
4. Analyze historical changes in orbital altitude.
5. Identify operational satellites requiring greater monitoring attention.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, PyArrow |
| Data Storage | Parquet, MySQL |
| Database Integration | SQLAlchemy, PyMySQL |
| Visualization | Power BI |
| Development | PyCharm, Git, GitHub |

## Data Sources

The project processes orbital and conjunction information from datasets including:

- Satellite Catalog (SATCAT)
- Current Orbital Catalog
- SOCRATES conjunction data
- Conjunction Data Messages (CDMs)
- Orbital trajectory time-series
- Historical debris orbital records

Large datasets are excluded from this repository.

## Data Analytics Pipeline

Raw Datasets
    |
    v
Data Ingestion
    |
    v
Data Cleaning
    |
    v
Data Integration
    |
    v
Feature Engineering
    |
    v
MySQL Storage
    |
    v
Dashboard Data Exports
    |
    v
Power BI Analysis

## Project Structure

```text
SDSA/
├── notebook/
│   ├── 01_data_ingestion.py
│   ├── 02_data_cleaning.py
│   ├── 03_data_integration.py
│   ├── 05_feature_engineering.py
│   ├── 06_sql_analysis.py
│   └── 07_Dashboard_exports.py
├── data/                    # Local datasets (not committed)
├── .gitignore
└── README.md

```

## Data Processing Methodology

### Data Ingestion
Imported orbital datasets, handled nonstandard encodings, and converted files into Parquet format.

### Data Cleaning
Processed missing values, removed duplicate records, standardized dates, and validated orbital parameters.

### Data Integration
Combined satellite catalogs, orbital trajectories, conjunction events, and historical debris records.

### Feature Engineering
Generated altitude bands, debris indicators, conjunction frequencies, minimum separation distances, average relative speeds, historical altitude changes, and monitoring priority classifications.

### MySQL Integration
Stored processed analytical datasets in MySQL using SQLAlchemy and PyMySQL.

## Key Findings

- The 400–500 km altitude band contained approximately 13,276 cataloged objects.
- Debris represented more than 80% of the analyzed objects in the 700–800 km and 800–900 km bands.
- Conjunction encounter frequencies differed substantially across objects.
- Satellite monitoring categories included priority, elevated, routine, and no conjunction data.

## Limitations

Orbital congestion is not equivalent to collision probability. Monitoring priority is a screening indicator, not a prediction of future collisions. Historical altitude anomalies require further validation.

## Local Setup

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install pandas numpy pyarrow sqlalchemy pymysql
```

The original datasets are not included in this repository. Supply the required datasets locally before running the processing scripts.

## Author

Nitish Rathod

B.Tech Computer Science and Engineering (Data Science)
