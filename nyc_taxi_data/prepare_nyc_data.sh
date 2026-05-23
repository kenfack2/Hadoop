#!/bin/bash

echo "=== Préparation des données NYC Taxi 2025 ==="

# Se placer dans le bon dossier
cd ~/Bureau/hadoop/Hadoop_python

# Créer le dossier si nécessaire
mkdir -p nyc_taxi_data
cd nyc_taxi_data

# Vérifier que le fichier Parquet existe
if [ ! -f "yellow_tripdata_2025-01.parquet" ]; then
    echo "Téléchargement du fichier Parquet..."
    wget -q https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet
    echo "Téléchargement terminé"
fi

# Convertir le Parquet en CSV (échantillon de 50000 lignes)
echo "Conversion du Parquet en CSV (échantillon de 50000 lignes)..."
parquet-tools csv yellow_tripdata_2025-01.parquet 2>/dev/null | head -50001 > nyc_taxi_sample.csv

# Vérifier
if [ -f "nyc_taxi_sample.csv" ]; then
    echo "✅ Fichier créé : nyc_taxi_sample.csv"
    echo "   Nombre de lignes : $(wc -l < nyc_taxi_sample.csv)"
    echo "   Taille : $(du -h nyc_taxi_sample.csv | cut -f1)"
else
    echo "❌ Erreur lors de la conversion"
    exit 1
fi

# Upload vers HDFS
echo "Upload vers HDFS..."
hdfs dfs -mkdir -p /input/nyc_taxi
hdfs dfs -put -f nyc_taxi_sample.csv /input/nyc_taxi/sample.csv

echo "✅ Terminé !"
echo ""
echo "Pour vérifier :"
echo "  hdfs dfs -ls /input/nyc_taxi/"
echo "  hdfs dfs -cat /input/nyc_taxi/sample.csv | head -5"
