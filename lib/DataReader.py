from lib import ConfigReader
from pyspark.sql.types import StructType, StructField, IntegerType, StringType

#defining customers schema
def get_customers_schema():
    # schema = "customer_id int,customer_fname string,customer_lname string,username string,password string,address string,city string,state string,pincode string"
    schema = StructType([
        StructField("customer_id", IntegerType(), True),
        StructField("customer_fname", StringType(), True),
        StructField("customer_lname", StringType(), True),
        StructField("username", StringType(), True),
        StructField("password", StringType(), True),
        StructField("address", StringType(), True),
        StructField("city", StringType(), True),
        StructField("state", StringType(), True),
        StructField("pincode", StringType(), True)
    ])
    return schema


# creating customers dataframe
def read_customers_df(spark,env):
    conf = ConfigReader.generate_app_config(env)
    customers_file_path = conf["customers.file.path"]
    return spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(get_customers_schema()) \
        .load(customers_file_path)
        


#defining orders schema
def get_orders_schema():
    # schema = "order_id int,order_date string,customer_id int,order_status string"
    schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("order_date", StringType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("order_status", StringType(), True)
    ])
    return schema

#creating orders dataframe
def read_orders_df(spark,env):
    conf = ConfigReader.generate_app_config(env)
    print(conf)
    orders_file_path = conf["orders.file.path"]
    return spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(get_orders_schema()) \
        .load(orders_file_path)
