# Risque spot non linéaire du call

[Tableau des 41 chocs entiers de −20 à +20 (CSV)](chocs.csv) · [Graphique](chocs.png)

1. Avec S=100, K=100, r=5 %, sigma=20 % et T=1, on ne change que S et on compare le prix exact Black–Scholes au développement de Taylor autour du spot initial.
2. Pour un choc de −20, la variation exacte est −8,5912, contre −12,7366 avec delta seul ; l'ajout du demi-gamma fois le carré du choc la ramène à −8,9842.
3. Pour un choc de +20, l'exact est +15,7185, delta donne +12,7366 et delta-gamma +16,4890 : la convexité améliore le modèle mais la courbure n'est pas constante.
4. Sur les 41 points, l'erreur absolue maximale tombe de 4,1454 (delta seul) à 0,7706 (delta-gamma), et au choc zéro les trois variations valent zéro.
5. Le gain est propre à ce scénario et à des chocs de spot à temps, taux et volatilité constants, donc il ne remplace ni le repricing complet ni les risques de vega et de theta.
