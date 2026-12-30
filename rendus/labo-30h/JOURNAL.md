# Journal d’exécution

- 30/12/2026 : initialisation. Point de départ main : `86d90aa5eee295caba6eb4b73307a819c8d4bd34`. Branche distincte, aucun autre fichier modifié. Les résultats restent à établir.

- 30/12/2026, 17 h 06–09 Paris — chantier 0. Ressources et versions mesurées, quatre HTTP 200. Chromium système absent malgré le launcher, binaire headless existant réutilisé ; DOM réel local et HTTP OK (retours 0). Xvfb a échoué avec les sockets locaux (retour 1). Fichiers et outil du précédent jour présents, processus heartbeat absent après fin de commande. Native cloud : 1363 × 936, zoom non démontré, défilement 187 px. Aucun changement de site, aucun login. 
- Contrôle négatif du rapport (ligne Python volontairement supprimée) : `python3.12 0-machine/verifier_capacites.py <copie incomplète>` → ÉCHEC : lignes absentes ou incomplètes : Python, rc=1.
- Contrôle positif : `python3.12 0-machine/verifier_capacites.py` → OK : 25 capacités documentées, commande et résultat présents., rc=0. C'est un contrôle de complétude, pas une réexécution des ressources matérielles.
- Reprise programmée quotidiennement sur plusieurs créneaux, jusqu'au 10 janvier inclus, à arrêter plus tôt si le programme est achevé.
- 30/12, 17 h 11 — chantier 1A. Documentation CLI, JSON Canvas 1.0, Bases YAML et Quartz 5 lues. Hypothèse Quartz : Node 24 et npm compatibles avec prérequis, build statique local depuis source officielle avec cache npm isolé.
- Quartz clone officiel SHA 260c208ebbb402fa1a70fb4122f9cc87ed943498 (5.6.0), npm ci 352 paquets en 2 min, rc=0. /usr/bin/time absent : premier appel build n'a pas démarré (127). Hypothèse suivante : utiliser time intégré à bash. Configuration de test distincte, analytics désactivées, sortie locale hors des fichiers à publier.
- Quartz build hors ligne : rc=0, 130 fichiers Markdown, 527 fichiers générés, 40,49 s réelles. AVERTISSEMENT : pas de dates Git pour les notes hors dépôt. La sortie ne sera pas publiée.

- verifier_coffre.py : rc=1

```text
Accueil.md : lien cassé ou ambigu [[inexistante]]
ÉCHEC : 1 erreur(s)
```

- verifier_coffre.py : rc=0

```text
OK : liens, propriétés, sources, longueur, Canvas et Bases (structure seulement).
```

- revision_du_jour.py : rc=1

```text
Traceback (most recent call last):
    main()
    jour=date.today(); etat=charger(args.etat,ids,jour); ds=dues(etat,ids,jour)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: boîte invalide : Q01
```

- revision_du_jour.py : rc=0

```text
1 dues ; au plus 10 aujourd’hui ; 0 reportées.

# Q01 — Dépôt Git

Réponds sans ouvrir la correction. Après git init puis modification de pricer.py, peux-tu retrouver une ancienne version ?
Réponds à voix haute ou sur papier ; Entrée pour révéler. Réponse (à ouvrir après avoir répondu)
> Non. Il faut d’abord enregistrer une version par un commit.
Correct sans aide ? [o/n] 
```

- nouvelle_erreur.py : rc=1

```text
Ne saisis ni donnée personnelle ni secret destiné à un dépôt public.
Titre : Commande et message exact : Cause : Réparation : Traceback (most recent call last):
    main()
    print(creer(args.coffre,*vals).name)
          ^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: Titre ambigu, utiliser des lettres, chiffres et espaces.
```

- nouvelle_erreur.py : rc=0

