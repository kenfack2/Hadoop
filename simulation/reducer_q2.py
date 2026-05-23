#!/usr/bin/env python3
import sys
from collections import defaultdict

# Dictionnaire pour stocker la somme des vitesses et le nombre d'occurrences par heure
hourly_data = defaultdict(lambda: {'sum': 0.0, 'count': 0})

for line in sys.stdin:
    parts = line.strip().split(',')
    if len(parts) < 7:
        continue
    
    # Extraire l'heure de Date_Heure (colonne 1)
    date_heure = parts[1]
    try:
        hour = int(date_heure.split(' ')[1].split(':')[0])
    except (IndexError, ValueError):
        continue
    
    # Extraire la vitesse (colonne 6)
    try:
        speed = float(parts[6])
    except ValueError:
        continue
    
    hourly_data[hour]['sum'] += speed
    hourly_data[hour]['count'] += 1

# Affichage des résultats pour chaque heure
for hour in sorted(hourly_data.keys()):
    avg_speed = hourly_data[hour]['sum'] / hourly_data[hour]['count']
    print(f'{hour}\t{avg_speed:.2f}')
