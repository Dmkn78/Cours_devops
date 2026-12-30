SELECT p.instrument, p.quantite * c.prix_centimes AS valeur_centimes
FROM positions p
LEFT JOIN cours c ON p.instrument = c.instrument
 AND c.date_cours = (SELECT MAX(c2.date_cours) FROM cours c2 WHERE c2.instrument = p.instrument)
ORDER BY p.instrument;
