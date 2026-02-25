from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Bronze_To_Iceberg").getOrCreate()

df = spark.read.option("header", True).csv("s3a://bronze/DatasetTasks.csv")

spark.sql("CREATE NAMESPACE IF NOT EXISTS bronze.kaggle")

df.writeTo("bronze.kaggle.dataset_tasks") \
  .using("iceberg") \
  .createOrReplace()
  
spark.stop()  