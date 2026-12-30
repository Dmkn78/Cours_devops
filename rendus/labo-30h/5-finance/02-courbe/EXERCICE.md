# Courbe de taux : ne pas confondre maturité et date de chaque flux (20 min)

Les cotations sont fictives, prix pleins aujourd'hui, coupons annuels, nominal 100, premier coupon à 1 an. Aucune convention de calendrier ni de day count complexe.

| Maturité | Coupon annuel | Prix plein |
|---|---:|---:|
| 1 an | 0 | 98,00 |
| 2 ans | 5 | 99,40 |
| 3 ans | 4 | 96,96 |

1. Trace les flux sur trois échéances. Quelle équation donne directement un premier facteur D(1) ? Qu'est-ce qui est déjà connu quand tu passes au deuxième titre ?
2. Lance `python3 depart.py` puis `python3 verifier.py depart.py`. Le starter suppose à tort que tous les coupons sont versés à maturité. Explique pourquoi il revient à multiplier chaque flux par le mauvais facteur.
3. Copie `depart.py` en `mon_essai.py`. Corrige une seule ligne du bootstrap et rejoue les tests. Vérifie que le prix de chaque instrument est reconstitué.
4. Si tu as besoin d'une échéance à 1,5 an, explique ce qu'il faut supposer au-delà des données. Dans le code, la convention est une interpolation linéaire de log D, pas une information déduite des cotations.

## Transfert autonome

Une obligation zéro-coupon paie 100 dans deux ans et vaut 90 aujourd'hui. Une autre paie 5 dans un an et 105 dans deux ans. Un collègue dit pouvoir en donner le prix unique. Est-ce que la donnée suffit ? Justifie. N'ouvre pas le corrigé avant d'avoir écrit ta première tentative.
