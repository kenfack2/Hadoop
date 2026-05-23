#!/bin/bash

STREAMING_JAR="/home/rostand/Bureau/hadoop/hadoop-3.3.6/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar"
HADOOP_OPTS="-D mapreduce.job.reduces=1 -D mapreduce.map.memory.mb=256 -D mapreduce.reduce.memory.mb=256 -D mapreduce.map.java.opts=-Xmx192m -D mapreduce.reduce.java.opts=-Xmx192m -D yarn.app.mapreduce.am.resource.mb=256 -D yarn.app.mapreduce.am.command-opts=-Xmx192m"

for q in 1 2 3 4; do
    echo "========================================="
    echo "Exécution de la question $q"
    echo "========================================="
    
    hdfs dfs -rm -r /output/q$q 2>/dev/null
    
    hadoop jar $STREAMING_JAR $HADOOP_OPTS \
        -input /input/trafic_transport.csv \
        -output /output/q$q \
        -mapper "python3 mapper.py" \
        -reducer "python3 reducer_q$q.py" \
        -file mapper.py \
        -file reducer_q$q.py
    
    echo "Résultats pour Q$q :"
    hdfs dfs -cat /output/q$q/part-00000 | head -10
    echo ""
done
