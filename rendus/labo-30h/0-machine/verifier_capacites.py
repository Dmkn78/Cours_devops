"""Contrôle structurel du rapport, pas un nouveau test matériel."""
from pathlib import Path
import sys

ATTENDUES = ("Système", "Processeur", "Mémoire", "Disque", "Python", "Node",
             "Git", "ffmpeg", "CLI github.com", "CLI pypi.org", "CLI registry.npmjs.org",
             "CLI obsidian.md", "Chrome cloud : géométrie", "Chrome cloud : zoom",
             "Chrome cloud : capture", "Chrome cloud : défilement mesurable",
             "Chromium système", "Chromium headless : fichier local",
             "Chromium headless : localhost", "Écran virtuel", "Fichiers entre sessions",
             "Outils entre sessions", "Processus entre sessions", "Obsidian natif", "YAML Python")

def verifier(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 4 and cells[1] in ("oui", "non"):
                rows[cells[0]] = cells
    erreurs = [nom for nom in ATTENDUES if nom not in rows or not all(rows[nom])]
    if erreurs:
        print("ÉCHEC : lignes absentes ou incomplètes : " + ", ".join(erreurs))
        return 1
    print(f"OK : {len(ATTENDUES)} capacités documentées, commande et résultat présents.")
    return 0

if __name__ == "__main__":
    sys.exit(verifier(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("CAPACITES.md")))
