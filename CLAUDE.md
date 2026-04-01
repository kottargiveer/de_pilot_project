# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A PySpark data engineering pipeline that processes retail customer and order data to aggregate closed orders by US state. Demonstrates production DE patterns: multi-environment configuration, schema-first data reading, modular transformations, Log4j logging, and parametrized pytest testing.

## Commands

### Run Application
```bash
python application_main.py LOCAL    # or TEST or PROD
```

### Run Tests
```bash
# All tests
pipenv run pytest test_retail_proj.py -v

# Run by marker
pipenv run pytest -m spark
pipenv run pytest -m transform
pipenv run pytest -m slow
pipenv run pytest -m latest

# Run a single test
pipenv run pytest test_retail_proj.py::test_filter_closed_orders -v
```

### Dependency Management
```bash
pipenv install        # Install dependencies
pipenv shell          # Activate virtual environment
```

## Architecture

**Data flow:**
```
Orders CSV → filter_closed_orders → join_orders_customers (with Customers CSV) → count_orders_state → output
```

**lib/ modules:**
- `Utils.py` — `generate_spark_session(env)`: creates a `local[4]` session for LOCAL, Hive-enabled session for TEST/PROD
- `ConfigReader.py` — parses `configs/application.conf` and `configs/pyspark.conf` using ConfigParser; returns dicts/SparkConf per environment
- `DataReader.py` — defines explicit schemas and reads `customers.csv` / `orders.csv` using paths from app config
- `DataManipulations.py` — pure transformation functions operating on DataFrames (filter, join, groupBy count, generic status filter)
- `logger.py` — thin wrapper around Log4j via `spark._jvm`; logs under the `veeresh_code_v1` logger name configured in `log4j.properties`

**Configuration:** `configs/application.conf` and `configs/pyspark.conf` use INI format with `[LOCAL]`, `[TEST]`, `[PROD]` sections. LOCAL runs in-process; TEST/PROD configure executor resources and enable Hive.

**Testing:**
- `conftest.py` provides two fixtures: `spark` (module-scoped, LOCAL env) and `expected_result` (function-scoped, loads CSVs from `data/test_results/`)
- Markers defined in `pytest.ini`: `slow`, `spark`, `transform`, `latest`
- Parametrized tests in `test_retail_proj.py` (e.g., `test_check_orders_count_by_status`) replace older per-status individual tests (which remain skipped)

## Data

- `data/customers.csv` — 12,435 records; fields: customer_id, fname, lname, username, password, address, city, state, pincode
- `data/orders.csv` — 68,884 records; fields: order_id, order_date, customer_id, order_status
- `data/test_results/` — expected aggregation output (state, count) used by the `expected_result` fixture
