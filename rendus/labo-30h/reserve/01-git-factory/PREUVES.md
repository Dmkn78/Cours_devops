# Git Factory — preuve réelle

Ouvrir GIT-FACTORY.html dans n'importe quel navigateur récent. Aucune dépendance externe ; la page rejoue des états réellement mesurés, pas des commandes Git lancées par le navigateur.

```text
Trace fausse refusée : fetch ne fusionne pas
git init -b main rc=0
git status --short rc=0
git add prix.py rc=0
git commit -m "Prix initial" rc=0
git remote add origin ../distant.git rc=0
git push -u origin main rc=0
git restore prix.py rc=0
git fetch origin rc=0
OK : 8 commandes Git réelles, trace HTML identique au rejeu, cas faux refusé
```

`python3 verifier_factory.py` recrée deux dépôts locaux jetables (dont un bare) et un clone collègue fictif ; aucune requête réseau ni branche réelle du cours modifiée. La trace d'un fetch qui fusionnerait à tort a été refusée. Les 8 transitions vérifient chaque effet et l'HTML embarque la trace exacte. Le simulateur n'exécute pas de commandes saisies par l'utilisateur.

Contrôle interface facultatif : `python3 verifier_interface.py /chemin/chromium-headless-shell --captures /chemin/sortie` avec Playwright. Le navigateur système n'a pas son binaire ; le paquet headless Debian officiel et chromium-common de même version 156.0.8078.159-1~deb13u1 ont été extraits localement après contrôle SHA-256 officiel. Le premier lancement manquait ICU, corrigé par chromium-common. Le premier contrôle UI comparait des minuscules à du texte CSS transformé en majuscules ; correction casefold. Résultat :
- 1280px : 8 boutons et révélations, pas de requête externe/erreur JS/débordement.
- 390px : 8 boutons et révélations, pas de requête externe/erreur JS/débordement.

Les deux PNG ont été ouverts et inspectés. Ils montrent le dernier état, fetch, avec HEAD local à 98 et distant à 97. Les binaires ne sont pas publiés.
