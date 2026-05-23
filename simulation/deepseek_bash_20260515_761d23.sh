# 1. Arrêter tous les services
stop-all.sh

# 2. Tuer tous les processus Hadoop
pkill -f hadoop
pkill -f org.apache.hadoop

# 3. Supprimer TOUTES les données HDFS
rm -rf /home/rostand/Bureau/hadoop/hadoop-3.3.6/data/
rm -rf /tmp/hadoop-*
rm -rf /tmp/yarn-*

# 4. Recréer les répertoires avec les bons chemins
mkdir -p /home/rostand/Bureau/hadoop/hadoop-3.3.6/data/namenode
mkdir -p /home/rostand/Bureau/hadoop/hadoop-3.3.6/data/datanode

# 5. Donner les bonnes permissions
chmod -R 755 /home/rostand/Bureau/hadoop/hadoop-3.3.6/data/
chown -R rostand:rostand /home/rostand/Bureau/hadoop/hadoop-3.3.6/data/

# 6. Vérifier la configuration hdfs-site.xml
cat > /home/rostand/Bureau/hadoop/hadoop-3.3.6/etc/hadoop/hdfs-site.xml << 'EOF'
<configuration>
    <property>
        <name>dfs.replication</name>
        <value>1</value>
    </property>
    <property>
        <name>dfs.namenode.name.dir</name>
        <value>file:///home/rostand/Bureau/hadoop/hadoop-3.3.6/data/namenode</value>
    </property>
    <property>
        <name>dfs.datanode.data.dir</name>
        <value>file:///home/rostand/Bureau/hadoop/hadoop-3.3.6/data/datanode</value>
    </property>
    <property>
        <name>dfs.namenode.datanode.registration.ip-hostname-check</name>
        <value>false</value>
    </property>
    <property>
        <name>dfs.datanode.use.datanode.hostname</name>
        <value>false</value>
    </property>
</configuration>
EOF

# 7. Formater le NameNode
hdfs namenode -format -force

# 8. Démarrer HDFS
start-dfs.sh

# 9. Attendre que les services démarrent (important !)
sleep 15

# 10. Vérifier les processus
jps

# 11. Vérifier le rapport (maintenant la capacité devrait être > 0)
hdfs dfsadmin -report

# 12. Vérifier les logs si toujours zéro
tail -30 /home/rostand/Bureau/hadoop/hadoop-3.3.6/logs/hadoop-rostand-datanode-*.log