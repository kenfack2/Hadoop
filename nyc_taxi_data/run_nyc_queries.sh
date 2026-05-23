#!/bin/bash

echo "========================================="
echo "Exécution des requêtes sur NYC Taxi 2025"
echo "========================================="

STREAMING_JAR="/home/rostand/Bureau/hadoop/hadoop-3.3.6/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar"

HADOOP_OPTS="-D mapreduce.job.reduces=1 \
             -D mapreduce.map.memory.mb=512 \
             -D mapreduce.reduce.memory.mb=512 \
             -D mapreduce.map.java.opts=-Xmx384m \
             -D mapreduce.reduce.java.opts=-Xmx384m \
             -D yarn.app.mapreduce.am.resource.mb=512"

# Vérifier que le fichier est dans HDFS
if ! hdfs dfs -test -e /input/nyc_taxi/sample.csv; then
    echo "Erreur: Fichier /input/nyc_taxi/sample.csv non trouvé"
    echo "Exécutez d'abord: ./prepare_nyc_data.sh"
    exit 1
fi

for q in 1 2 3 4; do
    echo ""
    echo "=== Question $q ==="
    
    hdfs dfs -rm -r /output/nyc_q$q 2>/dev/null
    
    hadoop jar $STREAMING_JAR $HADOOP_OPTS \
        -input /input/nyc_taxi/sample.csv \
        -output /output/nyc_q$q \
        -mapper "python3 mapper_nyc.py" \
        -reducer "python3 reducer_q${q}_nyc.py" \
        -file mapper_nyc.py \
        -file reducer_q${q}_nyc.py
    
    if [ $? -eq 0 ]; then
        echo "✅ Question $q terminée"
        echo "Résultats :"
        hdfs dfs -cat /output/nyc_q$q/part-00000 | head -20
    else
        echo "❌ Erreur Question $q"
    fi
done

echo ""
echo "=== Tous les traitements sont terminés ==="
