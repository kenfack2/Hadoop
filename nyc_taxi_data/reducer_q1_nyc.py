#!/usr/bin/env python3
import sys

current_zone = None
total_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split('|')
    if len(parts) < 3:
        continue
    
    zone = parts[2]  # PULocationID
    
    if current_zone == zone:
        total_count += 1
    else:
        if current_zone is not None:
            print(f'{current_zone}\t{total_count}')
        current_zone = zone
        total_count = 1

if current_zone is not None:
    print(f'{current_zone}\t{total_count}')
