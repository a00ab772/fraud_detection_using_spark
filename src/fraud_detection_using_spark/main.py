from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, countDistinct


def create_spark_session():
    return SparkSession.builder \
        .appName("FraudDetection") \
        .master("local[2]") \
        .getOrCreate()


def process_transactions(df_streaming):
    # Detection logic: Group by card in 5-minute windows and count distinct cities; if greater than 2 then this is a fraud,
    # because a person cannot travel from one city to another in 5 minutes and connect in two ATMs at the same time
    result = df_streaming \
        .groupBy(
        window(col("timestamp"), "5 minutes"),
        col("card_id")
    ) \
        .agg(countDistinct("city").alias("distinct_cities")) \
        .filter(col("distinct_cities") > 2)

    return result