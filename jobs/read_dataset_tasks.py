from pyspark.sql import SparkSession

MINIO_ENDPOINT = "http://minio:9000"
ACCESS_KEY = "admin"
SECRET_KEY = "password"
FILE_PATH = "s3a://bronze/DatasetTasks.csv"
# FILES = [
#     "Competitions.csv",
#     "DatasetTags.csv",
#     "DatasetTasks.csv"
# ]

spark = (
    SparkSession.builder
    .appName("Read_DatasetTasks_From_MinIO")
    .config("spark.hadoop.fs.s3a.endpoint", MINIO_ENDPOINT)
    .config("spark.hadoop.fs.s3a.access.key", ACCESS_KEY)
    .config("spark.hadoop.fs.s3a.secret.key", SECRET_KEY)
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
    .getOrCreate()
)

print("Spark session created")

df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(FILE_PATH)
)

print("number of records:", df.count())

null_except_df = df.filter(
    (df["Subtitle"].isNotNull())
)

print("number of records:", null_except_df.count())

print("Schema:")
df.printSchema()

print("Sample data:")
null_except_df.show(10)

df.writeTo("bronze.kaggle.dataset_tasks") \
  .using("iceberg") \
  .createOrReplace()

spark.stop()
print("Job finished")