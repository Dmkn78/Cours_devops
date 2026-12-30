# État du labo

| Livrable | État | Preuve (commande et résultat) | Commit |
|---|---|---|---|
| 0 — Machine | fait | `python3.12 0-machine/verifier_capacites.py` → OK (25 lignes), cas incomplet rc=1 ; tests réels dans CAPACITES.md | 709c5a73cd183db9bffd673c31e7d4621f0ad54e |
| 1 — Obsidian | fait | `python3.12 1-obsidian/outils/verifier_coffre.py` rc=0/faux rc=1 ; population 40/60/23 ; 6 unittest OK ; Quartz localhost inspecté, 10k timeout ; verdict écrit | f3d1a6027786194479eb7a334b9e4817b696e8c1 |
| 2 — Captures | fait | A–F — 40 PNG, copies de contrôle inspectées. `python3.12 2-captures/verifier_captures.py <dossier>` rc=0 sur chacun des six dossiers ; rectangle faux et PNG tronqué rc=1 après réparation. | A e26cf77372d96e45e60a21f695d2bbe28d39116f ; B 2efe9087c06c33a373d7ada56289973ea1ff7000 ; C 8332a673af7957da259c6fcc12758ba41c091019 ; D 4cc48f0e455ee20d6e2d21154171dc9893f0d71c ; E 4956e10d9cb536cf50084756e1c0f3f7d86cdcf8 ; F b80e5775258d11cab5d66f86c069ac65d9e97dd0 |
| 3 — Vérification cours | fait (complément inclus) | Clone neuf 86d90aa ; 6 pytest OK, HTTP fixture puis 502 et manifeste identique ; 16 vidéos/174 images, site local 1280 et 390 px ; vérificateurs rc=0 et faux rc=1 ; versions relevées, patch non appliqué git apply --check rc=0/faux rc=128. Poids et cluster non rejoués. 10 affirmations sourcées et vérifiées, 5 justes/4 imprécises/1 périmée. | audit 2e200d54a61a1493cabf312c00fadd33f7071938 ; complément d116255296103df1e7facec40bd3c61261bc7667 |
| 4 — Ateliers | fait | 3 ateliers initiaux conservés ; 10/10 compléments : 5 Git, 4 Python, 1 SQL. Chacun départ et mauvaise réponse rc=1, deux resets sémantiquement identiques, deux solutions rc=0 ; pdb réellement exécuté. | Git 2abf1af ; Python/SQL 48c7543 ; Git 1–5 3bc3bbab01eb9681e3feb56a1a23048751df8268 ; Python/SQL 6–10 f901afb2626705812e6ec59c6aeea89e201df50d |
| 5 — Finance | fait | Pricer : départ rc=1, corrigé rc=0 (repère, 3 quadratures, bornes/parité et refus) ; courbe : départ rc=1, corrigé rc=0 (3 repricings, autre jeu, interpolation, contre-exemple). Énoncés/corrigés séparés. Compléments : 3 grecs aux valeurs demandées + différences finies, 4 swaps PV≈0, 41 chocs et graphique inspecté, 2 démonstrations en .tex (compilation non aboutie). | initial 51141a5 ; complément b2d7a5bcebc27d31d30a34d6770cbd969de4de18 |
| 6 — Banc LLM | fait | 7 dialogues/18 critères ; fixtures OK rc=0, critique rc=2, incomplète rc=4, UNKNOWN rc=3. version étendue à 30 cas (10 par domaine), 5 critères 0/1/2, moyenne/écart-type et IC 95 % apparié ; A/A [0,0], A/B échecs critiques rc=2, annotation invalide rc=4. Aucun modèle réel. | initial 8dc6d9af73f747e2db39d465fd7f360b6bcb4107 ; complément e6a102d3da142eb18d4e92b341f7ed12332fc5b0 |
| 7 — Synthèse | fait | Clone neuf e6a102d, 49 contrôles rc=0, 6 Pytest + HTTP fixture/502 + manifeste rejoués, 10/10 sources tirées vérifiées, synthèse courte. | 144fe53c3e7ba9e9e1176fd39b8af3e787e2526d |
| Réserve | en cours | 2/4 ; Git Factory : 8 commandes réelles, trace HTML identique, faux fetch refusé, UI 1280 et 390 vérifiée. Guide IA : 3 dialogues et 2 essais ordonnés. | Git Factory 7957cfa17ac2beb321683cdc083840306599b485 ; guide ce commit |

**Prochain pas :** réserve n°3 : étude de deux pages, trois bacs à sable pour une IA manipulant un ordinateur, sources officielles. Lire CONSIGNES-SUITE.md avant chaque reprise ; chantiers 0–2 validés et conservés.

La référence « ce commit » désigne le commit qui contient la preuve ; son SHA sera inscrit au prochain checkpoint (un fichier ne peut contenir le SHA de son propre commit sans modifier ce SHA).

