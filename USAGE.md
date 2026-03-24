# Lending Project - Usage Guide

## Overview
This project processes customer and order data using Apache Spark to analyze orders by state for different environments (LOCAL, TEST, PROD).

---

## Running the Application

### Prerequisites
Ensure dependencies are installed:
```bash
pipenv install
```

### Basic Usage
Run the application with an environment parameter:

```bash
python application_main.py LOCAL
```

or

```bash
python application_main.py TEST
```

or

```bash
python application_main.py PROD
```

**Required Parameter:** `<environment>`
- Specifies which configuration set to use (LOCAL, TEST, or PROD)
- Reads file paths and settings from `configs/application.conf`

### What the Application Does
1. Creates a Spark session
2. Reads customer data from configured CSV file
3. Reads order data from configured CSV file
4. Filters for closed orders (status = "Closed")
5. Joins orders with customer information
6. Aggregates orders by state and displays results

### Output
The application displays a DataFrame showing the count of orders grouped by state.

---

## Running Tests with Pytest

### Prerequisites
Ensure pytest is installed:
```bash
pipenv install
```

### Run All Tests
```bash
pytest
```

or with verbose output:
```bash
pytest -v
```

or with very verbose output (shows each test step):
```bash
pytest -vv
```

### Run Specific Test File
```bash
pytest test_retail_proj.py
```

### Run Specific Test Function
```bash
pytest test_retail_proj.py::test_read_customers_df
```

### Run by Test Markers
The project defines custom markers in `pytest.ini`. Run tests by marker:

**Run only slow tests:**
```bash
pytest -m slow
```

**Run only Spark-related tests:**
```bash
pytest -m spark
```

**Run only data transformation tests:**
```bash
pytest -m transform
```

**Skip slow tests:**
```bash
pytest -m "not slow"
```

**Skip Spark tests:**
```bash
pytest -m "not spark"
```

**Skip transformation tests:**
```bash
pytest -m "not transform"
```

**Skip skipped tests (run active tests only):**
```bash
pytest -m "not skip"
```

### Run Skipped Tests
Some tests are marked with `@pytest.mark.skip()` because they've been replaced with parametrized versions. To run them anyway:

```bash
pytest --run-skipped
```

or view skipped tests without running:

```bash
pytest -v --collect-only -m skip
```

### Skip Specific Tests
```bash
pytest --deselect test_retail_proj.py::test_count_orders_state
```

### Run with Coverage Report
```bash
pytest --cov=lib
```

### Parametrized Tests
The project uses pytest parametrization to test multiple scenarios with the same test logic. This reduces code duplication.

**Run all parametrized test variations:**
```bash
pytest -v -k parametrize
```

**View all parametrized test combinations before running:**
```bash
pytest --collect-only -q
```

**Run parametrized tests for specific parameters:**
```bash
pytest -v "test_retail_proj.py::test_filter_by_status" -k "CLOSED"
```

### Parallel Execution
Run tests in parallel (requires pytest-xdist):
```bash
pytest -n auto
```

---

## Available Fixtures

Fixtures are reusable test components defined in `conftest.py`:

### 1. `spark` Fixture
**Scope:** Module (created once per test module)
**Purpose:** Provides a Spark session for testing
**Usage:**
```python
def test_example(spark):
    df = spark.read.csv("data/orders.csv")
    assert df.count() > 0
```

**Details:**
- Initializes Spark session using LOCAL environment
- Automatically stops the session after tests complete (via `yield`)
- Used by most data reading and transformation tests

### 2. `expected_result` Fixture
**Scope:** Function (created for each test)
**Purpose:** Loads expected test results from CSV files
**Usage:**
```python
def test_count_orders_state(spark, expected_result):
    actual_result = count_orders_state(spark)
    assert actual_result.collect() == expected_result.collect()
```

**Details:**
- Depends on the `spark` fixture
- Reads from `data/test_results/*.csv`
- Used to validate transformation results

### Show Fixtures
List all available fixtures:
```bash
pytest --fixtures
```

