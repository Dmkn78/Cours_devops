# Après tentative

Sous les hypothèses du pricer du labo :
- delta = N(d1) ;
- gamma = phi(d1)/(S sigma sqrt(T)) ;
- vega = S phi(d1) sqrt(T) par variation de sigma de 1,00.

Pour une hausse de 1 point de volatilité (0,01), l'approximation locale est vega × 0,01. Le starter divise par 100 alors que le contrat demande la sensibilité par unité entière. Les différences centrées utilisent h=0,01 sur S et k=0,00001 sur sigma : delta par deux prix, gamma par trois, vega par deux prix. Ces approximations ont une erreur de discrétisation et d'arrondi ; le test emploie une tolérance explicite.

Contrôles demandés à six décimales : 0,636831 ; 0,018762 ; 37,524035.
