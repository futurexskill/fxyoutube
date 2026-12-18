# Amazon MWAA: an Airflow DAG that runs a Glue job

## What you build
A managed Apache Airflow environment (Amazon MWAA, Airflow 3.3.1) that picks up a DAG from S3. The DAG has one task, a
`GlueJobOperator` that starts an AWS Glue Python shell job, waits for it, and shows its log. The job cleans `orders.csv`
(drops rows with a missing or negative amount, trims and upper-cases the status) and writes `out/orders_clean.csv`.

- Region: US East (N. Virginia), us-east-1
- Cost: about $0.50 if you create, run and delete in one sitting. mw1.micro $0.29/h, billed while the environment exists
  (create ~40 min + run + delete ~20 min); the "Create MWAA VPC" stack has 2 NAT gateways ($0.045/h each) + 2 public IPs
  ($0.005/h each); Glue Python shell 0.0625 DPU × $0.44/DPU-hour, 1-minute minimum. **Delete everything at the end.**
- Tested in December 2026.

## Files
- `orders.csv`: 8 orders, some messy on purpose.
- `clean_orders.py`: the Glue Python shell script (Python 3.9, boto3 only).
- `run_glue_clean.py`: the DAG (`from airflow.sdk import DAG`, `GlueJobOperator`, `schedule=None`).
- `glue-trust.json`: trust policy for the Glue role.
- `mwaa-glue-policy.json`: the inline policy the MWAA execution role needs (GetJob, StartJobRun, GetJobRun on the one job).
- `cloudshell-commands.sh`: every shell command in order, including the full clean-up and the "nothing left" checks.

## Steps
1. **Prep (no hourly cost yet)** – CloudShell blocks 1–4: a versioned bucket `dea-n9-airflow-<digits>` with `data/`, `scripts/`,
   `dags/`; the Glue role and the job `dea-n9-clean`; one manual run; find which AZ name is `use1-az3` (MWAA can't use it).
2. **Environment** – MWAA → Create environment: name `dea-n9-env`, Airflow 3.3.1, S3 bucket + `dags` folder → Next →
   **Create MWAA VPC** (CloudFormation, stack `dea-n9-vpc`, EnvironmentName `dea-n9`) → pick that VPC (two private subnets,
   check neither is in `use1-az3`) → Web server access **Public network** → new security group → class **mw1.micro** →
   task logs INFO → Create a new role → Create environment. Right away, block 5: add `mwaa-glue-policy.json` to the new role.
3. **Run** – when Available (~40 min): Open Airflow UI → Dags → `dea_n9_glue_clean` → unpause → Trigger → Single Run → open
   the task: the log shows the Glue run going RUNNING → SUCCEEDED. Block 6 shows both Glue runs and the output file.
4. **Clean-up (same sitting)** – Delete the environment first; block 7 deletes the Glue job and role, then (once the environment
   is gone) the security group MWAA left in the VPC, the stack (NAT gateways, IPs, subnets, VPC), the MWAA execution role and its
   `MWAA-Execution-Policy-…`, the `airflow-dea-n9-env-*` log groups, every object version and the bucket. Block 8 counts what's left.

## Try it yourself
- Add an `S3KeySensor` before the Glue task so the DAG waits for `data/orders.csv`.
- Give the DAG `schedule="@daily"` and watch the next run appear.
- Pass the bucket from the DAG with `script_args={"--bucket": "..."}` instead of the job's default argument.