```text
Ne saisis ni donnée personnelle ni secret destiné à un dépôt public.
Titre : Commande et message exact : Cause : Réparation : Erreur-Prix absent.md
```
- 30/12, 17 h 18–20 — 40 notions/60 questions/23 erreurs dont 18 reproduites. `python3.12 -m unittest discover -s 1-obsidian/outils -p 'test_*.py' -v` : 6 tests OK (0,466 s). Quartz sur localhost, screenshot PNG 1280 × 900 ouvert : fraction, tableau et Mermaid lisibles ; rc=0. Aucun rendu natif .base/.canvas.
- Simulation 60 j : tirages déterministes sept oui et trois non mélangés par bloc de dix réponses, 501 réponses traitées ; 32 jours dépassent dix dues, retard maximal 50 au premier jour, nul au jour 60. Les questions non traitées restent dues.
- Essais Python : 200/2000/10000 notes, 0,214/1,856/9,886 s, rc=0. Renommage conteneur : 7 liens cassés + 1 orpheline, restauration rc=0. Accent, apostrophe, espace et alias rc=0 ; dièse rc=1. Conflits Git Markdown/Canvas reproduits et résolus localement, rc=0 après fusion ; JSON relisible.

- verifier_population.py : rc=1, Notions : {'tests': 8, 'python': 7, 'docker': 7, 'git': 10, 'kubernetes': 7} ; attendu {'git': 10, 'docker': 8, 'tests': 8, 'kubernetes': 7, 'python': 7}
- verifier_population.py : rc=0, OK : 40 notions, 60 questions, 23 erreurs, 16 blocs, 3 bases
- Quartz standard : 200 + index, rc=0, 38,83 s ; 2000 + index, rc=0, 133,04 s ; 10000 + index, rc=124 à 181,80 s (limite 180 s), analyse 24 s puis émission interrompue (15617 fichiers produits, incomplets). Hypothèse du deuxième essai : la création systématique des images de partage social rallonge l'émission ; désactiver uniquement le plugin officiel og-image sur une copie de configuration, tester 10000 avec plafond 240 s. Ce sera un autre réglage, pas un temps du build standard.
- 30/12, 17 h 29 — 10000 + index sans og-image : rc=124, 243,12 s, 20 153 fichiers émis mais arrêt avant confirmation de fin ; configuration d'origine restaurée. Deux tentatives de très grand build, pas de résultat complet. Limite consignée, pas de troisième essai inutile.
- Point de contrôle Obsidian 1A–1C publié : f9077ff4b84149cda44e3f11a2ab102630dcfa87, arbre vérifié octet par octet pour le dossier du labo, 154 fichiers / 167 809 octets au point intermédiaire. main inchangé.
- Chantier 1 : critère de fin rempli (coffre réel, cas abîmé refusé, verdict). Le rendu Obsidian natif et la reconstruction Quartz de 10000 notes restent non validés. Durée de travail : environ 19 minutes depuis 17 h 10, dont mesures de build.
- 30/12, 17 h 31–34 — A : première navigation cloud #6994 a dépassé le délai de l'outil ; état suivant URL exacte, HTTP 200, page entièrement affichée, pas de captcha/certificat/limite. Aucun rechargement. Capture initiale et défilement 564 CSS px ; onglets Commits, Checks, Files changed uniquement en navigation. Commits d'abord placeholders, seconde observation chargée photographiée. Checks 0 et « Workflow runs completed with no jobs » ; aucune prétention de CI verte. Cinq JPEG d'origine, tous visualisés, convertis en PNG recadrés à 1300×894 pour exclure pointeur (aucune mise à l'échelle). Rectangles des captures 01, 02 et 05 contrôlés, alignement des phrases resserré après inspection.
- verifier_captures.py A : rc=1, 01-conversation.png rectangle hors image : titre
- verifier_captures.py A : rc=0, OK : 5–9 PNG, dimensions, rectangles, défilements et pièces attendues.
- 30/12 — A publié e26cf77372d96e45e60a21f695d2bbe28d39116f, branche vérifiée, 169 fichiers / 3 097 782 octets, main intact.
- B : issue #6949 Closed, diagnostic/reproduction affichés ; premier essai 02 incluait un identifiant de trace, remplacé par capture à y=384 avant cet identifiant. Saut volontaire End à y=2636 pour ne pas publier la partie diagnostic. Événement de clôture d568f47 et référence #6960 ; PR #6960 Merged, diff Quickstart. 5 PNG, aucune connexion, aucun bouton d'action. Les requêtes POST du rapport n'ont pas été exécutées.
- B : la première capture 01 avait un panneau Development en chargement différé ; retour à la page, attente de la référence visible, Home et seconde observation à scrollY=0. Capture 01 remplacée par la version entièrement chargée. Les 5 PNG finaux ont été inspectés.
- B : `python3.12 2-captures/verifier_captures.py 2-captures/b-issue` rc=0 : 5–9 PNG, dimensions, rectangles, défilements et pièces attendues. 3 copies annotées ouvertes ; aucun élément encadré hors de sa zone. La preuve négative commune du vérificateur figure dans A.
- C : tags et liste Releases jq, release 1.8.1, notes puis Assets 29. Captures du navigateur à y=0, 618, 1236, 1853 sur la release ; la première image 04 avait le spinner Assets, remplacée une fois la liste chargée. Six PNG, pas de téléchargement de binaire ni clic d'action. L'API publique indiquait 27 assets ; l'UI inclut deux archives de source.
- B publié 2efe9087c06c33a373d7ada56289973ea1ff7000, branche confirmée, 180 fichiers / 6 655 677 octets.
- C : les six PNG finaux et quatre copies de contrôle ont été ouverts. `python3.12 2-captures/verifier_captures.py 2-captures/c-version` rc=0, 5–9 PNG, dimensions, rectangles, défilements et pièces attendues.
- C publié 8332a673af7957da259c6fcc12758ba41c091019, branche vérifiée, 193 fichiers / 10 605 533 octets.
- D : Docker Hub public, image officielle python, filtres Tags 3.12-slim puis 3.12, exacts tag/architecture. Les transitions client montrent parfois l'ancienne page ; retake après contenu correct (02, 07). Taille linux/amd64 41,3 MB slim vs 393,41 MB standard ; 7 vs 11 jours, 10 vs 13 couches (page de détail). Aucune connexion, aucun téléchargement. Saut à 2471 px pour la carte exacte, non une séquence de lecture intégrale.
- D : huit captures finales inspectées, cinq copies de contrôle (positions superposées) inspectées. `python3.12 2-captures/verifier_captures.py 2-captures/d-docker-hub` rc=0. Pas de taille absolue de disque ni scan exécuté, dates relatives seulement.
- D publié 4cc48f0e455ee20d6e2d21154171dc9893f0d71c, branche contrôlée, 209 fichiers / 15 483 604 octets.
- E : question port hôte vs port du programme en labo. Recherche publique officielle : Docker port publishing et Kubernetes access application cluster. Chemins visibles, Docker trois captures (y=0/618/1133), Kubernetes index, page prérequis, ancre Forward a local port, y=2987/3605/4223/4840. Captures recadrées 1300×850 uniformément pour retirer pointeur et bandeau cookies Docker sans l'accepter ni l'écarter ; aucune manipulation d'un cluster. Les sorties affichées dans la doc ne sont pas nos tests.
- E : neuf PNG et cinq copies de contrôle ouverts. Trois rectangles resserrés/étendus après inspection de la superposition (adresse localhost, note terminal, RBAC). `python3.12 2-captures/verifier_captures.py 2-captures/e-doc` rc=0.
- E publié 4956e10d9cb536cf50084756e1c0f3f7d86cdcf8, branche vérifiée, 226 fichiers / 22 326 473 octets.
- F : docs/ sur main en lecture seule (index.html / chapitres.json visibles), site Pages demandé accessible, titres et sommaire rendus. Défilement y=0/618/1236/1853. Le lecteur 06 initialement noir, seconde observation à même scrollY=1236 après image de la vidéo chargée ; aucun clic Play. Fichier JSON et sommaire 1/16 concordent sur les deux premiers titres. L'audit intégral des 16 vidéos reste au chantier 3, pas déduit de l'image du lecteur.
- Vérificateur renforcé : PNG tronqué à 24 octets, rc=1, 01-conversation.png: PNG illisible (OSError: Truncated File Read)
- a-pull-request : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- b-issue : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- c-version : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- d-docker-hub : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- e-doc : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- f-pages : rc=0, OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.
- 30/12, 18 h 03 — reprise sur le point F. Sept PNG et quatre copies de contrôle ouverts. Test contradictoire du vérificateur sur copie A : PNG réduit à 24 octets, ancien vérificateur rc=0, décodeur Pillow « OSError Truncated File Read ». Réparation par contrôle des blocs et décodage complet, sans toucher les images publiées. Vérifier les PNG réels de A à F après réparation.
- Tentative d'édition du tableau ETAT avec une chaîne non fermée : SyntaxError, aucune modification ; remplacement par ligne, résultat relu. 
- 30/12 — Chantier 3, reprise du clone neuf main 86d90aa5eee295caba6eb4b73307a819c8d4bd34. Installation PyPI réussie ; 3 pytest audio et 3 AudioOps verts (avertissement de dépréciation), fixture HTTP valide puis 502, diff du manifeste rc=0. Pas de modification main ni de run déclenché. `local-real.sh` sans poids : rc=2, poids manquants ; Docker/kind/kubectl/llama-server absents du PATH.
- `auditer_videos.py` : 16 vidéos, 174 images (t=0,5,10…), 21 planches inspectées, durées FFprobe identiques au JSON ; image de contrôle à 68,5 s du clip 02 montre HTTP 422. Plans hors dépôt (chemins locaux visibles). Aucun jugement de qualité audio sans écoute.
- `verifier_audit.py` : données complètes rc=0 ; timestamp retiré dans copie temporaire, rc=1 (échantillonnage incomplet 1).
- `verifier_site.py` : chromium système introuvable (rc=1) ; headless-shell local déjà extrait : 1280px et 390px, 16 chapitres et métadonnées contrôlés, pas d'erreur JS ni overflow. Copie 15 chapitres : AssertionError, rc=1. Les médias distants ne sont pas tous rejoués.
- Audit et reproduction écrits ; verdict : débuter par clone fixture, contrat et pannes, avancer vers les moteurs/cluster sous prérequis. Dernière preuve et limites dans 3-verification-cours ; prochain chantier 4, relire précisément la mission originale. Le message original n'était pas récupérable dans l'historique lors de cette reprise ; aucune nouvelle exigence précise n'a été inventée.
- Complément chantier 3 : versions Git, Python, curl, FFmpeg et dépendances observées ; proposition.patch uniquement dans le dossier du labo, réconcilie numéros de clips et ports, prérequis Pytest et sondes. `git apply --check` sur clone rc=0 ; entrée invalide rc=128 (« No valid patches in input »). Aucun patch appliqué à main ni au clone. Première publication de l'audit a9a5448de805092855e5a2234a590cd83a86d45d, fichiers distants vérifiés.
- Chantier 4 : premier atelier Git local, conflit réel sur un taux de scénario fictif, deux commits concurrents. `preparer.py` crée un dossier neuf seulement, aucun distant. `git merge risque` rc=1, fichier UU avec marqueurs ; vérificateur rc=1 avant fusion, rc=1 conflit, rc=1 fusion au mauvais taux, rc=0 après fusion correcte et sortie 970.8737864077669. Énoncé et corrigé séparés ; test sur deux dépôts jetables, jamais sur main du projet.
- La recherche de l'historique retrouve le début du programme et confirme « Ateliers Git, Python et SQL », ordre et contraintes. Corps complet indisponible via lecture de message (contexte temporairement indisponible) ; travailler les ateliers de base réversibles, vérifier la suite exacte dès qu'elle redevient accessible.
- Atelier Git publié 2abf1af8ca33352dbb46627847139e949134b603 ; sept fichiers contrôlés sur branche.
- Atelier Python : starter intact ; TypeError vérifié rc=1, test négatif rc=1, correction Decimal rc=0 (4 cas : décimales, fichier vide, positions courtes et longues, total négatif), résultat 404.75.
- Atelier SQL : base SQLite en mémoire, starter renvoie deux lignes pour A et B, aucune pour D. Test négatif rc=1, requête corrigée LEFT JOIN/date maximale corrélée rc=0, retest après ajout de date et position inclus ; D explicitement NULL.
- 30/12, 20 h 04 Paris : reprise, branche confirmée 48c7543c2073984176cd9467f0cde7a4e99b56a0 ; main 86d90aa5eee295caba6eb4b73307a819c8d4bd34 inchangée. Vérificateur dernier chantier 3 rc=0 ; relecture et rejeu SQL solution rc=0/départ rc=1. Programme original complet toujours inaccessible (« Message context is temporarily unavailable » ; bibliothèque sur le créneau de transmission sans fichier correspondant sur la page consultée). Ne pas prétendre avoir vérifié toutes les sous-exigences de 4. Le matériau Git/Python/SQL testé est publié. Passer au périmètre connu de 5, sans attendre la réponse ; conserver 4 partiel pour la relecture.
- Chantier 5 : pricer européen fictif. Starter : facteur exp(+rT), calcul tourne mais test rc=1 ; call 4.85207462 au lieu de 10.45058357. Réparation exp(-rT) : call 10.45058357, put 5.57352602 ; test rc=0 avec 3 quadratures indépendantes, parité, limites, bornes et 5 refus.
- Courbe fictive : starter regroupe les coupons à maturité, D(2)=0.903636, test rc=1. Bootstrap rétabli D(1)=0.98, D(2)=0.90, D(3)=0.86, interpolation D(1.5)=0.939149, test rc=0 avec repricings, autre courbe, taux, 6 refus, contre-exemple d'identifiabilité 99.40/99.20. Réexécution après contrôle d'itérateur de flux. Pas de données marché.
- Chantier 6 : 7 dialogues fictifs, 18 critères dont critiques. `scorer.py` contrôle les annotations, agrège sans masquer un échec critique. Fixture conforme PASS=18 rc=0 ; réponse H1 révélée, PASS=16 FAIL=2 avec critique rc=2 ; annotation amputée rc=4 ; copie temporaire UNKNOWN rc=3. Les sorties sont construites, aucun LLM testé. Le transfert du chantier 5 sert au contrat H1 puis explication complète. Aucune hypothèse de maîtrise d'un apprenant.
- Chantier 7 : archive neuve issue de Git FETCH_HEAD 8dc6d9af73f747e2db39d465fd7f360b6bcb4107 ; diff contre main 86d90aa5eee295caba6eb4b73307a819c8d4bd34 = 287 fichiers, 0 hors dossier ; 27 407 384 octets, plus gros 733 323 octets. Scan de motifs de secrets textuels sans résultat (non exhaustif). Vérificateur global sur archive : 32 commandes/contrôles et codes attendus, rc=0, dont tests négatifs. Synthèse explicite sur limites et trois ressources. Pas de nouvelle exécution des services anciens ni de benchmark réel. Les chantiers 4–7 restent partiels faute de texte complet du brief ; réserve non commencée. Prochaine reprise : préciser exactement les exigences manquantes, jamais inventer la suite.
- Contrôle contradictoire du vérificateur global sur un dossier de test avec CAPACITES.md amputé : RuntimeError « Machine rapport: rc=1, attendu 0 », rc=1. Le vrai dossier est intact.
- 30/12, 21 h 56 Paris : nouvelles consignes utilisateur publiées sans altération dans CONSIGNES-SUITE.md, commit c5e6a8813d326110f8bbe3bafec7ed0b11f0e6a8, contenu distal identique. Claude et utilisateur valident les chantiers 0–2. VM redémarrée : espace local vide ; restauration à partir du clone de la branche. Complément chantier 3 terminé : 10 affirmations repérées aux lignes exactes, 10 sources officielles consultées ; 5 justes, 4 imprécises, 1 périmée pour la CI actuelle. Comparaison avec main des fichiers du cours rc=0 ; ancien vérificateur de l'audit rc=0. Pas de modification main ni nouvelle exécution des services.
- Compléments Git 1–5 : 15–25 min conseillées par énoncé (non mesurées sur utilisateur). Vrais dépôts jetables : premier commit, trois annulations, reflog, bisect sur 20 commits, faux secret déjà suivi. Tous : départ rc=1, erreur crédible rc=1 avec diagnostic, deux réinitialisations successives à empreinte sémantique identique, deux solutions rc=0. Bisect a d'abord échoué dans le contrôle de sortie (la version Git écrit « first 'bad' commit », pas « first bad commit ») : correction de l'assertion de texte, SHA exact Version 13 encore vérifié, re-test OK. Le faux secret est un libellé de démonstration public, aucun vrai secret ni réécriture du dépôt Cours_devops.
- Compléments 6–10 : Python cinq exceptions réellement déclenchées (TypeError, KeyError, ValueError, ZeroDivisionError, IndexError), classe et agrégation testées dans trois fichiers, boucle hors-d'un-cran analysée avec pdb (indices observés 0,1 ; sortie 2 au lieu de 9), nettoyage CSV (trous, doublons, conflit, NaN, ligne tronquée), SQL exposition nette par devise et HAVING avec seuil inclusif. Tous cinq : départ/mauvaise réponse crédible rc=1, deux resets sémantiquement identiques, deux solutions rc=0. Les dix ateliers complets, énoncés et corrections séparés, sont prêts et preuves conservées. Vérificateur global étendu aux dix compléments ; rejeu intégral prévu au chantier 7.
- Complément 5 : delta=0.636830651, gamma=0.018762017, vega=37.524034692 ; différences finies 0.636830643, 0.018762017, 37.524034689 ; valeurs imposées obtenues à 6 décimales sans ajustement, vega /100 refusé rc=1, correct rc=0. Bootstrap swaps annuels : D=0.980392157/0.951697752/0.920137629/0.887799198, PV unité +4.16e-17/-8.33e-17/-2.78e-17/-2.78e-17 ; taux swap pris comme taux zéro refusé rc=1, correct rc=0. Risque non linéaire : 41 chocs, CSV/PNG et 5 phrases, erreurs max delta=4.145449024 et delta-gamma=0.770556118, CSV faux rc=1, correct rc=0, graphe ouvert. Deux démonstrations LaTeX écrites, une transformation par ligne ; PDF non requis et compilation non aboutie : pdflatex format manquant (cache système lecture seule, rc=1), reprise avec caches TEXMF locaux rc=1 faute d’entrée pdflatex, tectonic téléchargement de dépendances timeout 30 s rc=124. Pas de binaire ou PDF non vérifié publié.
- Complément 6 : 30 cas nouveaux exactement 10 Git/Docker, 10 Python, 10 finance, erreur d'élève dans chacun ; cinq critères notés 0/1/2. Jeux A et B rédigés et annotés sans aucune inférence ni API. Scoreur : A moyenne 10, écart-type 0 ; B 3.1667/10, écart-type 1.3667 ; A−B 6.8333, IC t apparié [6.3230,7.3437], signalement critique rc=2 ; A/A, IC [0,0], rc=0. Vérificateur indépendant recalcule les statistiques et refuse note=3/cas absent rc=4. Aucun score n'est un résultat de modèle réel. Les 7 cas initiaux sont conservés.
- Complément 7 : clone neuf de la branche e6a102d3da142eb18d4e92b341f7ed12332fc5b0, verifier_labo.py 49 contrôles rc=0, avec les cas négatifs attendus. Installation venv locale sur clone neuf : rc=0 ; 3 Pytest AudioOps et 3 Pytest chaîne audio OK chacun (1 warning dépréciation), fixture HTTP valide puis 502, manifeste identique rc=0. Main inchangée 86d90aa, 350 fichiers du labo, 27 740 854 octets, fichier max 733 323 octets avant synthèse. Tirage reproductible de 10 sources sur 35 par la graine e6a102d3 : 10/10 contenus concordants, RELECTURE-SOURCES.md. Synthèse courte réécrite, durées murales relevées des messages/checkpoints (pas durée CPU), non vérifiés explicites. Début réserve selon consignes.
- Réserve 1 : page Git Factory hors ligne, trace des huit commandes issue de vrai Git, dépôt bare local distant simulé et clone collègue fictif, fetch vérifié sans fusion. Vérificateur rc=0, état faux refusé, HTML identique au rejeu. Chromium système absent après reset ; téléchargements Debian officiels headless + common version 156.0.8078.159, SHA-256 conformes, extraction locale seulement. Premier lancement ICU absent, corrigé par le paquet common ; premier test UI sensible à text-transform CSS, corrigé via casefold ; 1280/390 px, huit étapes et révélations, aucune requête externe ni erreur JS ni overflow. Deux captures ouvertes. Aucun nouveau binaire publié.
- Réserve 2 : guide Markdown de codage IA, règle deux véritables tentatives de réparation avant correction complète (premier lancement non compté), trois dialogues fictifs Python/Git/SQL, consignes de preuve et copies jetables. Contrôle de structure Python : trois paires essai1/essai2 ordonnées ; relecture manuelle ; aucun modèle convoqué ni réussite d'apprenant supposée.
- Réserve 3 : étude documentaire deux sections/pages Docker rootless, gVisor runsc et Firecracker mode KVM, comparaison frontières, compatibilité, coût opérationnel qualitatif, risques et contrôles d'acceptation. Sources officielles citées, pas de benchmark inventé. Sur VM actuelle docker/runsc/firecracker absents du PATH, /dev/kvm absent, UID 1000. Aucun lancement forcé ni installation privilégiée. Les tests de confinement proposés ne sont pas déclarés exécutés.
- Réserve 4 : six ateliers système fictifs exécutés. Linux mauvais chemin grep rc=2, filtre sous-chaîne faux, filtre exact par colonne correct ; droits cat Permission denied rc=1, 777 refusé par le contrat, 400 correct ; processus fils sleep, kill -0 rc=0 sans arrêt, SIGTERM wait=-15 ; TCP refus connexion port non prêt et bind errno 98 puis réponse prix=98 ; HTTP curl -f rc=22 (404), sans -f rc=0 malgré erreur, route /prix 200 ; API Python Uvicorn local, HTTP 200 valeur signée fausse +200 puis 422 pour mauvaise clé, réparation trois positions correctes et 422 confirmé. Services 127.0.0.1 et ressources nettoyés ; six énoncés/corrigés, preuve rc=0, aucune connexion extérieure pour ces tests. Réserve 4/4, clôture après relecture de la branche finale.
- Clôture 30/12 : clone neuf de c962dc8671ef5a5a0b389eedb55df2feac63dab6, main 86d90aa5eee295caba6eb4b73307a819c8d4bd34 inchangée ; diff 381 fichiers, zéro hors rendus/labo-30h, 28 003 674 octets avant ce checkpoint, fichier maximal 733 323 octets. Vérificateur global rc=0 : 51 commandes/contrôles attendus dont faux, réserve Git Factory et six ateliers système. Chantiers et réserve achevés ; limites explicites (source TeX non compilée, modèles réels non évalués, cluster non rejoué). Programmation à clôturer après publication de ce bilan. Aucune modification hors branche/dossier autorisés.
