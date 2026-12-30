# Correction

À l'échéance n, la condition par est 1−D(n)=s_n Σ_{i=1..n}D(i), donc D(n)=(1−s_n Σ_{i=1..n−1}D(i))/(1+s_n). Le taux swap par est une moyenne pondérée de flux actualisés, pas le taux zéro à sa maturité.

Les quatre facteurs obtenus, dans l'ordre : 0,980392 ; 0,951698 ; 0,920138 ; 0,887799. Les PV fixe-flottant sont nulles aux erreurs d'arrondi près (ici le code signe flottant moins fixe). Il s'agit d'une construction mono-courbe simple ; pas de dates ouvrées, day count réel, multi-courbe OIS, collatéral ni calibration de marché.
