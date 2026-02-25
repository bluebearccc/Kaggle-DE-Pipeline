from datetime import datetime
from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1),
}

with DAG(
    dag_id="test_upload_to_minIO_dag",
    default_args=default_args,
    schedule=None,
    catchup=False,
) as dag:

    ingest_to_bronze = SparkSubmitOperator(
        task_id="test_upload_to_minIO",
        application="/opt/airflow/jobs/kaggle_to_minIo.py",
        conn_id="spark_default",
        deploy_mode="client",
        jars="/opt/airflow/custom-jars/iceberg-spark-runtime-3.5_2.12-1.5.0.jar,/opt/airflow/custom-jars/hadoop-aws-3.3.4.jar,/opt/airflow/custom-jars/aws-java-sdk-bundle-1.12.262.jar",

        conf={
            "spark.sql.catalog.bronze": "org.apache.iceberg.spark.SparkCatalog",
            "spark.sql.catalog.bronze.type": "rest",
            "spark.sql.catalog.bronze.uri": "http://iceberg-rest:8181",
            "spark.sql.catalog.bronze.warehouse": "s3a://warehouse/",
            "spark.sql.extensions": "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",

            "spark.hadoop.fs.s3a.endpoint": "http://minio:9000",
            "spark.hadoop.fs.s3a.access.key": "admin",
            "spark.hadoop.fs.s3a.secret.key": "password",
            "spark.hadoop.fs.s3a.path.style.access": "true",
            "spark.hadoop.fs.s3a.connection.ssl.enabled": "false",
        },

        executor_memory="2g",
        driver_memory="1g",
        verbose=True,
    )
    