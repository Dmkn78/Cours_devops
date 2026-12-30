# Preuves réelles — 30/12/2026

```text
1 an(s) ; swap 2.00 % ; D=0.980392157 ; PV=+4.163336342344e-17
2 an(s) ; swap 2.50 % ; D=0.951697752 ; PV=-8.326672684689e-17
3 an(s) ; swap 2.80 % ; D=0.920137629 ; PV=-2.775557561563e-17
4 an(s) ; swap 3.00 % ; D=0.887799198 ; PV=-2.775557561563e-17
ÉCHEC : D(2) attendu 0.951698, obtenu 0.951814396
faux rc=1
OK : 4 facteurs à 6 décimales, 4 swaps PV nulle, autre courbe et refus
solution rc=0
```

Le starter traite les taux swap comme des taux zéro ; il est refusé. Les nombres demandés tombent par récurrence sans correction manuelle, les PV sont au niveau de l'arrondi machine en nominal unitaire.
