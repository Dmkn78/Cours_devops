# Une classe, une fonction d'agrégation et des tests en trois fichiers (20 min)

`python3 atelier.py preparer 7 essai7`. Les fichiers sont instrument.py (Position), pricing.py (exposition) et test_pricing.py (contrat).
- Position détermine sa valeur signée en centimes : quantité × prix_centimes.
- La fonction exposition agrège ces valeurs par devise ; une liste vide donne un dictionnaire vide.

Lance `python3 -m unittest -v test_pricing.py` dans essai7. La position courte révèle un défaut. Prédis pourquoi une quantité absolue est incorrecte dans ce contrat, puis répare sans déplacer la logique hors de la classe. Exécute à nouveau les tests ; contrôle par `python3 atelier.py verifier 7 essai7` depuis 4-ateliers. Il y a un test externe supplémentaire, ne modifie pas les attentes pour faire passer le mauvais code.
