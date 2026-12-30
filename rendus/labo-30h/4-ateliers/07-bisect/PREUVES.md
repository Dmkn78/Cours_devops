# Preuves réelles — 30/12/2026

Commande : python3 atelier.py test 4

```text
Départ : REFUSÉ rc=1 — ÉCHEC : indiquer le SHA trouvé par bisect dans reponse.txt
Mauvaise réponse crédible : REFUSÉ rc=1 — ÉCHEC : ce SHA n’est pas le premier commit fautif parmi 20
Reset 1 : identique (empreinte ab9a242075468267)
running 'python3' 'test_prix.py'
Bisecting: 4 revisions left to test after this (roughly 2 steps)
[2bf30f2f9894c8b0801898c446d15ff819255bde] Version 15
running 'python3' 'test_prix.py'
Bisecting: 2 revisions left to test after this (roughly 1 step)
[93b63ddd800376add71286e1a45ac4e0101e1a5b] Version 12
running 'python3' 'test_prix.py'
Bisecting: 0 revisions left to test after this (roughly 1 step)
[d02e8742dcfdd2078313139fdd7084d62231dd65] Version 14
running 'python3' 'test_prix.py'
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[2f89828cf4f14a97c0a5f795ff83c393e4fdeb03] Version 13
running 'python3' 'test_prix.py'
2f89828cf4f14a97c0a5f795ff83c393e4fdeb03 is the first 'bad' commit
commit 2f89828cf4f14a97c0a5f795ff83c393e4fdeb03
Author: Labo fictif <labo@example.invalid>
Date:   Thu Jan 1 10:00:00 2026 +0000

    Version 13

 prix.py | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
bisect found first 'bad' commit
Solution 1 : OK rc=0
Reset 2 : identique (empreinte ab9a242075468267)
running 'python3' 'test_prix.py'
Bisecting: 4 revisions left to test after this (roughly 2 steps)
[2bf30f2f9894c8b0801898c446d15ff819255bde] Version 15
running 'python3' 'test_prix.py'
Bisecting: 2 revisions left to test after this (roughly 1 step)
[93b63ddd800376add71286e1a45ac4e0101e1a5b] Version 12
running 'python3' 'test_prix.py'
Bisecting: 0 revisions left to test after this (roughly 1 step)
[d02e8742dcfdd2078313139fdd7084d62231dd65] Version 14
running 'python3' 'test_prix.py'
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[2f89828cf4f14a97c0a5f795ff83c393e4fdeb03] Version 13
running 'python3' 'test_prix.py'
2f89828cf4f14a97c0a5f795ff83c393e4fdeb03 is the first 'bad' commit
commit 2f89828cf4f14a97c0a5f795ff83c393e4fdeb03
Author: Labo fictif <labo@example.invalid>
Date:   Thu Jan 1 10:00:00 2026 +0000

    Version 13

 prix.py | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
bisect found first 'bad' commit
Solution 2 : OK rc=0
Atelier 04 : OK — deux refus, deux resets et deux solutions contrôlés
rc=0
```
