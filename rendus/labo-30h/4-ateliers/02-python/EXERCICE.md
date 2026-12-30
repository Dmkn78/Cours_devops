# Python — une valorisation de portefeuille qui refuse de démarrer (15–20 min)

Les cours et positions sont entièrement fictifs. L'objectif est de calculer la somme des **quantités signées × prix unitaires**, en décimales exactes, à partir du CSV. Le cas vide doit donner zéro. Les quantités peuvent être négatives.

1. Calcule le résultat à la main pour les trois lignes. Prédis ce que Python lit comme type lorsqu'il ouvre un CSV.
2. Exécute `python3 depart.py`. Lis la dernière ligne de l'erreur, puis retrouve l'opération qui l'a provoquée.
3. Copie `depart.py` vers `mon_essai.py`. Ajoute au besoin des impressions temporaires pour examiner les types et corrige une seule chose à la fois. Utilise `decimal.Decimal` pour conserver des montants exacts.
4. Exécute `python3 verifier.py mon_essai.py`. Avant de changer autre chose, cherche ce que le test qui échoue t'apprend. Le correcteur teste quatre entrées différentes, pas seulement le CSV fourni.

Ne consulte `solution.py` et le corrigé qu'après une tentative. Transfert : si le fournisseur change l'unité d'un prix (par 100 de nominal), quelle hypothèse supplémentaire dois-tu vérifier avant de multiplier ?
