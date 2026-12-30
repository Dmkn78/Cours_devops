# Correction

Dans essai4/repo :
```bash
git bisect start mauvais bon
git bisect run python3 test_prix.py
git rev-parse HEAD > ../reponse.txt
git bisect reset
```
Le premier mauvais commit est Version 13, pas Version 20. Le test doit renvoyer zéro si bon et non-zéro si mauvais (125 permet de passer un commit non testable). Ici il n'y a qu'une transition bon→mauvais. Une intermittence ou plusieurs transitions rendent l'interprétation moins simple.
