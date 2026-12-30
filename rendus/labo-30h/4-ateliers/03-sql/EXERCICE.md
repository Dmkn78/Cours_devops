# SQL — le portefeuille semble plus gros qu'il ne l'est (15–20 min)

Les cours sont fictifs, en centimes. Tu as des positions uniques par instrument et plusieurs observations de cours par date. Le métier veut **une ligne par position**, valorisée au dernier cours propre à chaque instrument. Le cours absent doit apparaître par une valeur NULL, jamais disparaître ni être remplacé par zéro. Résultats triés par instrument.

1. Avant d'exécuter, compte combien de lignes devrait donner l'extraction. Puis prédis combien en produit chaque instrument après la jointure de départ.
2. Exécute `python3 executer.py depart.sql` ; compare la granularité à ton attente. Quelles positions risquent d'être comptées deux fois ? Laquelle disparaît ?
3. Copie `depart.sql` en `mon_essai.sql`. Corrige seulement la sélection des lignes pertinentes et la conservation des positions sans cours. Indice si nécessaire : MAX(date_cours) par instrument, puis une jointure externe.
4. Exécute `python3 verifier.py mon_essai.sql`. Le test change une date et ajoute une position : la solution ne doit pas dépendre du jeu de données initial.

Transfert : si le fournisseur reporte deux cours pour le même instrument et la même date, quelle clé supplémentaire faut-il avant de calculer la valorisation ? Pourquoi SUM(DISTINCT valeur) peut-il donner une réponse fausse ?
