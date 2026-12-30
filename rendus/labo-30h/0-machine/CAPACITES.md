# Capacités observées — 30 décembre 2026

Les commandes sont exécutées sur la machine cloud, pas sur un ordinateur personnel. « Non » signifie que le test indiqué n'a pas réussi ici ; ce n'est pas une impossibilité universelle.

| Capacité | Oui / non | Commande lancée | Résultat observé |
|---|---|---|---|
| Système | oui | `grep PRETTY_NAME /etc/os-release ; uname -sm` | Debian GNU/Linux 13 (trixie), Linux x86_64 |
| Processeur | oui | `lscpu ; nproc ; grep -m1 '^model name' /proc/cpuinfo` | lscpu échoue : fichier /sys/devices/system/cpu/possible absent ; nproc = 9 ; Intel Xeon Platinum 8370C 2.80 GHz dans cpuinfo |
| Mémoire | oui | `free -h` | 9,7 GiB total, 9,2 GiB disponible, pas de swap |
| Disque | oui | `df -h .` | 20 G, 18 G disponibles |
| Python | oui | `python3.12 --version` | Python 3.12.16 |
| Node | oui | `node --version` | v24.24.0 |
| Git | oui | `git --version` | git version 2.56.1 |
| ffmpeg | oui | `ffmpeg -version` | 7.1.6-0+deb13u1 |
| CLI github.com | oui | `curl -sSIL --max-time 12 https://github.com` | HTTP 200, retour 0 |
| CLI pypi.org | oui | `curl -sSIL --max-time 12 https://pypi.org` | HTTP 200, retour 0 |
| CLI registry.npmjs.org | oui | `curl -sSIL --max-time 12 https://registry.npmjs.org` | HTTP 200, retour 0 |
| CLI obsidian.md | oui | `curl -sSIL --max-time 12 https://obsidian.md` | HTTP 200, retour 0 |
| Chrome cloud : géométrie | oui | lecture DOM de innerWidth/innerHeight/devicePixelRatio sur https://obsidian.md/help/cli | 1363 × 936 CSS px, DPR 1, visualViewport.scale 1 ; taille modifiable non établie |
| Chrome cloud : zoom | non | raccourci Ctrl+Plus puis Ctrl+0 et lecture DOM | largeur, hauteur, DPR et scale inchangés ; réglage du zoom non démontré |
| Chrome cloud : capture | oui | capture du vrai onglet, `file cloud.jpg` | JPEG 1363 × 936, 141752 octets ; les dimensions peuvent varier entre sessions, les mesurer avant chaque leçon |
| Chrome cloud : défilement mesurable | oui | scroll([720,720], down, 0.2 page), lecture scrollTop du conteneur | 0 → 187 px ; 0.2 × 936 = 187.2, arrondi réel. Le scroll est exprimé en fraction de page et non en pixels arbitraires ; mesurer l'écart réel. |
| Chromium système | non | `chromium --version` | `exec: /usr/lib/chromium/chromium: not found` |
| Chromium headless : fichier local | oui | binaire chromium-headless-shell 156.0.8078.159, `--dump-dom file://…/index.html` | retour 0, titre témoin LABO-LOCAL-OK visible dans le DOM |
| Chromium headless : localhost | oui | `python3.12 -m http.server 18743 --bind 127.0.0.1` puis curl et headless `--dump-dom http://127.0.0.1:18743/` | curl retour 0, rendu DOM retour 0, LABO-LOCAL-OK ; serveur arrêté après test |
| Écran virtuel | non | `command -v Xvfb` ; binaire Debian extrait `Xvfb :77 -screen 0 1600x900x24 -nolisten tcp` | absent du PATH, binaire extrait présent et lié ; retour 1, « Cannot establish any listening sockets - Make sure an X server isn't already running ». Pas de DISPLAY. Ne pas chercher à contourner la restriction des sockets. |
| Fichiers entre sessions | oui | `sha256sum` du marqueur créé le 29 décembre et enregistré dans le journal d'alors | empreinte identique le 30 déc. : 271bf10359ca9cd9df78a967c0e3a50e9afb25dee940d4ccdc9803e7673139c2. Nouveau marqueur identique entre deux shells. Ne garantit pas une réinitialisation de la VM. |
| Outils entre sessions | oui | `chromium-headless-shell --version` (binaire extrait le 29 déc.) | 156.0.8078.159, fonctionnel après la reconnexion du 30 déc. ; réinstallation inutile |
| Processus entre sessions | non | démarrer une boucle locale de heartbeat avec nohup, puis `ps -p PID` dans une nouvelle commande | sh vivant au départ, absent après la fin du shell exécutant la commande ; heartbeat figé au 30 déc. 16:06:40 UTC. Persistance d'un programme d'une session à l'autre non démontrée ; ne pas compter dessus. |
| Obsidian natif | non | `command -v obsidian` | absent ; écran Xvfb non fonctionnel, application non testée |
| YAML Python | oui | `python3.12 -c "import yaml;print(yaml.__version__)"` | PyYAML 6.0.3 déjà disponible |

## Conséquences pratiques

- Navigateur cloud pour les vrais sites ; headless Chromium local pour HTML et serveur de boucle locale. Ces deux tests locaux portent sur des contenus synthétiques de confiance, pas sur un site externe ; aucun certificat désactivé.
- Obsidian desktop et commandes CLI non vérifiés dans l'application. La documentation officielle indique que la CLI requiert l'application ouverte et l'installateur 1.12. Voir SOURCES.
- La persistance des fichiers et des outils est observée, pas celle des tâches en cours. Les commits et les checkpoints sont nécessaires.
- Ce diagnostic est valable pour cette machine, à cette date. Il ne prouve pas qu'un environnement Linux différent aura les mêmes permissions.
