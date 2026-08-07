import unittest
from datetime import datetime
from pyspark.sql.types import StructType, StructField, StringType, TimestampType
from fraud_detection_using_spark.main import create_spark_session, process_transactions

class TestFraudDetection(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.spark = create_spark_session()

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()

    def test_fraud_detection(self):
        schema = StructType([
            StructField("card_id", StringType(), True),
            StructField("city", StringType(), True),
            StructField("timestamp", TimestampType(), True)
        ])

        data = [
            ("1234", "Madrid", datetime(2026, 8, 7, 10, 0, 0)),
            ("1234", "Barcelona", datetime(2026, 8, 7, 10, 1, 0)),
            ("1234", "Valencia", datetime(2026, 8, 7, 10, 2, 0)),
            ("1234", "Sevilla", datetime(2026, 8, 7, 10, 3, 0))
        ]

        df_streaming = self.spark.createDataFrame(data, schema)

        result_df = process_transactions(df_streaming)

        self.assertTrue(result_df.count() > 0)

if __name__ == "__main__":
    unittest.main()