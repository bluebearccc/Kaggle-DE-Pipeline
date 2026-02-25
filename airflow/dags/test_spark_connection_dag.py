from datetime import datetime
from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1),
}

with DAG(
    dag_id="test_spark_connection",
    default_args=default_args,
    schedule=None,
    catchup=False,
) as dag:

    test_spark = SparkSubmitOperator(
        task_id="test_spark_submit",
        application="/opt/airflow/jobs/test_spark.py",
        conn_id="spark_default",
        name="test-spark-airflow",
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
        verbose=True,
    )