# Correction

kill -0 sonde l'existence et la permission d'envoyer un signal, sans envoyer de signal effectif. Après avoir vérifié que pid est le fils sleep que tu viens de lancer, utilise kill "$pid" (SIGTERM par défaut), puis wait "$pid" et ps -p "$pid". L'attente peut renvoyer un code non nul à cause du signal. Le processus doit disparaître ; ne pas tuer d'autres processus.
