# Faux secret déjà suivi (15–20 min)

`python3 atelier.py preparer 5 essai5`. Aucun vrai secret : config-demo.txt contient un libellé public de simulation. Il a déjà été commité.

1. Garde son fichier local, mais empêche qu'il soit suivi dans les prochains commits.
2. Observe l'index et réalise un commit correctif sans réécrire l'histoire locale.
3. Examine l'ancien commit référencé dans initial.txt ; prédis si le fichier y existe toujours.
4. Vérifie avec `python3 atelier.py verifier 5 essai5`. Explique pourquoi ajouter seulement .gitignore ne suffit pas, et pourquoi la suppression du suivi n'efface pas un ancien commit.
