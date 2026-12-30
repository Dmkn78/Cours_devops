# Trouver une boucle fausse d'un cran avec pdb (15–20 min)

`python3 atelier.py preparer 8 essai8`. Dans essai8, travail.py représente un PNL quotidien cumulé. La liste [4,-2,7] doit donner 9. Lance le programme puis ouvre le débogueur Python `python3 -m pdb travail.py`.
1. Place un point d'arrêt à la ligne du calcul du total dans la boucle (ligne 4).
2. Continue, affiche i, values et len(values). Continue au prochain arrêt, affiche i ; puis continue. Quels indices ont effectivement été visités ? Quelle valeur manque ?
3. Quitte pdb, répare la borne sans coder en dur les trois jours, et vérifie depuis 4-ateliers `python3 atelier.py verifier 8 essai8`.
4. Prédis le résultat pour une liste vide et un seul jour avant de relancer.
