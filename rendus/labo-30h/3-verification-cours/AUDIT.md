# Audit du cours AudioOps — observation indépendante de la nouvelle exécution

Révision examinée : `86d90aa5eee295caba6eb4b73307a819c8d4bd34` (main, lecture seule). Ce rapport distingue ce que j'ai rejoué, ce que les vidéos affichent, et ce qui reste non démontré. Il ne mesure pas les acquis de l'apprenant.

## 1. État de la preuve

- Pages public observé au chantier 2F ; sommaire de 16 clips et premier média rendu, pas de test de tous les médias distants.
- Clone neuf, installation PyPI et trajet de référence reproduits : 6 tests unitaires (3 + 3), une vraie communication HTTP avec doublures, échec 502 contrôlé ; manifeste identique à sa version suivie.
- Toutes les 16 sources vidéo de `chapitres.json` sont présentes et décodables aux horodatages contrôlés. Les durées déclarées correspondent à FFprobe ; une piste audio est présente dans chacune. Ceci ne prouve ni l'intelligibilité, ni la qualité vocale, ni l'absence de défaut entre échantillons.
- 3 vidéos avec sous-titres VTT déclarés (14–16), les 13 autres sans piste déclarée. Les planches de 174 images ont été inspectées ; les extraits ne sont pas un enregistrement plein bureau.
- Pas de nouveaux poids modèles installés, pas de ré-exécution Kubernetes/Docker. Les résultats filmés ne sont pas nos nouveaux résultats. L'audit antérieur documente une exécution réelle sur CPU et des runs CI.

## 2. Contrôle chapitre par chapitre

| Chapitre | Instant précis : observation de l'écran | Limite / amélioration pédagogique |
|---|---|---|
| 01 Git | 15 s création du dossier, 25–40 s ticket et README, 50–60 s commit local et branche | Bonne distinction contrat/commit. Pas de PR, ticket Jira distant ni revue réelle. Le projet est le lab AudioOps distinct du tutoriel audio. |
| 02 Swagger | 20–25 s démarrage avec refus temporaire, 30 s UI Swagger, 55 s HTTP 200, 68,5 s HTTP 422 (image de contrôle supplémentaire) | Très bonne preuve de contrat ; pause avant 422 et demander de prévoir la clé manquante. Attention à la fiction `backend=fixture`. |
| 03 Init | 5–10 s dossier neuf et arborescence, 20 s architecture, 25 s version Python | Changement vers le second projet, numérotation interne 01 : besoin de signaler la bifurcation. |
| 04 STT | 20 s commande d'installation hors ligne, 35–45 s saisie de stt.py, 50 s compilation | On ne peut pas reprendre le cache de la VM ; la compilation ne prouve pas une transcription. Temps affiché saute suite au montage. |
| 05 Installation | 5 s pip show, 20–25 s installation plus légère, 45 s import FastAPI/Uvicorn OK | Bon diagnostic de dépendances, mais cache local non disponible dans clone ordinaire. Prendre requirements-test.txt du README actuel. |
| 06 LLM | 10–20 s processor.py, 25–30 s code de stub, 35 s py_compile | Distingue réponse HTTP du comportement réel d'un LLM. Pause pour prédire rôle de chaque clé. |
| 07 Client | 5 s URL et POST, 15–20 s WAV de silence, 35 s refus de connexion rc=7 | Excellent point de prédiction : contrat ou disponibilité ? |
| 08 Réseau | 5–20 s encore des refus, 25 s chaîne fixture réussie, 35 s appel texte seul | Montre la différence port prêt / processus démarré ; exercice de changement de port possible. |
| 09 Docker | 15–25 s Dockerfile/.dockerignore, 30 s Docker absent, 40 s commandes « NON EXÉCUTÉES » | Honnête ; pas de conteneur lancé ni exploration réelle d'image. |
| 10 Compose | 5–10 s YAML, 15 s lecture/test des noms, 20–25 s commandes non exécutées | Ne prouve ni DNS ni réseau réel. Le YAML actuel a ensuite évolué. |
| 11 CI | 5–10 s smoke.sh, 15–20 s ancien workflow, 25 s test syntaxique | Pas de CI lancée dans ce clip. Le workflow actuel n'est plus celui affiché. |
| 12 Kubernetes | 5–15 s générateur, 20 s six objets et outils absents, 25–30 s commandes non exécutées | Pas de pod ou service observable en direct ; il faut un cluster isolé autorisé. |
| 13 Panne | 30 s smoke vert, 35 s STT arrêté, 45 s 422, 50 s 200/texte, 60 s arrêt des processus | Meilleur exercice de transfert : arrêt STT n'empêche pas un traitement de texte indépendant. |
| 14 Clone | 15 s vrai clone, 20 s SHA 60b8b95, 65 s installation depuis cache, 80 s Pytest, 100 s fixture et 502 | Très utile ; notre installation PyPI actuelle est une preuve récente distincte. |
| 15 Moteurs | 20 s tailles des deux poids locaux, 55 s backend whisper et alias Qwen, 70 s deux sujets d'action et 502 avec STT prêt | Observation des sorties filmées, pas de nouvelle validation. Vérifier la fidélité sémantique sur plusieurs vocaux, pas seulement les mots. |
| 16 CI | 15 s run rouge, 40 s deux runs comparés, 45–50 s job vert / étapes vertes | Lecture d'états GitHub, non capture du bureau du runner; le pipeline de référence actuel a ensuite acquis un registre par digest. |

