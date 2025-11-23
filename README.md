Ready for Mentor Review - [Tauyanashe Kadohwata]

E-commerce Data Pipeline
This project is a Python-based ETL (Extract, Transform, Load) pipeline designed to process e-commerce event logs and generate sales performance reports. It handles high-volume, compressed raw data and enriches it with business context from a relational database.

Project Overview
The pipeline solves a common data engineering challenge: merging semi-structured log data with structured transactional data.

Extract:

File System: Reads heavily nested zip archives (Master Zip -> Daily Zip -> JSON) using in-memory streaming to avoid disk overhead.

Database: Connects to a local PostgreSQL database to fetch Customer and Product dimension tables.

Transform:

Filters raw events to isolate valid purchases.

Joins events with product and customer data.

Calculates revenue metrics (Total Revenue, Units Sold).

Aggregates data by Product Category and Customer Segment.

Load:

Generates a master aggregated sales report.

Automatically partitions the report into separate CSV files for each product category (e.g., Electronics, Apparel).

Tech Stack
Python 3.11+

Pandas: For data manipulation and aggregation.

PostgreSQL: For storing persistent customer and product data.

SQLAlchemy: For robust database connections.

Pydantic: For type-safe configuration management.

uv: For fast Python dependency management.

Setup and Configuration
1. Prerequisites
Ensure you have Python installed. This project uses uv for dependency management.

Bash

pip install uv
2. Database Setup
Since this project uses a local PostgreSQL instance:

Create a database named ecommerce_db.

Create a user named myuser with superuser privileges.

Execute the script located at sql/init.sql to create the customers and products tables and populate them with initial data.

3. Environment Variables
Create a .env file in the root directory. You can reference the format below:

Ini, TOML

DB_USER=myuser
DB_PASSWORD=mypassword
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce_db
4. Install Dependencies
Sync the virtual environment to install required packages (Pandas, Psycopg2, SQLAlchemy, etc.).

Bash

uv sync
5. Generate Mock Data
The repository includes a generator script to create the nested event logs.

Bash

# Generates 50 weeks of mock event data in the data/ folder
uv run python data_generator.py -c 50
Usage
To run the full ETL pipeline:

Bash

uv run python main.py
Output
Upon successful execution, the reports/ directory will contain:

final_sales_report.csv: The complete aggregated summary.

sales_report_[category].csv: Partitioned reports for specific categories (e.g., sales_report_electronics.csv).

Project Structure
Plaintext

e-commerce-data-pipeline/
├── data/                   # Generated raw zip archives
├── reports/                # Output CSV files
├── sql/
│   └── init.sql            # Database initialization script
├── pipeline/
│   ├── extractors/
│   │   ├── db_extractor.py     # Reads from PostgreSQL
│   │   ├── file_extractor.py   # Reads nested Zip/JSON files
│   │   └── interface.py        # Abstract base class for extractors
│   ├── transformers/
│   │   ├── sales_transformer.py # Business logic and aggregation
│   │   └── interface.py         # Abstract base class for transformers
│   ├── loaders/
│   │   ├── file_loader.py       # Saves CSVs and handles partitioning
│   │   └── interface.py         # Abstract base class for loaders
│   ├── utils/
│   │   └── db_connection.py     # SQLAlchemy engine logic
│   ├── config.py           # Pydantic settings (.env loading)
│   └── main_pipeline.py    # Orchestrator
├── main.py                 # Entry point
├── data_generator.py       # Script to create mock data
└── pyproject.toml          # Dependency definitions
Testing
The project includes unit tests for the transformation logic and extraction modules.

Bash

# Run all tests
uv run pytest