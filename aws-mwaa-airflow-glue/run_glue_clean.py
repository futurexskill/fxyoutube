# Airflow DAG for MWAA: one task that runs the Glue job dea-n9-clean and waits for it
from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator

with DAG(
    dag_id="dea_n9_glue_clean",
    start_date=datetime(2026, 12, 1),
    schedule=None,          # run only when we trigger it
    catchup=False,
    tags=["dea-n9"],
) as dag:
    GlueJobOperator(
        task_id="run_glue_clean",
        job_name="dea-n9-clean",       # the job already exists: the operator just starts it
        region_name="us-east-1",
        wait_for_completion=True,      # the task stays running until the Glue run finishes
    )
