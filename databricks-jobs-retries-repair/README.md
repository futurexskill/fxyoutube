# Databricks Jobs: repair a failed run and add automatic retries

Notebooks and the job spec for the FutureX Skills hands-on lab video. Tested on Databricks Free Edition in December 2026
(serverless, Unity Catalog schema `workspace.shop`). Free to use.

## What you build
A Lakeflow job (`shop_daily`) whose first task, `land_orders`, fails on purpose when the job parameter `flaky` is `true`.
You recover in two ways: by hand with **Repair run**, and automatically with a **retry policy**. You also add a run
duration threshold that warns at 2 minutes and stops the task at 10.

How the failure works: with `flaky=true`, `land_orders` looks for a marker file named after the run ID
(`/Volumes/workspace/shop/landing/_state/flaky_run_<run id>`). On the first attempt it isn't there, so the task writes it
and raises `RuntimeError: Simulated failure on the first attempt`. The next attempt of the same run (a repair or a retry)
finds the marker and carries on. A new run gets a new ID, so it fails once again.

## Files in this folder
- `jobs/land_orders.py`: task 1, lands one day of orders into the landing volume (and the flaky failure)
- `jobs/check_quality.py`: counts what reached silver and passes it on as task values
- `jobs/log_issue.py`: runs on the true branch of the `any_dropped` condition, writes to `job_issues`
- `jobs/country_report.py`: runs once per country inside a For each task
- `jobs_setup.py`: the notebook next to the job: setup cell, checks after each run, exercises with solutions
- `shop_daily_job.json`: the finished job spec (tasks, parameters, retries, trigger) for reference

All `.py` files are Databricks notebooks: **Workspace → Import** them into one folder, for example `S-jobs`, with the task
notebooks in `S-jobs/jobs/`.

## Before you start
The job refreshes the `shop_pipeline` declarative pipeline and reads its tables. Build it first with the free files in
https://github.com/futurexskill/fxyoutube/tree/main/databricks-lakeflow-declarative-pipelines (days 1 to 3).
Then run Part 1 of `jobs_setup.py`: it checks bronze has 13 rows and silver 10, and creates `job_issues` and
`country_revenue`.

Create the job (**Jobs & Pipelines → Create → Job**) with the tasks in `shop_daily_job.json`: `land_orders` →
`refresh_pipeline` (pipeline task: `shop_pipeline`) → `check_quality` → `any_dropped` (if/else: dropped > 0) →
`log_issue`, plus `country_reports` (For each over `["IN","UK","SG","US"]`, concurrency 2) after `refresh_pipeline`.
Job parameters: `day` = `4`, `flaky` = `false`. Replace `/Workspace/Users/<you>/S-jobs` with your folder.

## Steps
**1. Prepare land_orders for a failure**
1. Open the job, select `land_orders`. Add the task parameter `run_id` = `{{job.run_id}}` (Databricks fills in the
   current run's ID; the task names its marker file with it).
2. Retries: choose **No retries**, and untick **serverless auto-optimization** (it can add retries of its own). Confirm.
   Retries now shows **Add**. Save the task.

**2. Fail on purpose**
1. **Run now with different settings**: `flaky` = `true`, `day` = `4` → Run.
2. The run fails after about 13 seconds. Timeline: `land_orders` failed, every task after it was skipped. Graph: the
   other tasks say *Upstream failed*.
3. Click `land_orders`: the error is `RuntimeError: Simulated failure on the first attempt (day 4)`.

**3. Repair the run**
1. On the run, click **Repair run**. The dialog preselects the failed task and every task after it (six tasks), with
   `flaky` still `true` → Repair run.
2. Same run ID, so `land_orders` finds its marker: *marker found: this is a retry, carrying on*, and lands day 4 (2 rows).
   The run turns green. Next to the task title, the picker shows **Repair 1, latest**.

**4. Add retries**
1. `land_orders` → Retries → **Add**: retry at most **2** times (3 attempts in total), wait **30 seconds** between
   retries (the default is 15 minutes). Auto-optimization stays off. Confirm.
2. **Metric thresholds** → **Run duration**: warning **2 minutes**, timeout **10 minutes**. Save the task.
3. Run now with different settings, `flaky` = `true`. `land_orders` fails, then shows *Waiting for retry*; the other
   tasks are blocked, not failed. After the wait the retry scheduler starts attempt 2, it succeeds, and the whole run
   succeeds by itself.

## Exercises (solutions in `jobs_setup.py`, under "Exercises: retries and repair runs")
1. Find the marker files `land_orders` left behind: one per run with `flaky=true` (25 bytes each). Solution:
   `display(dbutils.fs.ls(f"{LANDING}/_state"))`. If the session sat idle, run the setup cell first.
2. Open the repaired run, click `land_orders`, and open the picker next to the title: **Original** (failed) and
   **Repair 1** (succeeded).
3. In the run that retried by itself: the picker says **Retry first, latest**, and *Launched* says **by retry
   scheduler**. Two attempts; pick Original to see it failed after about 12 seconds, then the retry started after the
   30-second wait.

## Clean up
Pause or delete the job's trigger if you added one, and delete the job when you are done. Databricks Free Edition has
no bill, but its serverless quota is shared by everything you run.
