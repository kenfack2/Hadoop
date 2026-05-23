#!/usr/bin/env python3
import sys
from datetime import datetime

for line in sys.stdin:
    line = line.strip()
    # Ignorer l'en-tête et les lignes vides
    if not line or line.startswith("VendorID"):
        continue
    
    parts = line.split(',')
    if len(parts) < 19:
        continue
    
    # Extraction des colonnes (ordre basé sur l'inspect)
    vendor_id = parts[0]           # VendorID
    pickup_timestamp = parts[1]    # tpep_pickup_datetime (microseconds)
    dropoff_timestamp = parts[2]   # tpep_dropoff_datetime (microseconds)
    trip_distance = parts[4]       # trip_distance
    pu_location_id = parts[7]      # PULocationID (index 7)
    do_location_id = parts[8]      # DOLocationID (index 8)
    
    # Convertir les timestamps (microsecondes depuis epoch)
    try:
        # Les timestamps sont en microsecondes
        pickup_sec = int(pickup_timestamp) / 1000000
        dropoff_sec = int(dropoff_timestamp) / 1000000
        
        pickup_dt = datetime.fromtimestamp(pickup_sec)
        dropoff_dt = datetime.fromtimestamp(dropoff_sec)
        
        # Format lisible pour la date/heure
        pickup_datetime = pickup_dt.strftime('%Y-%m-%d %H:%M:%S')
        
        # Calculer la durée en minutes
        duration_seconds = dropoff_sec - pickup_sec
        duration_minutes = duration_seconds / 60.0
        if duration_minutes <= 0:
            duration_minutes = 1
    except (ValueError, TypeError) as e:
        pickup_datetime = "1970-01-01 00:00:00"
        duration_minutes = 1
    
    # Récupérer la distance
    try:
        distance = float(trip_distance)
        if distance <= 0:
            distance = 0.1
    except (ValueError, TypeError):
        distance = 0.1
    
    # Calculer la vitesse (miles par heure)
    speed = round((distance / duration_minutes) * 60, 2) if duration_minutes > 0 else 0
    
    # Format de sortie : VendorID|PickupDateTime|PULocationID|DOLocationID|Duree(min)|Distance|Vitesse(mph)
    print(f"{vendor_id}|{pickup_datetime}|{pu_location_id}|{do_location_id}|{int(duration_minutes)}|{distance}|{speed}")
