import pytest
from lib.DataManipulations import count_orders_state, filter_closed_orders, filters_orders_by_status
from lib.Utils import generate_spark_session
from lib.DataReader import read_customers_df, read_orders_df
from lib.ConfigReader import generate_app_config

# Pytest fixtures for setting up Spark session and testing data reading and manipulation functions
# We can include the fixtures like this in the test file or we can create a separate conftest.py file to hold the fixtures and import them in the test files. 
# commenting the fixture here and including it in conftest.py file to avoid redundancy as we have multiple test files and we can reuse the same fixture across all the test files.
"""@pytest.fixture(scope="module")
def spark():
    spark = get_spark_session("LOCAL")
    yield spark
    spark.stop()"""

@pytest.mark.transform()
def test_read_customers_df(spark):
    """Test case to validate the count of customers data"""
    customers_df = read_customers_df(spark,"LOCAL")
    assert customers_df.count() == 12435

@pytest.mark.transform()
def test_read_orders_df(spark):
    """Test case to validate the count of orders data"""
    orders_df = read_orders_df(spark,"LOCAL")
    assert orders_df.count() == 68884

def test_filter_closed_orders(spark):
    """Test case to validate the filtering of closed orders"""
    orders_df = read_orders_df(spark,"LOCAL")
    closed_orders_df = filter_closed_orders(orders_df)
    assert closed_orders_df.count() == 7556


def test_read_app_config():
    """Test case to validate the application configuration"""
    app_conf = generate_app_config("LOCAL")
    assert app_conf["customers.file.path"] == "data/customers.csv"
    assert app_conf["orders.file.path"] == "data/orders.csv"

@pytest.mark.slow()
def test_count_orders_state(spark, expected_result):
    """Test case to validate the count of orders by state"""
    customers_df = read_customers_df(spark,"LOCAL")
    actual_result = count_orders_state(customers_df)
    assert actual_result.collect() == expected_result.collect()

"""
In the below test cases everything is same except the order status which we are passing as parameter to the generic function filters_orders_by_status. We can use parameterization to avoid code duplication and make the test cases more maintainable. 
"""
@pytest.mark.skip()
def test_check_closed_count(spark):
    """Test case to validate the filtering of orders by status"""
    orders_df = read_orders_df(spark,"LOCAL")
    closed_orders_df = filters_orders_by_status(orders_df, "CLOSED")
    assert closed_orders_df.count() == 7556

@pytest.mark.skip()
def test_check_payment_pending_count(spark):
    """Test case to validate the filtering of orders by status"""
    orders_df = read_orders_df(spark,"LOCAL")
    payment_pending_orders_df = filters_orders_by_status(orders_df, "PENDING_PAYMENT")
    assert payment_pending_orders_df.count() == 15030

@pytest.mark.skip()
def test_check_complete_count(spark):
    """Test case to validate the filtering of orders by status"""
    orders_df = read_orders_df(spark,"LOCAL")
    completed_orders_df = filters_orders_by_status(orders_df, "COMPLETE")
    assert completed_orders_df.count() == 22900


"""We can create a list of order statuses and their expected counts and then use pytest.mark.parametrize to run the same test case for each order status. This way we can avoid code duplication and make our test cases more maintainable.
"""
@pytest.mark.parametrize("status, expected_count", [
    ("CLOSED", 7556),
    ("PENDING_PAYMENT", 15030),
    ("COMPLETE", 22900)
])

@pytest.mark.latest()
def test_check_orders_count_by_status(spark, status, expected_count):
    """Test case to validate the filtering of orders by status using parameterization"""
    orders_df = read_orders_df(spark,"LOCAL")
    filtered_orders_df = filters_orders_by_status(orders_df, status)
    assert filtered_orders_df.count() == expected_count
