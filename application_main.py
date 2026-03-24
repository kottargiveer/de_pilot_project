import sys
from lib import DataManipulations, DataReader, Utils
from lib.logger import Log4j
from pyspark.sql.functions import *

if __name__ == '__main__':

    if len(sys.argv) < 2:
        print("Please specify the environment")
        sys.exit(-1)

    job_run_env = sys.argv[1]

    print("Creating Spark Session")
    spark = Utils.generate_spark_session(job_run_env)

    logger = Log4j(spark)
    logger.warn("Created Spark Session")

    orders_df = DataReader.read_orders_df(spark, job_run_env)
    orders_filtered = DataManipulations.filter_closed_orders(orders_df)

    customers_df = DataReader.read_customers_df(spark, job_run_env)
    joined_df = DataManipulations.join_orders_customers(orders_filtered, customers_df)

    aggregated_results = DataManipulations.count_orders_state(joined_df)
    aggregated_results.show()

    logger.info("End of main")