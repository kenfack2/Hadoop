#!/usr/bin/env python3
import sys
from collections import defaultdict

zone_data = defaultdict(lambda: {'total_dist': 0.0, 'total_dur': 0})

for line in sys.stdin:
    parts = line.strip().split(',')
    if len(parts) < 6:
        continue
    
    zone = parts[2]  # ID_Zone_Dep
    try:
        distance = float(parts[5])
        duree = int(parts[4])  # Durée en secondes ou minutes (selon génération)
    except (ValueError, IndexError):
        continue
    
    zone_data[zone]['total_dist'] += distance
    zone_data[zone]['total_dur'] += duree

# Calcul du ratio
for zone, data in zone_data.items():
    if data['total_dur'] > 0:
        ratio = data['total_dist'] / data['total_dur']
        print(f'{zone}\t{ratio:.4f}')
    else:
        print(f'{zone}\t0')
