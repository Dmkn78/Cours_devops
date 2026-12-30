# Processus : le signal qui ne tue pas (15 min)

Dans un terminal dédié, crée un processus fictif et conserve son PID.
```bash
sleep 120 &
pid=$!
ps -p "$pid" -o pid,comm
kill -0 "$pid"
ps -p "$pid" -o pid,comm
```
Le code retour de kill -0 est 0, mais le processus est-il arrêté ? Vérifie uniquement ce fils que tu viens de créer, puis arrête-le proprement et vérifie. N'utilise jamais de recherche de PID ou de commande kill indiscriminée. Si les 120 secondes ont expiré, relance un nouveau sleep.
