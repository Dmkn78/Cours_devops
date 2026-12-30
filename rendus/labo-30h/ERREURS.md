# Erreurs et réparations

Aucune erreur du nouveau programme encore testée. Les traces seront ajoutées au moment des essais.

## 30 décembre — machine
- `lscpu` : « failed to determine number of CPUs » (fichier sysfs absent). Réparation du diagnostic : nproc et /proc/cpuinfo. Ne pas déduire zéro CPU.
- `chromium --version` : « exec: /usr/lib/chromium/chromium: not found ». Le lanceur n'est pas le navigateur. Réutilisation du Chromium headless extrait d'un paquet Debian officiel, test local et localhost réussi.
- Xvfb : « Cannot establish any listening sockets - Make sure an X server isn't already running ». Binaire sans dépendance manquante, mais création du listener local/unix échouée. Cause probable : restriction de l'environnement. Aucun contournement ni nouvelle installation. Obsidian desktop non vérifié.
- Le processus de heartbeat lancé via nohup n'existe plus après le shell ; ne pas supposer qu'un serveur reste en cours entre les reprises. Persister les preuves et relancer.
