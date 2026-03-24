from pyspark.sql.functions import *

def filter_closed_orders(orders_df):
    return orders_df.filter("order_status = 'CLOSED'")


def join_orders_customers(ordersdf, customers_df):
    return ordersdf.join(customers_df, "customer_id")

def count_orders_state(joined_df):
    return joined_df.groupBy('state').count()

def filters_orders_by_status(orders_df, status):
    """Generic function to filter orders by status"""
    return orders_df.filter(col("order_status") == '{}'.format(status))