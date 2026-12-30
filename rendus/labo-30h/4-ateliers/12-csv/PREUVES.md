# Preuves réelles — 30/12/2026

Commande : python3 atelier.py test 9

```text
Départ : REFUSÉ rc=1 — ÉCHEC : CSV original: attendu [[['T1', 'A', 2, '98.5'], ['T3', 'A', -1, '96'], ['T5', 'D', 1, '7']], [3, 6]], obtenu [[{'id': 'T1', 'instrument': 'A', 'quantite': '2', 'prix': '98.50'}, {'id': 'T2', 'instrument': 'B', 'quantite': '', 'prix': '100.00'}, {'id': 'T1', 'instrument': 'A', 'quantite': '2', 'prix': '98.50'}, {'id': 'T3', 'instrument': 'A', 'quantite': '-1', 'prix': '96.00'}, {'id': 'T4', 'instrument': 'C', 'quantite': '3', 'prix': ''}, {'id': 'T5', 'instrument': 'D', 'quantite': '1', 'prix': '7.00'}], []]
Mauvaise réponse crédible : REFUSÉ rc=1 — ÉCHEC : CSV original: attendu [[['T1', 'A', 2, '98.5'], ['T3', 'A', -1, '96'], ['T5', 'D', 1, '7']], [3, 6]], obtenu [[['T1', 'A', 2, '98.5'], ['T5', 'D', 1, '7']], [3, 5, 6]]
Reset 1 : identique (empreinte 1e7b747db8a22fed)
Solution 1 : OK rc=0
Reset 2 : identique (empreinte 1e7b747db8a22fed)
Solution 2 : OK rc=0
Atelier 09 : OK — deux refus, deux resets et deux solutions contrôlés
rc=0
```
