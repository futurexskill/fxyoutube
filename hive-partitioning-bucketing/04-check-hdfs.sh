#!/usr/bin/env bash
# Look at what Hive wrote to HDFS (run on the master node, outside the Hive shell).
hadoop fs -ls /user/$USER/retailcust-partitioned                   # one folder per value: country=England, ...
hadoop fs -ls /user/$USER/retailcust-partitioned/country=England   # the data file for one country
hadoop fs -ls /user/$USER/retailcust-bucketed                      # 20 files: 000000_0 ... 000019_0
