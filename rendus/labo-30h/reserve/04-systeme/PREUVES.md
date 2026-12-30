# Preuves réelles — 30/12/2026

Commande : python3 verifier_systeme.py

```text
=== Atelier 1: linux ===
Départ (mauvais chemin) : rc=2, No such file or directory
Faux : grep contient EURUSD, pas seulement la devise EUR
Solution : awk filtre la colonne devise, 2 lignes exactes
OK : départ/erreur crédible/correction observés ; ressources nettoyées
=== Atelier 2: droits ===
Départ : cat refusé (Permission denied), rc=1
Faux : 777 lit le fichier mais donne trop de permissions
Solution : lecture propriétaire seule (400), contenu correct
OK : départ/erreur crédible/correction observés ; ressources nettoyées
=== Atelier 3: processus ===
Départ : processus sleep local actif et identifié
Faux : kill -0 rc=0 mais processus encore actif (sonde)
Solution : seul PID du fils arrêté, wait rc=-15
OK : départ/erreur crédible/correction observés ; ressources nettoyées
=== Atelier 4: reseau ===
Départ : connexion refusée sur un port sans listener
Faux : second bind refusé, errno 98
Solution : bon port localhost, TCP reçu prix=98
OK : départ/erreur crédible/correction observés ; ressources nettoyées
=== Atelier 5: http ===
Départ : curl -f sur route absente rc=22 (404)
Faux : curl sans -f rc=0 malgré HTTP 404
Solution : HTTP 200, JSON prix=98
OK : départ/erreur crédible/correction observés ; ressources nettoyées
=== Atelier 6: api ===
Départ : HTTP 200 mais mauvaise valeur signée +200
Faux : clé qty au lieu de quantite, vrai HTTP 422
Solution : trois positions signées HTTP 200 et contrat invalide HTTP 422
OK : départ/erreur crédible/correction observés ; ressources nettoyées
rc=0
```

Les serveurs ne lient que 127.0.0.1 ; toutes les ressources de test sont nettoyées. Les messages récapitulatifs ci-dessus sont émis uniquement après vérification des codes retour et du comportement.
