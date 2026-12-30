# Exécution réelle — 30 décembre 2026

Python 3.12.16 ; données synthétiques ; aucune bibliothèque externe, aucun modèle payant.

```text
S=K=100, T=1, r=5 %, sigma=20 %
Call : 4.85207462 ; Put : 9.97918425
ÉCHEC : AssertionError attendu 10.450583572185565, obtenu 4.852074616613365
faux rc=1
S=K=100, T=1, r=5 %, sigma=20 %
Call : 10.45058357 ; Put : 5.57352602
OK : repère, 3 quadratures call/put, parité, bornes, limites, volatilité et 5 refus
corrigé rc=0
```

Commandes : `python3 verifier.py depart.py` puis `python3 verifier.py solution.py`. La quadrature de Simpson approxime les payoffs sous une normale standard et contrôle les formules fermées sur trois autres scénarios. Ce n'est pas une validation d'un moteur de production : pas de dividendes, d'options américaines, de surface de volatilité, de calibration ni de protection complète contre les entrées numériquement extrêmes.
