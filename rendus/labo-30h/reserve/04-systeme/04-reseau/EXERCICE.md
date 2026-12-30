# Réseau : une adresse n'est pas un service prêt (20 min)

Dans 04-systeme, lance python3 verifier_systeme.py 4 pour observer un port local non prêt (refus), un second bind sur un port occupé (refus) puis un vrai échange TCP.

À refaire : dans un terminal, exécute python3 services.py tcp et relève le numéro de port affiché sur 127.0.0.1. Dans un second terminal, appelle python3 04-reseau/client.py NUMERO (substitue le numéro). Prédis le message envoyé et la réponse. Arrête le serveur au Ctrl+C et rejoue le client : que devient le résultat ? Ne sélectionne pas d'autres ports de la machine pour tester des services inconnus.
