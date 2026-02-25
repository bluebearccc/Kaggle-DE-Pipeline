from datetime import datetime
from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2025, 1, 1),
}

with DAG(
    dag_id="read_dataset_tasks_from_minio",
    default_args=default_args,
    schedule_interval=None,  
) as dag:

    run_spark_job = SparkSubmitOperator(
        task_id="run_read_dataset_tasks",
        application="/opt/airflow/jobs/read_dataset_tasks.py",
        conn_id="spark_default",
        deploy_mode="client",
        jars="/opt/airflow/custom-jars/iceberg-spark-runtime-3.5_2.12-1.5.0.jar,/opt/airflow/custom-jars/hadoop-aws-3.3.4.jar,/opt/airflow/custom-jars/aws-java-sdk-bundle-1.12.262.jar",
        conf={
            "spark.sql.catalog.bronze": "org.apache.iceberg.spark.SparkCatalog",
            "spark.sql.catalog.bronze.type": "rest",
            "spark.sql.catalog.bronze.uri": "http://iceberg-rest:8181",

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

    run_spark_job