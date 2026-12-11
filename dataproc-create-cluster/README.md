# Google Cloud Dataproc: create a Hadoop and Spark cluster

Resources for the FutureX Skills video **"Google Cloud Dataproc Tutorial: Create a Hadoop & Spark Cluster"**.

| File | What it is |
|---|---|
| [`dataproc-gcloud.sh`](dataproc-gcloud.sh) | The video's console steps as `gcloud` commands: enable the API, create, SSH, delete |

## Steps (console, as in the video)
1. Create a Google Cloud account. New customers get free trial credit; check the current offer when you sign up.
2. Search for **Dataproc**, enable the Dataproc API.
3. **Create cluster → Cluster on Compute Engine**, standard type (1 master, N workers). Keep the defaults.
4. Under **Customize cluster**, uncheck **Internal IP only**, then **Create**.
5. Open the cluster → **VM instances** → **SSH** on the master node.
6. Delete the cluster when you're done. You can create a new one in minutes.

## Three habits that protect your credit
- Delete the cluster when you finish.
- Turn on scheduled deletion (`--delete-max-idle`) so an idle cluster deletes itself.
- Keep data you want to reuse in Cloud Storage: HDFS data is deleted with the cluster.
