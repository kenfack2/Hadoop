#!/usr/bin/env python3
import sys

current_zone = None
total_count = 0

for line in sys.stdin:
    # Le mapper a affiché la ligne brute. On extrait la 3ème colonne (ID_Zone_Dep)
    # Index 0: ID_Vehicule, 1: Date_Heure, 2: ID_Zone_Dep, 3: ID_Zone_Arr, 4: Duree, 5: Distance, 6: Vitesse
    parts = line.strip().split(',')
    if len(parts) < 3:
        continue
    zone = parts[2]

    if current_zone == zone:
        total_count += 1
    else:
        if current_zone is not None:
            print(f'{current_zone}\t{total_count}')
        current_zone = zone
        total_count = 1

# Dernière zone
if current_zone is not None:
    print(f'{current_zone}\t{total_count}')
