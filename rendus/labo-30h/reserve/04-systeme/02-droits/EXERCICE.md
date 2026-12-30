# Droits : autoriser une lecture sans ouvrir à tout le monde (15 min)

Sur Linux en utilisateur non-root, crée un fichier de rapport fictif dans un dossier neuf.
```bash
d=$(mktemp -d)
cd "$d"
printf 'position fictive\n' > rapport.txt
chmod 000 rapport.txt
ls -l rapport.txt
cat rapport.txt
```
Prédis pourquoi le propriétaire peut voir le fichier mais ne peut pas lire son contenu. Rétablis **seulement** la lecture pour le propriétaire, pas les droits pour les autres utilisateurs ni l'écriture. Observe ls -l et cat. Pourquoi chmod 777 ne répondrait-il pas au contrat ?
