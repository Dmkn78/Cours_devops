# Linux : chemin d'accès et filtre de colonne (15 min)

Crée un répertoire temporaire, exécute ce bloc dans ton terminal :
```bash
d=$(mktemp -d)
cd "$d"
mkdir donnees
printf 'id,devise,quantite\nT1,EUR,2\nT2,EURUSD,1\nT3,USD,-1\nT4,EUR,3\n' > donnees/positions.csv
grep EUR positions.csv
```
Lis l'erreur, localise le fichier avec pwd/ls/find ; corrige le chemin. Prédis ce que grep EUR renvoie, puis écris un filtre qui ne garde que les lignes dont la colonne devise vaut exactement EUR. Pourquoi une correspondance de texte ne garantit-elle pas un contrat de données ? À la fin, le résidu local est un dossier temporaire, que tu peux garder pour recommencer.
