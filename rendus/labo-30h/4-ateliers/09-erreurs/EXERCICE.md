# Cinq messages d'erreur, cinq mécanismes (20–25 min)

`python3 atelier.py preparer 6 essai6`. Le fichier travail.py représente cinq fonctions d'un mini logiciel de finance fictif. Exécute `python3 atelier.py verifier 6 essai6` : cinq erreurs différentes sont exposées. Pour chacune, note d'abord le type d'exception, l'objet en cause et la ligne de code qui l'explique.

Contrats à respecter :
- produit(q,p) : q convertible en entier, p convertible en réel ; produit numérique.
- devise(t) : renseigner la clé devise ; si absente, renvoyer la chaîne INCONNUE, pas une devise inventée.
- prix(s) : traiter une chaîne décimale comme 98.50.
- rendement(a,b) : b/a−1 ; si a=0, résultat indéfini représenté par None.
- dernier(x) : dernier élément, ou None pour liste vide.

Répare une seule fonction à la fois, relance le vérificateur et observe le nombre de diagnostics. Pourquoi attraper toutes les exceptions et retourner zéro ne constitue-t-il pas une correction métier ?
