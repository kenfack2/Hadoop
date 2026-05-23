#!/usr/bin/env python3
import sys
from collections import defaultdict

hourly_data = defaultdict(lambda: {'sum': 0.0, 'count': 0})

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split('|')
    if len(parts) < 7:
        continue
    
    # Extraire l'heure de pickup_datetime (format: YYYY-MM-DD HH:MM:SS)
    pickup_datetime = parts[1]
    try:
        hour = int(pickup_datetime.split(' ')[1].split(':')[0])
    except (IndexError, ValueError):
        continue
    
    # Extraire la vitesse
    try:
        speed = float(parts[6])
        if speed > 0 and speed < 100:  # Filtrer les vitesses aberrantes (>100 mph)
            hourly_data[hour]['sum'] += speed
            hourly_data[hour]['count'] += 1
    except ValueError:
        continue

print("Heure\tVitesse_moyenne(mph)")
for hour in sorted(hourly_data.keys()):
    if hourly_data[hour]['count'] > 0:
        avg_speed = hourly_data[hour]['sum'] / hourly_data[hour]['count']
        print(f'{hour}\t{avg_speed:.2f}')
