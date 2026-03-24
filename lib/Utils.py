from pyspark.sql import SparkSession
from lib.ConfigReader import generate_spark_config

def generate_spark_session(env):
    if env == "LOCAL":
        return SparkSession.builder \
            .config(conf=generate_spark_config(env)) \
            .config('spark.driver.extraJavaOptions','-Dlog4j.configuration=file:log4j.properties') \
            .master("local[4]") \
            .getOrCreate()
    else:
        return SparkSession.builder \
            .config(conf=generate_spark_config(env)) \
            .enableHiveSupport() \
            .getOrCreate()
            