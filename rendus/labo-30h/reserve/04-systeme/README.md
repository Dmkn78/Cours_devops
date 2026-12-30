# Six ateliers système de réserve

À faire dans un dossier de travail jetable chez toi, sans toucher de vrais dépôts ou services. Déroulement : prédis, tape, lis la faute, répare, vérifie. Les six exemples sont fictifs ; tous les services réseau écoutent uniquement localhost et sont arrêtés après le test.

| N | Atelier |
|---|---|
| 1 | [Linux : chemins, colonnes et fichiers](01-linux/EXERCICE.md) |
| 2 | [Droits : lecture minimale](02-droits/EXERCICE.md) |
| 3 | [Processus : état et signal](03-processus/EXERCICE.md) |
| 4 | [Réseau TCP : port et écoute](04-reseau/EXERCICE.md) |
| 5 | [HTTP : code retour de curl vs statut](05-http/EXERCICE.md) |
| 6 | [API Python : contrat et logique](06-api/EXERCICE.md) |

Vérification globale automatique : `python3 verifier_systeme.py`. Test individuel : `python3 verifier_systeme.py 4`. Nécessite Linux non-root, outils shell usuels, curl et Python 3.12 ; pour la sixième leçon, FastAPI et Uvicorn (testés ici 0.141.1 et 0.52.1). Installer dans un venv si besoin, ne pas utiliser sudo pour ces ateliers.
