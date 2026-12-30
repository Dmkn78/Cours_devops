# État du labo

| Livrable | État | Preuve (commande et résultat) | Commit |
|---|---|---|---|
| 0 — Machine | fait | `python3.12 0-machine/verifier_capacites.py` → OK (25 lignes), cas incomplet rc=1 ; tests réels dans CAPACITES.md | 709c5a73cd183db9bffd673c31e7d4621f0ad54e |
| 1 — Obsidian | fait | `python3.12 1-obsidian/outils/verifier_coffre.py` rc=0/faux rc=1 ; population 40/60/23 ; 6 unittest OK ; Quartz localhost inspecté, 10k timeout ; verdict écrit | f3d1a6027786194479eb7a334b9e4817b696e8c1 |
| 2 — Captures | fait | A–F — 40 PNG, copies de contrôle inspectées. `python3.12 2-captures/verifier_captures.py <dossier>` rc=0 sur chacun des six dossiers ; rectangle faux et PNG tronqué rc=1 après réparation. | A e26cf77372d96e45e60a21f695d2bbe28d39116f ; B 2efe9087c06c33a373d7ada56289973ea1ff7000 ; C 8332a673af7957da259c6fcc12758ba41c091019 ; D 4cc48f0e455ee20d6e2d21154171dc9893f0d71c ; E 4956e10d9cb536cf50084756e1c0f3f7d86cdcf8 ; F b80e5775258d11cab5d66f86c069ac65d9e97dd0 |
| 3 — Vérification cours | fait (audit, limites explicites) | Clone neuf 86d90aa ; 6 pytest OK, HTTP fixture puis 502 et manifeste identique ; 16 vidéos/174 images, site local 1280 et 390 px ; vérificateurs rc=0 et faux rc=1 ; versions relevées, patch non appliqué git apply --check rc=0/faux rc=128. Poids et cluster non rejoués. | 2e200d54a61a1493cabf312c00fadd33f7071938 |
| 4 — Ateliers | en cours | Premier atelier Git : vrai conflit rc=1, mauvais taux rc=1, réparation rc=0 ; scripts, corrigé séparé, sortie de preuve. | ce commit (01-git) |
| 5 — Finance | à faire | — | — |
| 6 — Banc LLM | à faire | — | — |
| 7 — Synthèse | à faire | — | — |
| Réserve | à faire | Seulement si les chantiers précédents sont terminés | — |

**Prochain pas :** chantier 4 : relire si possible la suite du programme original (section ateliers), puis créer l’atelier Python avec erreur réelle et réparation vérifiée ; poursuivre SQL ensuite.

La référence « ce commit » désigne le commit qui contient la preuve ; son SHA sera inscrit au prochain checkpoint (un fichier ne peut contenir le SHA de son propre commit sans modifier ce SHA).

