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

