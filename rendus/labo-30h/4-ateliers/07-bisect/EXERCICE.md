# Bisect : retrouver le premier faux calcul parmi 20 commits (20–25 min)

`python3 atelier.py preparer 4 essai4`. Dans essai4/repo, 20 versions d'un mini-pricer fictif sont présentes, avec deux tags : bon, mauvais. Le test prix attendu 98 est présent à chaque version. Tu dois retrouver le premier commit erroné, pas simplement le dernier.

1. Lance le test aux deux bornes ; prédis l'intérêt d'une recherche dichotomique si le défaut persiste après son introduction.
2. Exécute une recherche bisect et relève le SHA exact du premier mauvais commit. Les étapes peuvent produire des erreurs de test, elles servent au diagnostic.
3. Transcris le SHA dans essai4/reponse.txt, puis quitte bisect en restaurant la branche main jetable.
4. `python3 atelier.py verifier 4 essai4`. Explique quelle hypothèse sur l'histoire rend cette recherche fiable.
