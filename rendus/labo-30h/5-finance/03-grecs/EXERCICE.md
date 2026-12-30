# Grecs : unités et vérification indépendante (20 min)

Dans Black–Scholes sans dividendes, S=K=100, r=5 %, sigma=20 %, T=1. Calcule delta, gamma et vega pour un mouvement de 1,00 de sigma. Avant de coder, prédis le signe des trois sensibilités et explique pourquoi un passage de 20 % à 21 % vaut 0,01, pas 1,00.

`python3 depart.py` donne un écart sur un grec. Compare sa formule à une approximation par différence finie. Lance `python3 verifier.py depart.py` pour identifier l'écart, puis répare une copie. Le vérificateur contrôle aussi deux paramètres différents, pas seulement la cotation repère.
