# Correction

curl sans -f a pu transférer une réponse et retourne 0 même si HTTP vaut 404. curl -fsS --max-time 3 http://127.0.0.1:PORT/absent retourne rc=22. La route /prix retourne 200 et {"prix":98}. Une connexion refusée est encore un autre diagnostic, avant toute réponse HTTP. Exécuter uniquement sur le port du serveur fictif.
