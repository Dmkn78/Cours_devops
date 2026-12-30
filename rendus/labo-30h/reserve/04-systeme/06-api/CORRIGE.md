# Correction

Le champ quantite est obligatoire : qty seul donne HTTP 422. Le JSON correct atteint la fonction de traitement. Dans exposure, utiliser p.quantite * p.prix_centimes plutôt que abs(p.quantite) : conserver le signe, contrat net. Un test de statut HTTP seul ne valide pas la valeur métier. Le code solution.py contient la version de référence. Rien n'est déployé publiquement.
