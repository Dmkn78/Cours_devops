# Pricer européen : un résultat plausible peut être faux (20 min)

Données synthétiques, sans dividendes. S=100, K=100, T=1 an, r=0,05 par an (capitalisation continue), sigma=0,20 annualisée.

1. Avant le code : écris les payoffs à maturité du call et du put. À volatilité nulle, quel flux est futur et quel terme est déjà aujourd'hui ? Prédis le signe de C−P.
2. Exécute `python3 depart.py`. Le code tourne mais ne suffit pas à valider le prix. Lance `python3 verifier.py depart.py`.
3. Copie `depart.py` en `mon_essai.py`. Isole le calcul qui transporte une valeur future à aujourd'hui. Répare et vérifie ton hypothèse par le test, puis explique le signe de l'exponentielle.
4. Relance le vérificateur : la parité, le repère, les limites et une quadrature indépendante contrôlent des propriétés différentes.

Transfert (sans solution d'abord) : une feuille donne C=12 et P=4 pour S=100, K=100, T=1 et r=5 %. Les deux prix sont positifs. Peuvent-ils être simultanément cohérents avec ce modèle et ces hypothèses ? Explique avant de toucher au code.
