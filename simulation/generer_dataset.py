import csv, random
from datetime import datetime, timedelta

def generer_dataset(nom_fichier, nb_lignes=1000000):
    with open(nom_fichier, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["ID_Vehicule", "Date_Heure", "ID_Zone_Dep", 
                         "ID_Zone_Arr", "Duree", "Distance", "Vitesse"])
        
        date_debut = datetime(2026, 1, 1)
        for _ in range(nb_lignes):
            dt = date_debut + timedelta(seconds=random.randint(0, 15552000))
            dist = round(random.uniform(1.0, 35.0), 2)
            duree = random.randint(5, 80)
            vitesse = round(dist / (duree / 60), 2) if duree > 0 else 0
            
            writer.writerow([
                f"V-{random.randint(1,1000)}",
                dt.strftime('%Y-%m-%d %H:%M:%S'),
                random.randint(1,50),
                random.randint(1,50),
                duree,
                dist,
                vitesse
            ])

generer_dataset('trafic_transport.csv')
