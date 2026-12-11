# Hadoop cheat sheet: HDFS, MapReduce and YARN

Run these on the master node of a Hadoop cluster (for example, a Google Cloud Dataproc cluster over SSH).
`$USER` is your Linux user; your HDFS home folder is `/user/$USER`.

## HDFS: files, blocks and replication
```bash
hdfs dfs -mkdir -p /user/$USER/demo               # create a folder
hdfs dfs -put data.csv /user/$USER/demo/          # copy a local file into HDFS
hdfs dfs -ls /user/$USER/demo                     # list (the 2nd column is the replication factor)
hdfs dfs -cat /user/$USER/demo/data.csv | head    # read a file
hdfs dfs -du -h /user/$USER                       # space used

hdfs getconf -confKey dfs.blocksize               # default block size (134217728 = 128 MB)
hdfs getconf -confKey dfs.replication             # default replication factor
hdfs dfs -stat "block size %o, replication %r" /user/$USER/demo/data.csv

hdfs fsck /user/$USER/demo/data.csv -files -blocks -locations   # which blocks, on which data nodes
hdfs dfs -setrep -w 2 /user/$USER/demo/data.csv  # change the replication factor of one file

hdfs dfsadmin -report                             # data nodes, capacity, live/dead nodes
hdfs haadmin -getAllServiceState                  # only on high-availability clusters (active/standby name node)
```

## MapReduce: run a job
```bash
# word count, from the examples jar that ships with Hadoop
# (Dataproc path shown; on other distributions search for hadoop-mapreduce-examples*.jar)
hdfs dfs -mkdir -p /user/$USER/wc-in
hdfs dfs -put some-text-file.txt /user/$USER/wc-in/
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar wordcount \
    /user/$USER/wc-in /user/$USER/wc-out
hdfs dfs -cat /user/$USER/wc-out/part-r-00000 | head
```
The output folder must not exist yet: delete it with `hdfs dfs -rm -r /user/$USER/wc-out` before a rerun.

## YARN: who runs what
```bash
yarn node -list                                   # node managers (workers) and their state
yarn application -list                            # running applications (MapReduce, Spark, Tez ...)
yarn application -list -appStates FINISHED        # finished ones
yarn application -status <application_id>         # one application
yarn logs -applicationId <application_id>         # its container logs
yarn application -kill <application_id>           # stop it
```

## In short
- **HDFS** splits files into big blocks (128 MB by default) and keeps 3 copies of each on different machines.
  The name node keeps the metadata; data nodes hold the blocks.
- **MapReduce** runs one map task per block, shuffles the output by key, and reduces each key's values.
- **YARN** (resource manager + node managers + one application master per job) hands out CPU and memory, so
  MapReduce, Tez and Spark can share one cluster.
