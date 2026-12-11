# Hadoop Interview Questions and Answers

Companion notes for the FutureX Skills video "Hadoop Interview Questions and Answers". Try to answer each question out loud before reading the answer.

## The 12 questions

1. **What is big data?** Data that's too big, arrives too fast, or is too varied for a single machine to store and process: volume, velocity and variety.
2. **What problem does Hadoop solve?** It stores data across a cluster of ordinary machines and processes it in parallel on the machines where the data lives, instead of moving the data.
3. **What does the NameNode do?** It's the master of HDFS. It keeps only metadata: the files, their blocks, and where each block is stored. The data itself lives on the DataNodes.
4. **How does HDFS survive a failure?** Each block is stored on several different machines. If a DataNode fails, HDFS makes new copies from the others. For the NameNode, production clusters run a standby NameNode that takes over if the active one fails. The older Secondary NameNode only saved checkpoints; it was never a backup.
5. **Explain MapReduce.** Mappers read blocks in parallel and output key-value pairs. The shuffle groups all values with the same key, and reducers combine them and write the result to HDFS.
6. **What is YARN?** Hadoop's resource manager. The ResourceManager tracks the cluster, NodeManagers run containers on each worker, and every application gets its own ApplicationMaster. It runs MapReduce, Tez and Spark.
7. **How does Hive run a query?** It turns HiveQL into an execution plan and runs it on the cluster (Tez by default). Tables are just metadata in the Hive metastore, applied to files when you read them: schema on read.
8. **Managed vs external table?** Dropping a managed table deletes its data. Dropping an external table removes only the definition; the files stay.
9. **Partitioning vs bucketing?** Partitioning makes a folder per value, for columns with few values like country or date. Bucketing hashes a column into a fixed number of files, for columns with many values like customer ID.
10. **Default HDFS block size and replication factor?** 128 MB per block and 3 copies of every block (`dfs.blocksize`, `dfs.replication`); both are configurable.
11. **What is a combiner?** A mini reducer that runs on each mapper's output before the shuffle. It pre-aggregates locally, so much less data crosses the network. Use it only when the operation can be split up safely (associative and commutative, like sum or max).
12. **What is speculative execution?** When one task runs much slower than the others, Hadoop starts a copy of it on another node. Whichever copy finishes first wins and the other is killed.

**Tip:** interviewers also ask how this maps to the cloud. Spark has replaced MapReduce for most processing, and cloud object storage often replaces HDFS, but the ideas (blocks, parallelism, shuffle, partitions) are the same.

## Practice prompts

Paste these into any AI assistant.

1. **Mock interview**
   > Act as a data engineering interviewer. Ask me Hadoop questions one at a time (HDFS, NameNode, MapReduce, YARN, Hive, partitioning and bucketing). Wait for my answer, then score it 1–5, tell me what was missing, and give a model answer in 2–3 sentences.

2. **Follow-ups**
   > For the question "[question]", give me the 3 most likely follow-up questions an interviewer would ask, with short model answers.

3. **Hadoop to cloud**
   > Explain how each of these maps to a modern cloud data platform: HDFS, MapReduce, YARN, Hive metastore, partitioning. One line each, then one interview-ready sentence that ties them together.
