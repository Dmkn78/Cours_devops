# Correction

Dans essai1/repo :
```bash
git status
printf '*.tmp\n' > .gitignore
git add README.md valorisation.py .gitignore
git diff --cached --stat
git commit -m "Initial : portefeuille fictif"
git status --short
git ls-files
git check-ignore sortie.tmp
```
Le premier dépôt est propre ; sortie.tmp reste présent. Un ajout forcé du fichier généré passe parfois inaperçu car status redevient propre, mais le vérificateur de l'index le refuse.
