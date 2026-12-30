# CSV : trous, doublons et transactions distinctes (20–25 min)

`python3 atelier.py preparer 9 essai9`. Fichier trades.csv : identifiant de transaction, instrument, quantité et prix. Ton objectif n'est pas de simplement réduire le nombre de lignes.

Contrat : retourner un couple (transactions valides, numéros de lignes rejetées, en comptant l'en-tête comme ligne 1). Chaque transaction valide est [id, instrument, quantité entière signée, prix sous forme de chaîne Decimal normalisée]. Rejeter une ligne si un champ requis est vide ou invalide, si le prix n'est pas fini ou est négatif. Garder la première occurrence valide d'un id, ignorer une répétition identique, signaler un doublon contradictoire. Deux transactions différentes sur A ne sont pas un doublon.

Observe les lignes, prédis celles à garder, modifie travail.py et lance `python3 atelier.py verifier 9 essai9`. Explique pourquoi dédupliquer par instrument pourrait effacer une position courte réelle.
