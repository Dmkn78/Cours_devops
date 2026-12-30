# HTTP : curl a réussi à recevoir une erreur (15–20 min)

Dans 04-systeme, lance python3 services.py http. Relève le port et remplace PORT dans la commande :
```bash
curl -sS -w '\n%{http_code}\n' http://127.0.0.1:PORT/absent
echo $?
```
Observe le statut HTTP et le code retour shell. Le serveur a-t-il été contacté ? L'action métier a-t-elle abouti ? Modifie la commande pour qu'un statut HTTP d'erreur soit signalé au shell, puis appelle la route prix. Arrête le serveur avec Ctrl+C.
