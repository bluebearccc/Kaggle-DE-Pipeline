# from pyspark.sql import SparkSession

# spark = (
#     SparkSession.builder
#     .appName("test-spark-connection")
#     .getOrCreate()
# )

# sc = spark.sparkContext
# print("=== Spark Connection Info ===")
# print(f"App Name: {sc.appName}")
# print(f"Master: {sc.master}")
# print("=============================")

# df = spark.range(0, 5)
# df.show()

# print("Spark job finished successfully!")

# spark.stop()

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Read_Metadata") \
    .config("spark.sql.catalog.warehouse", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.warehouse.type", "rest") \
    .config("spark.sql.catalog.warehouse.uri", "http://iceberg-rest:8181") \
    .config("spark.sql.catalog.warehouse.io-impl", "org.apache.iceberg.hadoop.HadoopFileIO") \
    .config("spark.sql.catalog.warehouse.warehouse", "s3a://warehouse/") \
    .getOrCreate()

df = spark.read.format("iceberg").load("warehouse.kaggle.dataset_tasks.metadata")

df.show()
df.printSchema()