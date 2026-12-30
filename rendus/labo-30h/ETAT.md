# État du labo

| Livrable | État | Preuve (commande et résultat) | Commit |
|---|---|---|---|
| 0 — Machine | fait | `python3.12 0-machine/verifier_capacites.py` → OK (25 lignes), cas incomplet rc=1 ; tests réels dans CAPACITES.md | 709c5a73cd183db9bffd673c31e7d4621f0ad54e |
| 1 — Obsidian | fait | `python3.12 1-obsidian/outils/verifier_coffre.py` rc=0/faux rc=1 ; population 40/60/23 ; 6 unittest OK ; Quartz localhost inspecté, 10k timeout ; verdict écrit | f3d1a6027786194479eb7a334b9e4817b696e8c1 |
| 2 — Captures | en cours | A — PR : 5 PNG, positions contrôlées, `python3.12 2-captures/verifier_captures.py 2-captures/a-pull-request` rc=0 ; rectangle faux rc=1 | ce commit |
| 3 — Vérification cours | à faire | — | — |
| 4 — Ateliers | à faire | — | — |
| 5 — Finance | à faire | — | — |
| 6 — Banc LLM | à faire | — | — |
| 7 — Synthèse | à faire | — | — |
| Réserve | à faire | Seulement si les chantiers précédents sont terminés | — |

**Prochain pas :** chantier 2B : identifier une issue fermée liée à une petite PR fusionnée et réaliser 5–9 captures, puis contrôler les positions et pousser.

La référence « ce commit » désigne le commit qui contient la preuve ; son SHA sera inscrit au prochain checkpoint (un fichier ne peut contenir le SHA de son propre commit sans modifier ce SHA).

