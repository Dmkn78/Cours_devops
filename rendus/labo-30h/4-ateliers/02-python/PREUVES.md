# Preuves réelles (30 décembre 2026)

Python 3.12.16.
- `python3 depart.py` rc=1 : `TypeError: can't multiply sequence by non-int of type 'str'` sur `total += ligne["quantite"] * ligne["prix"]`.
- `python3 verifier.py depart.py` rc=1 : même TypeError.
- `python3 verifier.py solution.py` rc=0 : OK : 4 cas (positions longues/courtes, décimales, fichier vide, total négatif).
- `python3 solution.py` rc=0 : 404.75.

Le fichier de départ est intact. Le test utilise des CSV temporaires différents.
