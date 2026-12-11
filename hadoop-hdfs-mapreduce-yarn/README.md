# Hadoop explained: HDFS, MapReduce and YARN

Resources for the FutureX Skills video **"Hadoop Explained: HDFS, MapReduce and YARN for Beginners"**.

| File | What it is |
|---|---|
| [`hadoop-cheat-sheet.md`](hadoop-cheat-sheet.md) | HDFS, MapReduce and YARN commands that show the ideas from the video on a real cluster |

## Try it
You need a Hadoop cluster. The quickest way is a small Google Cloud Dataproc cluster (see the
`dataproc-create-cluster` folder of this repository). Open an SSH session to the master node and run the commands
from the cheat sheet: check the block size and replication factor, see which data nodes hold a file's blocks, run
the word-count MapReduce job, and watch it in YARN. Delete the cluster when you're done.
