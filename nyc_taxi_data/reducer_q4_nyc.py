#!/usr/bin/env python3
import sys
from collections import defaultdict

zone_data = defaultdict(lambda: {'total_dist': 0.0, 'total_dur': 0, 'count': 0})

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split('|')
    if len(parts) < 7:
        continue
    
    zone = parts[2]  # PULocationID
    
    try:
        distance = float(parts[5])  # Distance en miles
        duree = float(parts[4])     # Durée en minutes
        if distance > 0 and duree > 0:
            zone_data[zone]['total_dist'] += distance
            zone_data[zone]['total_dur'] += duree
            zone_data[zone]['count'] += 1
    except ValueError:
        continue

print("ZoneID\tRatio(miles/min)\tVitesse(mph)\tInterprétation")
print("-" * 80)

# Trier par ratio (congestion)
for zone, data in sorted(zone_data.items(), key=lambda x: x[1]['total_dist'] / x[1]['total_dur'] if x[1]['total_dur'] > 0 else 0):
    if data['total_dur'] > 0:
        ratio = data['total_dist'] / data['total_dur']  # miles par minute
        speed_mph = ratio * 60  # miles par heure
        
        # Interprétation
        if speed_mph < 10:
            interpretation = "CONGESTION SEVERE"
        elif speed_mph < 20:
            interpretation = "Congestion modérée"
        elif speed_mph < 35:
            interpretation = "Circulation normale"
        else:
            interpretation = "Circulation fluide"
        
        print(f'{zone}\t{ratio:.4f}\t\t{speed_mph:.1f}\t{interpretation}')
