#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    # Ignorer les en-têtes si présents
    if line.startswith("ID_Vehicule"):
        continue
    print(line)
