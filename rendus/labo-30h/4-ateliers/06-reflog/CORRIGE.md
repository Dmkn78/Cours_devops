# Correction

Dans essai3/repo :
```bash
git log --oneline
git reflog
git branch recupere HEAD@{1}
git show recupere:prix.txt
git status --short
```
HEAD@{1} n'est valable qu'immédiatement après la préparation ; si tu as effectué d'autres opérations, identifie le SHA du commit « Prix contrôlé à retrouver » dans le reflog. Le reflog est local et ses entrées peuvent expirer ; il n'est pas une sauvegarde permanente. Recréer le contenu par un nouveau commit ne restaure pas l'objet ni sa provenance.
