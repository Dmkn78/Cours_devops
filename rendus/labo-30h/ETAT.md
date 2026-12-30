# État du labo

| Livrable | État | Preuve (commande et résultat) | Commit |
|---|---|---|---|
| 0 — Machine | fait | `python3.12 0-machine/verifier_capacites.py` → OK (25 lignes), cas incomplet rc=1 ; tests réels dans CAPACITES.md | 709c5a73cd183db9bffd673c31e7d4621f0ad54e |
| 1 — Obsidian | fait | `python3.12 1-obsidian/outils/verifier_coffre.py` rc=0/faux rc=1 ; population 40/60/23 ; 6 unittest OK ; Quartz localhost inspecté, 10k timeout ; verdict écrit | f3d1a6027786194479eb7a334b9e4817b696e8c1 |
| 2 — Captures | fait | A–F — 40 PNG, copies de contrôle inspectées. `python3.12 2-captures/verifier_captures.py <dossier>` rc=0 sur chacun des six dossiers ; rectangle faux et PNG tronqué rc=1 après réparation. | A e26cf77372d96e45e60a21f695d2bbe28d39116f ; B 2efe9087c06c33a373d7ada56289973ea1ff7000 ; C 8332a673af7957da259c6fcc12758ba41c091019 ; D 4cc48f0e455ee20d6e2d21154171dc9893f0d71c ; E 4956e10d9cb536cf50084756e1c0f3f7d86cdcf8 ; F b80e5775258d11cab5d66f86c069ac65d9e97dd0 |
| 3 — Vérification cours | fait (audit, limites explicites) | Clone neuf 86d90aa ; 6 pytest OK, HTTP fixture puis 502 et manifeste identique ; 16 vidéos/174 images, site local 1280 et 390 px ; vérificateurs rc=0 et faux rc=1 ; versions relevées, patch non appliqué git apply --check rc=0/faux rc=128. Poids et cluster non rejoués. | 2e200d54a61a1493cabf312c00fadd33f7071938 |
| 4 — Ateliers | partiel | Git : conflit/mauvais taux rc=1 puis rc=0 ; Python : TypeError rc=1 puis 4 cas rc=0 ; SQL : cardinalité/absence rc=1 puis 2 situations rc=0. Énoncés et corrigés séparés. Trois ateliers exécutés ; sous-exigences exactes non vérifiées car message complet indisponible. | Git 2abf1af8ca33352dbb46627847139e949134b603 ; Python/SQL 48c7543c2073984176cd9467f0cde7a4e99b56a0 |
| 5 — Finance | partiel | Pricer : départ rc=1, corrigé rc=0 (repère, 3 quadratures, bornes/parité et refus) ; courbe : départ rc=1, corrigé rc=0 (3 repricings, autre jeu, interpolation, contre-exemple). Énoncés/corrigés séparés. Sous-exigences exactes non vérifiées. | 51141a578488c0c77a8187004388be6ddb9ab328 |
| 6 — Banc LLM | partiel | 7 dialogues/18 critères ; fixtures OK rc=0, critique rc=2, incomplète rc=4, UNKNOWN rc=3. Aucun modèle réellement évalué ; sous-exigences exactes non vérifiées. | 8dc6d9af73f747e2db39d465fd7f360b6bcb4107 |
| 7 — Synthèse | partiel | Archive neuve de la branche, 32 contrôles attendus OK, faux global rc=1, périmètre et taille vérifiés, synthèse livrée. Exactitude du périmètre du programme non confirmée. | ce commit |
| Réserve | à faire | Seulement si les chantiers précédents sont terminés | — |

**Prochain pas :** récupérer les sections détaillées 4–7 et la réserve du programme original (message privé temporairement inaccessible), comparer aux livrables existants et ne compléter que les manques. Si l’accès reste impossible, livrer le bilan partiel au plus tard le 10 janvier 2027 et arrêter la reprise.

La référence « ce commit » désigne le commit qui contient la preuve ; son SHA sera inscrit au prochain checkpoint (un fichier ne peut contenir le SHA de son propre commit sans modifier ce SHA).

