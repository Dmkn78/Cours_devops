# Preuves réelles (30 décembre 2026)

SQLite via la bibliothèque standard Python 3.12.16. Base en mémoire, données fictives.
`python3 executer.py depart.sql`, lignes réellement produites :

```text
('A', 19600)
('A', 19700)
('B', 30000)
('B', 30375)
('C', -9600)
```
`python3 verifier.py depart.sql` rc=1 : attendu [('A', 19700), ('B', 30375), ('C', -9600), ('D', None)], obtenu [('A', 19600), ('A', 19700), ('B', 30000), ('B', 30375), ('C', -9600)].

`python3 executer.py solution.sql` :

```text
('A', 19700)
('B', 30375)
('C', -9600)
('D', None)
```
`python3 verifier.py solution.sql` rc=0 : OK : une ligne par position, dernier cours par instrument et cours absent explicite. Le test réexécute après ajout d'une date et d'un instrument.