## 3. Écarts et priorités

| Priorité | Écart concret | Test de correction |
|---|---|---|
| P0 pédagogique | La leçon 01–02 concerne code/AudioOps ; la 03 bascule vers code/Atelier_audio_precedent/Code_du_tutoriel. Numérotation à l'écran redémarre à 01. | Faire choisir explicitement le parcours et le port, poser un exercice sans vidéo. |
| P0 technique | Le README actuel est reproductible sans IA. Les anciennes commandes en cache et le Dockerfile/YAML de la vidéo ne doivent pas être recopiés tels quels. | Refaire uniquement depuis README et relever le SHA ; l'exercice doit échouer en changeant une attente puis réussir après correction. |
| P1 | 09–12 ne démontrent pas exécution réelle des outils ; le 16 montre des statuts réels, mais pas un parcours de PR ni les commandes du runner. | Capturer une PR publique réelle, une panne rouge puis verte, distinguer statut, journal et exécution. Ne pas déclencher de CI dans main. |
| P1 | 15 prouve au mieux ce que le tournage montre sur un cas, pas la fiabilité des modèles en général. | Corpus fictif, variation des entrées, résultat attendu et limites ; pas d'API payante. |
| P1 audiovisuel | 13/16 clips sans VTT ; plans de saisie compressés et horloge de tournage différente au montage. | Sous-titres + pauses de prédiction + liens au fichier de la révision utilisée. |
| P2 | SonarQube, télémétrie distribuée, gateway, ArgoCD, Terraform restent des thèmes à introduire après les bases, pas des succès attestés. | Pour chacun, un problème précis et une preuve observable plutôt qu'une installation illustrative. |

## 4. Verdict

Commencer par 14 avec le README actuel, puis 02 (contrat), 07–08 (réseau), 13 (diagnostic). Alterner une manipulation et une reconstruction orale. Le trajet local fixture et les erreurs sont prêts pour une pratique de débutant. Pour les deux moteurs, le registre, le cluster et les outils avancés, le cours donne des repères mais le nouveau contrôle local ne certifie pas l'exécution intégrale. Ne pas confondre le score historique 66/100 avec un nouveau score calculé : le présent audit fournit des preuves spécifiques, non une nouvelle note globale.

Sources versionnées : README.md, docs/index.html, docs/chapitres.json, les deux REPRODUIRE.md, tests et workflow de la révision ci-dessus. Voir aussi audit/re-audit-cycle-1.md pour le contexte historique, et REPRODUCTION.md pour les observations exécutées ici.

**Complément de contrôle :** les 16 chapitres ont ensuite été sélectionnés à 1280 et 390 px sur serveur localhost ; métadonnées accessibles, nombre d'éléments et pistes conformes, pas de débordement horizontal ni d'erreur JS observée. Le cas négatif (sommaire à 15 chapitres) est refusé. Ne pas généraliser aux réseaux mobiles ou à une lecture de chaque seconde sur GitHub Pages.

## 5. Patch proposé, non appliqué

`proposition.patch` corrige uniquement la page REPRODUIRE.md du tutoriel : rend les numéros de clips cohérents avec le sommaire public, distingue les deux projets et leurs ports, reprend les dépendances de test du README et ajoute le troisième contrôle healthz oublié. Aucun changement de code ni de main. Le patch est à examiner ; test `git apply --check` sur clone de la révision auditée.

## 6. Dix affirmations techniques confrontées aux documentations officielles

