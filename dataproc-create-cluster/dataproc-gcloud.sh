#!/usr/bin/env bash
# Google Cloud Dataproc from the command line: the same steps as the console clicks in the video.
# Run in Cloud Shell or anywhere the gcloud CLI is installed and logged in (gcloud auth login).
# Replace the placeholders. Check the flags with: gcloud dataproc clusters create --help
set -e
PROJECT=YOUR_PROJECT_ID
REGION=us-central1
CLUSTER=my-cluster

gcloud config set project "$PROJECT"

# 1. Enable the Dataproc API (once per project)
gcloud services enable dataproc.googleapis.com

# 2. A standard cluster: 1 master + 2 workers, default machine types.
#    --public-ip-address = the console's "Internal IP only" box unchecked (newer images default to internal IP only,
#    which blocks downloads from the internet). --delete-max-idle = scheduled deletion 1 hour after the last job.
gcloud dataproc clusters create "$CLUSTER" \
    --region="$REGION" \
    --num-workers=2 \
    --public-ip-address \
    --delete-max-idle=1h

gcloud dataproc clusters list --region="$REGION"

# 3. SSH into the master node (its VM name ends in -m). Find the zone in: gcloud compute instances list
gcloud compute ssh "$CLUSTER-m" --zone=YOUR_ZONE

# 4. Delete the cluster when you're done (HDFS data is deleted with it; keep data you need in Cloud Storage)
# gcloud dataproc clusters delete "$CLUSTER" --region="$REGION"
