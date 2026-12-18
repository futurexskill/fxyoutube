# Databricks Jobs triggers: schedules and file arrival

Notebooks and the job spec for the FutureX Skills hands-on lab video. Tested on Databricks Free Edition in December 2026
(serverless, Unity Catalog schema `workspace.shop`). Free to use.

## What you build
The `shop_daily` Lakeflow job starts on its own: first with a **schedule** (written as cron), then with a **file arrival
trigger** on the landing folder `/Volumes/workspace/shop/landing/orders/`. You land a new file, and the job runs by itself:
bronze grows to 19 rows, silver to 15. You also look at a **table update** trigger, and pause triggers you don't need.

## Files in this folder
- `jobs/land_orders.py`: task 1. With `day=0` it lands nothing (the file is already there)
- `jobs/check_quality.py`: with `day=0` it takes the day from the newest file in `orders_bronze`
- `jobs/log_issue.py`, `jobs/country_report.py`: the other task notebooks of the job
- `jobs_setup.py`: the notebook next to the job: setup cell, Part 4 (file arrival) lands `orders_day6.csv`, checks, and
  the exercise solutions
- `shop_daily_job.json`: the finished job spec, including the (paused) file arrival trigger

All `.py` files are Databricks notebooks: **Workspace → Import** them into one folder, for example `S-jobs`, with the task
notebooks in `S-jobs/jobs/`.

## Before you start
The job refreshes the `shop_pipeline` declarative pipeline. Build it first with the free files in
https://github.com/futurexskill/fxyoutube/tree/main/databricks-lakeflow-declarative-pipelines (days 1 to 3).
Create the job from `shop_daily_job.json` (replace `/Workspace/Users/<you>/S-jobs` with your folder and
`<shop_pipeline id>` with your pipeline) and run it with `day=4` and `day=5` once, so the landing folder holds days 1 to 5.
The checks in `jobs_setup.py` Parts 1 to 3 tell you when you are ready.

## Steps
**1. A schedule**
1. On the job's Tasks tab, under **Schedules & Triggers** → **Add trigger**. Status Active, type **Scheduled**.
2. Simple mode: every 1 day (no time of day). Switch to **Advanced**: set the time to **06:00** and a time zone.
3. **Show cron syntax** shows a Quartz cron expression: `0 0 6 * * ?` (seconds, minutes, hours, day of month, month,
   day of week; `?` = any day of the week). Fix the seconds to 0 if it kept the old ones. Create.
4. Pause it (the schedule stays on the job, nothing runs), then delete it: the next trigger watches files instead.

**2. Day zero**
**Edit parameters** → `day` = `0` → Save. Day zero tells `land_orders` to land nothing itself.

**3. A file arrival trigger**
1. Add trigger → Type list: Scheduled, File arrival, Table update, Continuous, Model update, Upstream job completion.
2. **File arrival**, location `/Volumes/workspace/shop/landing/orders/`. Advanced: minimum time between triggers and wait
   after last change both 0, so a new file starts a run right away.
3. **Test trigger** → Success (the trigger tracks up to 10,000 files). Create.
4. The first check only takes stock of the files already there (found 5, no run triggered).

**4. Land a file**
1. In `jobs_setup.py`, run the setup cell first (an idle session forgets `LANDING` and the helpers), then the Part 4 cell:
   it writes `orders_day6.csv` (order 18, customer C3, 55.00) and lists the folder: six files.
2. At the next check the job starts: *Launched: By file arrival*, with `day=0`. `land_orders` has nothing to land,
   `refresh_pipeline` picks up the new file, then `check_quality` and the country reports run (about 2 minutes).
3. Run the Part 4 check: bronze 19, silver 15, revenue for SG 135 → *part 4 ok*.

**5. Table update, then pause**
1. Add trigger → **Table update**: it watches tables instead of files (for example `orders_silver`). Cancel.
2. Pause the file arrival trigger: new files won't start runs until you resume it.

## Exercises (solutions in `jobs_setup.py`, under "Exercises: triggers")
1. Which day did `check_quality` check in the triggered run? Day 6: with `day=0` it takes the highest `orders_day`
   number in `orders_bronze`.
2. How do you tell a triggered run from one you started? The **Launched** column: *By file arrival* vs *Manually*.
3. Find the day 6 order in `orders_bronze` with the file it came from (the SQL cell after Part 4).

## Clean up
Keep the trigger paused (or delete it), and delete the job when you are done. Databricks Free Edition has no bill, but a
file arrival trigger left active starts a run for every new file.
