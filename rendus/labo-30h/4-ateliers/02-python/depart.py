import csv
from pathlib import Path

def valeur_portefeuille(chemin):
    total = 0
    with open(chemin, newline="", encoding="utf-8") as fichier:
        for ligne in csv.DictReader(fichier):
            total += ligne["quantite"] * ligne["prix"]
    return total

if __name__ == "__main__":
    print(valeur_portefeuille(Path(__file__).with_name("cours.csv")))
