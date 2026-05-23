#!/usr/bin/env python3
import sys
from datetime import datetime

for line in sys.stdin:
    line = line.strip()
    # Ignorer l'en-tête
    if not line or line.startswith("VendorID"):
        continue
    
    parts = line.split(',')
    if len(parts) < 19:
        continue
    
    # Extraction des colonnes (ordre basé sur votre CSV)
    vendor_id = parts[0]           # VendorID
    pickup_datetime = parts[1]     # tpep_pickup_datetime (déjà lisible)
    dropoff_datetime = parts[2]    # tpep_dropoff_datetime
    trip_distance = parts[4]       # trip_distance
    pu_location_id = parts[7]      # PULocationID
    do_location_id = parts[8]      # DOLocationID
    
    # Calculer la durée en minutes
    try:
        pickup = datetime.strptime(pickup_datetime, '%Y-%m-%d %H:%M:%S')
        dropoff = datetime.strptime(dropoff_datetime, '%Y-%m-%d %H:%M:%S')
        duration_minutes = (dropoff - pickup).total_seconds() / 60.0
        if duration_minutes <= 0:
            duration_minutes = 1
    except:
        duration_minutes = 1
    
    # Récupérer la distance
    try:
        distance = float(trip_distance)
        if distance <= 0:
            distance = 0.1
    except:
        distance = 0.1
    
    # Calculer la vitesse (miles par heure)
    speed = round((distance / duration_minutes) * 60, 2)
    
    # Format: VendorID|PickupDateTime|PULocationID|DOLocationID|Duree(min)|Distance|Vitesse(mph)
    print(f"{vendor_id}|{pickup_datetime}|{pu_location_id}|{do_location_id}|{int(duration_minutes)}|{distance}|{speed}")
