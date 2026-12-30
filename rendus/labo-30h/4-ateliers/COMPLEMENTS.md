# Dix ateliers supplémentaires

Depuis 4-ateliers, Python 3.12 et Git suffisent ; aucun compte ni réseau. Chaque atelier crée un dossier jetable distinct dans lequel agir. Exemples financiers fictifs. L'objectif est de taper soi-même, les scripts de correction servent uniquement au rejeu et ne doivent pas être lus avant une tentative.

- Départ : `python3 atelier.py preparer N chemin-neuf`.
- Contrôle : `python3 atelier.py verifier N chemin-neuf` (rc=1 avant correction).
- Réinitialisation explicite : `python3 atelier.py reset N chemin-neuf` efface et recrée **uniquement ce dossier de labo marqué** ; ne pas utiliser sur un dossier de travail à conserver.
- Test de bout en bout : `python3 atelier.py test N` exécute deux refus, deux resets et deux corrections dans un dossier temporaire.
- Les empreintes de reset portent sur les fichiers utiles, références Git, état du dépôt et reflog (pas les métadonnées physiques de l'index/cache).
- `faux` et `corriger` servent aux contrôles automatisés, ne les utiliser qu'après avoir essayé soi-même ; la correction détaillée reste séparée.

| N | Atelier |
|---|---|
| 1 | [Premier dépôt propre](04-premier-depot/EXERCICE.md) |
| 2 | [Restore, revert, reset](05-annuler/EXERCICE.md) |
| 3 | [Reflog](06-reflog/EXERCICE.md) |
| 4 | [Bisect](07-bisect/EXERCICE.md) |
| 5 | [Faux secret déjà commité](08-faux-secret/EXERCICE.md) |
| 6 | [Cinq erreurs Python](09-erreurs/EXERCICE.md) |
| 7 | [Classe, fonctions, tests](10-classe/EXERCICE.md) |
| 8 | [Pdb et boucle](11-pdb/EXERCICE.md) |
| 9 | [Nettoyage CSV](12-csv/EXERCICE.md) |
| 10 | [Exposition SQL par devise](13-sql-devises/EXERCICE.md) |
