#!/usr/bin/env bash
# Run on the master node of a Hadoop cluster (for example, a Google Cloud Dataproc cluster, over SSH).
# Downloads the 1-million-row sample file and puts it into HDFS under your home folder.
set -e
wget https://raw.githubusercontent.com/futurexskill/bigdata/refs/heads/master/retailstore_large.zip
unzip retailstore_large.zip                      # -> retailstore_large.csv

hadoop fs -mkdir -p /user/$USER/retailcust
hadoop fs -put retailstore_large.csv /user/$USER/retailcust/
hadoop fs -ls /user/$USER/retailcust
