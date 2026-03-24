

import pytest
from lib.Utils import generate_spark_session

"""Pytest fixtures for setting up Spark session and testing data reading and manipulation functions"""
@pytest.fixture(scope="module")
def spark():
    spark = generate_spark_session("LOCAL")
    yield spark
    spark.stop()

@pytest.fixture
def expected_result(spark):
    """Fixture to load expected results from CSV files for testing"""
    df = spark \
        .read \
        .format("csv") \
        .option("header", "true") \
        .schema("state string, count int") \
        .load("/Users/apple/Documents/Veeresh_Data_Engineer/Trendytech/Spark_Project/lending_project_practice_veeresh/veeresh_code_v1/data/test_results/*.csv")
    return df