#!/usr/bin/env python3
import sys

current_vehicle = None
total_distance = 0.0
results = []

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split('|')
    if len(parts) < 6:
        continue
    
    vehicle_id = parts[0]  # VendorID (1, 2, 4, etc.)
    
    try:
        distance = float(parts[5])  # Distance en miles
    except ValueError:
        continue
    
    if current_vehicle == vehicle_id:
        total_distance += distance
    else:
        if current_vehicle is not None:
            results.append((total_distance, current_vehicle))
        current_vehicle = vehicle_id
        total_distance = distance

if current_vehicle is not None:
    results.append((total_distance, current_vehicle))

# Trier par distance décroissante
results.sort(reverse=True)

print("Rang\tVendorID\tDistance_totale(miles)")
print("-" * 45)
for i, (dist, veh) in enumerate(results[:10], 1):
    print(f'{i}\t{veh}\t\t{dist:.2f}')
