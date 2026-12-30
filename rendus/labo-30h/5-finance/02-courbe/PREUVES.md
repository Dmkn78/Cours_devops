# Exécution réelle — 30 décembre 2026

Python 3.12.16 ; cotations synthétiques ; aucun accès marché.

```text
1 an(s) : D=0.980000 ; zéro continu=2.0203 %
2 an(s) : D=0.903636 ; zéro continu=5.0664 %
3 an(s) : D=0.865714 ; zéro continu=4.8067 %
ÉCHEC : AssertionError attendu 0.9, obtenu 0.9036363636363637
faux rc=1
1 an(s) : D=0.980000 ; zéro continu=2.0203 %
2 an(s) : D=0.900000 ; zéro continu=5.2680 %
3 an(s) : D=0.860000 ; zéro continu=5.0274 %
D(1,5)=0.939149 (convention log-linéaire)
OK : 3 repricings, autre courbe, interpolation, taux, 6 refus et contre-exemple
corrigé rc=0
```

Commandes : `python3 verifier.py depart.py` puis `python3 verifier.py solution.py`. La valeur des deux courbes du contre-exemple est contrôlée par le même test ; aucune donnée réelle. Le jeu pédagogique suppose des échéances entières, nominal 100, coupons constants, prix pleins et calendrier annuel. Il n'est pas une courbe de marché multi-instruments ni une chaîne de pricing de production.
