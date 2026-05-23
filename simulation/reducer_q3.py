#!/usr/bin/env python3
import sys

current_veh = None
total_dist = 0.0
# On stocke tous les résultats pour les trier à la fin
results = []

for line in sys.stdin:
    parts = line.strip().split(',')
    if len(parts) < 6:
        continue
    
    vehicle_id = parts[0]
    try:
        distance = float(parts[5])
    except ValueError:
        continue
    
    if current_veh == vehicle_id:
        total_dist += distance
    else:
        if current_veh is not None:
            results.append((total_dist, current_veh))
        current_veh = vehicle_id
        total_dist = distance

# Ajouter le dernier
if current_veh is not None:
    results.append((total_dist, current_veh))

# Trier par distance (décroissant) et afficher le top 10
results.sort(reverse=True)
for dist, veh in results[:10]:
    print(f'{veh}\t{dist:.2f}')
