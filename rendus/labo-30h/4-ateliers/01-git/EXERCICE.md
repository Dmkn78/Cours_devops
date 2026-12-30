# Git — le taux de scénario a changé (15–20 min)

**Objectif :** comprendre un conflit de fusion, pas mémoriser une suite de commandes.

Le dépôt d'entraînement est entièrement local et fictif. Il contient un calcul à un an. Deux collègues fictifs changent la même hypothèse : le scénario retenu pour l'exercice est **3 %** ; le nominal reste 1 000.

Dans ce dossier, crée un dépôt jetable : `python3 preparer.py essai-git`. Ne fais aucune commande dans le vrai dépôt Cours_devops ; les opérations suivantes se font exclusivement dans `essai-git`.

1. Avant de taper : où est l'historique de chaque taux ? Est-ce que le commit de la branche risque a modifié la branche main ?
2. Dans `essai-git`, observe `git log --oneline --graph --all` puis `git status`. Compare les versions du fichier via `git diff main risque -- prix.py`.
3. Prédis ce que fera `git merge risque`. Tape cette commande. Observe précisément l'état et les lignes du fichier ; n'écrase pas arbitrairement tout le fichier.
4. Résous le conflit suivant l'objectif métier. Observe le diff et termine la fusion.
5. Depuis le dossier parent de l'essai, lance `python3 verifier.py essai-git`. Explique pourquoi il ne suffit pas d'afficher le bon taux avec Python pour prouver que la fusion est terminée.

En cas de blocage, ouvre le corrigé seulement après une tentative. Pour refaire l'expérience, crée un autre dossier neuf (ne détruis pas ton premier essai).
