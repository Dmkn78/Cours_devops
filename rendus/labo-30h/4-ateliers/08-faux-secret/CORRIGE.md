# Correction

Dans essai5/repo :
```bash
printf 'config-demo.txt\n' > .gitignore
git rm --cached config-demo.txt
git add .gitignore
git commit -m "Ne plus suivre la configuration fictive"
git ls-files
git show "$(cat ../initial.txt):config-demo.txt"
```
--cached désindexe sans supprimer le fichier local. L'ancien commit conserve le faux secret. Dans un incident réel, cesser de l'utiliser, révoquer/renouveler le secret et prévenir l'équipe responsable ; la réécriture coordonnée de l'historique relève d'un processus séparé et autorisé. Rien n'est publié ni réécrit dans cet atelier.