Révision du cours en lecture seule : [86d90aa](https://github.com/Dmkn78/Cours_devops/tree/86d90aa5eee295caba6eb4b73307a819c8d4bd34). Lignes contrôlées dans le clone de la branche dont les fichiers du cours sont identiques à cette révision. Sources officielles consultées le 30/12/2026 ; les affirmations sont reformulées pour limiter la citation. Le verdict porte sur le texte, non sur une preuve d'exécution de l'outil.

| Affirmation | Fichier et ligne | Source officielle | Verdict | Correction ou précision |
|---|---|---|---|---|
| 1. Le commit fixe un état ; une branche permet de modifier le travail sans faire avancer la branche de référence. | [docs/index.html L26](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L26) | [Pro Git, Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell) | juste | Une branche est une référence mobile vers un commit, pas une copie indépendante du contenu. Après un commit sur une autre branche, main n'avance pas sauf opération sur sa référence (fusion, reset, etc.). |
| 2. Envoyer un JSON sans la clé text à cette API retourne 422. | [code/AudioOps/REPRODUIRE.md L16](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/code/AudioOps/REPRODUIRE.md#L16), app.py L10–16 et test_app.py L16–18 | [FastAPI, Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/) | juste | Ici le modèle Pydantic impose text et l'application conserve le traitement normal des erreurs de validation. 422 ne signifie pas toujours exactement « champ absent » ; lire le détail. |
| 3. On peut servir les fichiers pédagogiques sur 127.0.0.1:8080 avec http.server et --directory docs. | [README.md L25](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/README.md#L25) | [Python 3.12, http.server](https://docs.python.org/3.12/library/http.server.html) | juste | Ce serveur est pratique pour les fichiers statiques en développement seulement ; lier explicitement 127.0.0.1 et ne pas servir de répertoire sensible. |
| 4. Le Dockerfile fabrique l'image, le conteneur en est une instance. | [docs/index.html L29](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L29) | [Docker Learn, What is a container?](https://docs.docker.com/learn/content/what-is-a-container/) | imprécis | Le Dockerfile décrit la recette ; c'est un build qui produit une image, puis docker run crée/démarre un conteneur à partir de celle-ci. Une image ne prouve pas qu'un service fonctionne. |
| 5. Compose permet aux composants de communiquer par leur nom de service sur un réseau. | [docs/index.html L29](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L29) | [Docker Docs, Networking in Compose](https://docs.docker.com/compose/how-tos/networking/) | juste | Sur le réseau partagé par défaut, le nom de service résout vers le conteneur ; une IP peut changer. Le port du service et le port publié sur l'hôte sont distincts. |
| 6. La CI valide chaque changement. | [docs/index.html L29](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L29), .github/workflows/atelier.yml L2–6 | [GitHub Docs, Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) | imprécis | Les tests ne s'exécutent que lorsque le workflow est déclenché. Ici push est limité à main ; pull_request et workflow_dispatch sont aussi déclarés. Un push sur une branche seule ne garantit pas de run. Un statut vert ne prouve que les contrôles effectivement exécutés. |
| 7. La readiness empêche le trafic vers un pod non prêt. | [docs/index.html L30](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L30) | [Kubernetes, Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) | imprécis | Un échec de readiness marque le pod non prêt pour le trafic normal des Services correspondants. Il n'arrête pas le processus et ne bloque pas forcément tous les accès directs ; ne pas confondre avec liveness. |
| 8. Helm génère des manifestes Kubernetes à partir de valeurs. | [docs/index.html L30](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/docs/index.html#L30) | [Helm, Chart Template Guide](https://helm.sh/docs/chart_template_guide/) | juste | Les templates de charts et leurs valeurs produisent des ressources Kubernetes ; le rendu local ne prouve pas l'acceptation ou le bon rollout par un cluster. |
| 9. Après trois appels en erreur 503 puis retour à 200, le compteur 503 reste à trois. | [code/AudioOps/REPRODUIRE.md L55](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/code/AudioOps/REPRODUIRE.md#L55), observability.py L9–18 et L26–33 | [Prometheus, Understanding metric types](https://prometheus.io/docs/tutorials/understanding_metric_types/) | imprécis | C'est vrai si l'on part d'un compteur 503 nul et qu'aucun autre appel 503 n'a lieu dans le même processus. Sinon la hausse est de trois. Un redémarrage remet ici le compteur mémoire à zéro ; un scrape est nécessaire avant d'observer les valeurs. |
| 10. Utiliser le contexte kind-atelier pour accéder aux Services du cluster de l'épisode 8. | [code/Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md L41–44](https://github.com/Dmkn78/Cours_devops/blob/86d90aa5eee295caba6eb4b73307a819c8d4bd34/code/Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md#L41-L44), workflow L56–63 et L96 | [kind, Quick Start / Interacting With Your Cluster](https://kind.sigs.k8s.io/docs/user/quick-start/) | périmé pour le parcours CI actuel | Le nom du cluster dépend de sa création. L'ancien exemple est compatible avec un cluster local nommé atelier ; le workflow de référence utilise audioops-ci / kind-audioops-ci sur un runner éphémère. Vérifier kind get clusters et kubectl config get-contexts avant de cibler le cluster de test réellement présent. Ne pas supposer que le cluster CI existe localement. |

Bilan : 5 justes, 4 imprécises, 1 périmée dans le parcours actuel. Aucun nouveau run Docker/Kubernetes entrepris. La source officielle établit les règles des outils ; les observations de code local vérifient le contexte de l'affirmation, pas l'intégralité des services.
