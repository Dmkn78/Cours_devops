# Sources et versions

- Point de départ : https://github.com/Dmkn78/Cours_devops/commit/86d90aa5eee295caba6eb4b73307a819c8d4bd34 — 30/12/2026, référence de travail. Aucun résultat de test déduit de la présence de fichiers.

- 30/12/2026, mesures directes dans CAPACITES.md ; aucun paquet supplémentaire installé pour ce chantier.
- Chromium headless shell 156.0.8078.159 (paquet Debian 156.0.8078.159-1~deb13u1, licence principale BSD-3-Clause et licences de tiers) : https://packages.debian.org/trixie/chromium-headless-shell ; métadonnées et copyright du paquet local vérifiés.
- Xvfb 2:21.1.16-1.3+deb13u4 (X.Org, licences libres notamment MIT/X11 et composants tiers, voir copyright du paquet) : https://packages.debian.org/trixie/xvfb ; métadonnées Debian locales ; lancement refusé côté sockets.
- Obsidian CLI : https://obsidian.md/help/cli — 30/12/2026, page officielle réellement ouverte ; installateur 1.12, application ouverte, CLI et commandes décrites. Ne prouve pas l'exécution locale.
- JSON Canvas 1.0, https://jsoncanvas.org/spec/1.0/ — 30/12/2026, schéma ouvert des nœuds, positions et arêtes. Validation de structure locale uniquement.
- Obsidian Bases, https://obsidian.md/help/bases/syntax — 30/12/2026, syntaxe YAML, filtres et vues. Pas de preuve d'exécution de requête dans Obsidian.
- Quartz 5.6.0 (MIT), https://quartz.jzhao.xyz/ et https://github.com/jackyzha0/quartz/tree/260c208ebbb402fa1a70fb4122f9cc87ed943498 — 30/12/2026, clone officiel, npm ci et build local vérifiés.
- PyYAML 6.0.3 (MIT), https://pypi.org/project/PyYAML/6.0.3/ — version présente sur la machine, métadonnées locales ; lecture YAML, pas moteur Bases.
- 30/12/2026, PR Requests #6994 et ses onglets publics : https://github.com/psf/requests/pull/6994 ; événements, diff, état checks réellement observés. https://docs.github.com/en/pull-requests/reference/pull-request-merges — méthodes de fusion, documentation officielle ouverte.
- 30/12/2026 — https://github.com/psf/requests/issues/6949 et https://github.com/psf/requests/pull/6960 (événement clôture, commit et diff vus) ; https://github.com/github/docs/blob/main/content/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue.md (documentation officielle, lien et clôture).
- 30/12/2026 — https://github.com/jqlang/jq/tags ; https://github.com/jqlang/jq/releases ; https://github.com/jqlang/jq/releases/tag/jq-1.8.1 — tags, Latest, notes et fichiers réellement observés.
- 30/12/2026 — https://hub.docker.com/_/python, https://hub.docker.com/_/python/tags ; données live tags/tailles/dates relatives et détails des deux digests (voir positions D). La taille est compressée, le site n'est pas une preuve d'exécution de conteneur.
- 30/12/2026 — https://docs.docker.com/engine/network/port-publishing/ (mappages TCP/UDP et mise en garde), https://kubernetes.io/docs/tasks/access-application-cluster/ (choix du type d'accès), https://kubernetes.io/docs/tasks/access-application-cluster/port-forward-access-application-cluster/ (prérequis, commande, résultats attendus, TCP, RBAC). Documentations ouvertes dans le navigateur.
- 30/12/2026 — https://github.com/Dmkn78/Cours_devops/tree/main/docs et https://dmkn78.github.io/Cours_devops/docs/ — contenu source et rendu réellement ouverts. Déploiement source/configuration non déduit du seul affichage.
- Pillow 13.0.0 (version préinstallée, licence MIT-CMU selon les métadonnées locales), https://pypi.org/project/Pillow/13.0.0/ — décodage PNG effectif ajouté au vérificateur de captures. Aucun nouveau paquet installé.
- Chantier 3 : dépôt public Dmkn78/Cours_devops, révision main 86d90aa5eee295caba6eb4b73307a819c8d4bd34, README.md, docs/chapitres.json, vidéos référencées, code/AudioOps, code/Atelier_audio_precedent/Code_du_tutoriel, .github/workflows/atelier.yml, audit/re-audit-cycle-1.md. Test indépendant sur clone neuf ; aucune source externe privée.

## Complément audit — 30/12/2026
Les 10 documentations officielles ouvertes et associées à des affirmations du cours sont référencées dans 3-verification-cours/AUDIT.md, section 6 : Pro Git, FastAPI, Python 3.12, Docker Learn, Compose, GitHub Actions, Kubernetes probes, Helm, Prometheus, kind. Révision du cours 86d90aa5eee295caba6eb4b73307a819c8d4bd34.
- Réserve Git Factory : https://packages.debian.org/trixie/amd64/chromium-headless-shell/download et https://packages.debian.org/trixie/amd64/chromium-common/download — 30/12/2026, empreintes SHA-256 affichées et vérifiées avant extraction locale.
- Réserve 3 : documentation officielle Docker Engine security/rootless/seccomp, gVisor architecture/security/performance et Firecracker KVM/getting-started/design/production-host-setup ; liens dans reserve/03-sandbox/ETUDE.md, consultation 30/12/2026.
