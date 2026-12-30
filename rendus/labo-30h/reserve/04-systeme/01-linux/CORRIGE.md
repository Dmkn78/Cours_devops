# Correction

positions.csv se trouve dans donnees, pas dans le répertoire courant. Grep EUR donne aussi EURUSD. Depuis le répertoire temporaire :
```bash
pwd
find . -name positions.csv
awk -F, '$2=="EUR"' donnees/positions.csv
```
Lignes attendues T1 et T4. Le CSV ici n'a ni guillemets ni virgules dans un champ ; pour un CSV général, choisir un vrai parseur.
