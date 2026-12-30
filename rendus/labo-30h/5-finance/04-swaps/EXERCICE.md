# Bootstrap à partir de swaps annuels (20 min)

Taux swap par fictifs : 1 an 2,00 %, 2 ans 2,50 %, 3 ans 2,80 %, 4 ans 3,00 %. Hypothèses : dates 1,2,3,4, périodes annuelles unitaires, nominal 1, actualisation/projection par la même courbe, pas de spread. Jambe flottante à parité de reset : 1−D(n). Jambe fixe : s_n × somme des D(i).

Calcule D(1) d'abord ; pour le swap 2 ans, quels flux ne sont plus inconnus ? Déduis la relation de récurrence. Exécute depart.py puis verifier.py depart.py. Pourquoi traiter le taux swap comme un taux zéro est-il faux ? Corrige sur une copie et reprice chaque swap d'entrée à zéro, sans modifier les références.
