# Corrigé à ouvrir après la tentative

`git merge risque` modifie l'index et le fichier de travail, mais échoue car la même ligne a changé dans deux commits concurrents. Le conflit n'est pas une erreur Python ; c'est Git qui demande un arbitrage sur le contenu.

Dans `prix.py`, conserve une seule affectation `TAUX = 0.03` ; enlève les marqueurs `<<<<<<<`, `=======`, `>>>>>>>` et conserve le nominal et la formule. Vérifie `git diff`, puis `git add prix.py` et `git commit -m "Fusion : scénario de risque"`. `git status` doit être propre ; `git log --graph --oneline --all` doit montrer la fusion.

Pour transférer : si les deux collègues avaient modifié des lignes non adjacentes, Git aurait-il nécessairement demandé ton arbitrage ? Ne confonds pas absence de conflit Git et justesse métier.
