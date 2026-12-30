SELECT p.instrument, p.quantite * c.prix_centimes AS valeur_centimes
FROM positions p
JOIN cours c ON p.instrument = c.instrument
ORDER BY p.instrument;
