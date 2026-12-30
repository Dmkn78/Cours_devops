# Retrouver un commit perdu (15 min)

`python3 atelier.py preparer 3 essai3`. Dans essai3/repo, un ancien commit fixe un cours fictif de 98 mais a été perdu de la branche après un reset. La branche main actuelle doit rester intacte.

1. Compare git log et git reflog ; prédis pourquoi leur contenu diffère.
2. Retrouve l'objet commit exact et crée une branche locale recupere pointant vers lui, sans modifier main.
3. Vérifie le contenu de prix.txt à cette référence et lance `python3 atelier.py verifier 3 essai3` depuis 4-ateliers. Recréer un fichier avec la bonne valeur suffit-il pour retrouver le commit ?
