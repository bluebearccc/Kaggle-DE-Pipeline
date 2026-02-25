import os
import subprocess
from pyspark.sql import SparkSession

DATASET = "kaggle/meta-kaggle"
FILES = [
    "Competitions.csv",
    "DatasetTags.csv",
    "DatasetTasks.csv"
]
DOWNLOAD_DIR = "/tmp/kaggle"

BUCKET = "bronze"


spark = (
    SparkSession.builder
    .appName("Kaggle_Download_And_Upload")
    .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
    .config("spark.hadoop.fs.s3a.access.key", "admin")
    .config("spark.hadoop.fs.s3a.secret.key", "password")
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
    .getOrCreate()
)

print("Spark session created")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

print("Downloading dataset from Kaggle...")

for file in FILES:
    S3_FILE_PATH = f"s3a://{BUCKET}/{file}"
    
    subprocess.run([
        "kaggle", "datasets", "download",
        "-d", DATASET,
        "-f", file,
        "-p", DOWNLOAD_DIR,
        "--unzip"
    ], check=True)
    
    print(f"Downloaded: {file}")

    local_file_path = os.path.join(DOWNLOAD_DIR, file)

    if not os.path.exists(local_file_path):
        raise FileNotFoundError(f"File not found: {local_file_path}")

    print(f"Downloaded file: {local_file_path}")
    print("Uploading file to MinIO...")

    hadoop_conf = spark._jsc.hadoopConfiguration()

    uri = spark._jvm.java.net.URI(S3_FILE_PATH)
    fs = spark._jvm.org.apache.hadoop.fs.FileSystem.get(uri, hadoop_conf)

    src = spark._jvm.org.apache.hadoop.fs.Path("file://" + local_file_path)
    dst = spark._jvm.org.apache.hadoop.fs.Path(S3_FILE_PATH)

    if fs.exists(dst):
        fs.delete(dst, True)

    fs.copyFromLocalFile(False, True, src, dst)

    print(f"Upload completed: {S3_FILE_PATH}")
    os.remove(local_file_path)
    print(f"Removed local file: {local_file_path}")
    
spark.stop()
print("Job finished successfully!")