Filter fixtures by name:
```bash
pytest --fixtures | grep spark
```

Show fixture details and documentation:
```bash
pytest --fixtures test_retail_proj.py
```

---

## Test Cases

The following tests are available in `test_retail_proj.py`:

| Test | Purpose | Marker |
|------|---------|--------|
| `test_read_customers_df` | Validate customer data count (12,435 records) | transform |
| `test_read_orders_df` | Validate order data count (68,884 records) | transform |
| `test_filter_closed_orders` | Validate closed orders filtering (7,556 records) | - |
| `test_read_app_config` | Validate configuration file reading | - |
| `test_count_orders_state` | Validate order aggregation by state | slow |
| `test_check_closed_count` | Validate filtering orders by CLOSED status (7,556 records) | skip |
| `test_check_payment_pending_count` | Validate filtering orders by PENDING_PAYMENT status (15,030 records) | skip |
| `test_check_complete_count` | Validate filtering orders by COMPLETE status (22,900 records) | skip |
| `test_(parametrized)` | Parametrized test for multiple order statuses | parametrize |

### Skipped Tests
The following tests are marked with `@pytest.mark.skip()` because they have been replaced with parametrized versions to avoid code duplication:
- `test_check_closed_count`
- `test_check_payment_pending_count`
- `test_check_complete_count`

### Parametrized Tests
The project now includes parametrized tests to test multiple scenarios efficiently:

```python
@pytest.mark.parametrize("status, expected_count", [
    ("CLOSED", 7556),
    ("PENDING_PAYMENT", 15030),
    ("COMPLETE", 22900)
])
```

**Run parametrized test for one scenario:**
```bash
pytest "test_retail_proj.py::test_[status-7556]" -v
```

**Run all parametrized test variations:**
```bash
pytest -k "parametrize" -v
```

---

## Test Helper Functions

The test suite uses the following helper functions from the library:

### `filters_orders_by_status(orders_df, status)`
**Purpose:** Generic function to filter orders by a specified status
**Parameters:**
- `orders_df` - Orders DataFrame to filter
- `status` - Order status to filter by (e.g., "CLOSED", "PENDING_PAYMENT", "COMPLETE")

**Example:**
```python
from lib.DataManipulations import filters_orders_by_status
closed_orders = filters_orders_by_status(orders_df, "CLOSED")
```

**Supported Statuses:**
- `CLOSED` - Closed orders (7,556 records)
- `PENDING_PAYMENT` - Orders pending payment (15,030 records)
- `COMPLETE` - Completed orders (22,900 records)

This function is used in parametrized tests to reduce code duplication and improve maintainability.

---

Configurations are stored in `configs/application.conf`:

### Available Environments
- **LOCAL:** Uses local data files (development/testing)
- **TEST:** Uses test environment data
- **PROD:** Uses production environment data

### Configuration Properties
- `customers.file.path` - Path to customer CSV file
- `orders.file.path` - Path to order CSV file

---

## Troubleshooting

### "Please specify the environment" Error
**Cause:** Missing environment parameter when running application
**Solution:**
```bash
python application_main.py LOCAL
```

### Configuration Not Found
**Cause:** File paths in `configs/application.conf` are incorrect
**Solution:** Check that data files exist in the configured path relative to the root directory

### Spark Session Issues
**Cause:** Java/Scala dependencies missing
**Solution:**
```bash
pipenv install
```

### Test Failures
Run with verbose output to see detailed error messages:
```bash
pytest -vv test_retail_proj.py
```

---

## Quick Reference

```bash
# Run application
python application_main.py LOCAL

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific marker
pytest -m transform

# Skip specific marker
pytest -m "not slow"

# Run only slow tests
pytest -m slow

# Run skipped tests anyway
pytest --run-skipped

# Show all fixtures
pytest --fixtures

# Run specific test
pytest test_retail_proj.py::test_read_customers_df

# Run parametrized tests
pytest -v -k parametrize

# Run with coverage
pytest --cov=lib

# Collect and view all test variations
pytest --collect-only -q
```
