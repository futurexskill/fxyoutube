# Databricks CI/CD: Git folders and bundles, dev to prod (hands-on lab, Databricks Free Edition)

Files for the video "Databricks CI/CD: Git Folders, Asset Bundles and Dev/Prod Deploys | Hands-On Lab".
Declarative Automation Bundles were formerly called Databricks Asset Bundles; the `databricks bundle` commands are the same.

## Before you start
1. No `workspace.shop.orders_silver` table yet? Run `setup_shop_tables.sql` in the SQL editor (small sample data).
2. Copy this folder into your own GitHub repository (root of the repo), then in Databricks: Create > Git folder.

## What's here
- `notebooks/daily_revenue.py`: the daily revenue report (widget `schema`, default `cicd_dev`).
- `databricks.yml`: bundle `shop_reports`, variable `schema`, targets `dev` (development, default) and `prod` (production).
- `resources/daily_revenue.job.yml`: job `daily_revenue`, daily at 06:00 UTC, task `build_report`, parameter `schema: ${var.schema}`.
- `.gitignore`: `.databricks/` (local deploy state, never committed).
- `.github/workflows/deploy.yml`: part 4: validate on pull requests, deploy prod on merge (shown as a walk-through in the video).
- `part2-minimal/`: the first, minimal bundle from part 2 (dev target only, no schedule). To start from it, put its `databricks.yml` and `resources/daily_revenue.job.yml` in place of the ones in the repo root.

## Commands (Web Terminal in the Git folder, or your machine with the Databricks CLI signed in)

    databricks bundle validate
    databricks bundle deploy                 # dev: [dev <you>] daily_revenue, schedule paused
    databricks bundle run daily_revenue
    databricks bundle deploy -t prod         # prod: daily_revenue, schedule on
    databricks bundle summary -t prod
    databricks bundle destroy --auto-approve
    databricks bundle destroy -t prod --auto-approve
    databricks schemas delete workspace.cicd_dev --force
    databricks schemas delete workspace.cicd_prod --force

## Running part 4 yourself
GitHub Actions needs three repository secrets that you create yourself (Settings > Secrets and variables > Actions):
`DATABRICKS_HOST` (workspace URL), `DATABRICKS_CLIENT_ID` (a service principal's application ID) and
`DATABRICKS_CLIENT_SECRET` (an OAuth secret for that service principal). Give the service principal workspace access and
privileges on the catalog and schemas the job writes to. Never commit a secret to the repository.

## Exercises
1. Add a second task to the job that runs after `build_report`, validate, deploy to dev, and check the task order in the Jobs UI.
2. Add a variable for the schedule's hour and override it in the prod target; `bundle summary -t prod` shows the result.
3. Open a pull request that changes the notebook and walk through what the workflow would run on the PR and after the merge.
