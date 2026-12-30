# Exécution réelle : 30 décembre 2026

Sur deux dépôts locaux jetables, aucun remote. Git 2.56.1, Python 3.12.16.

```text
Dépôt local prêt. Aucun distant configuré.
ÉCHEC : HEAD doit avoir deux parents
avant rc=1
Auto-merging prix.py
CONFLICT (content): Merge conflict in prix.py
Automatic merge failed; fix conflicts and then commit the result.
merge rc=1
UU prix.py
<<<<<<< HEAD
TAUX = 0.025
=======
TAUX = 0.03
>>>>>>> risque
NOMINAL = 1000
print(NOMINAL / (1 + TAUX))
ÉCHEC : dépôt sale ou conflit non résolu
conflit rc=1
```

Arbitrage volontairement faux (2,5 %) après fusion : vérificateur rc=1, « scénario demandé : 3 %, nominal 1000 ».

Second dépôt neuf, réparation au taux demandé :

```text
Auto-merging prix.py
CONFLICT (content): Merge conflict in prix.py
Automatic merge failed; fix conflicts and then commit the result.
merge rc=1
[main 495dd26] Fusion : scénario de risque
OK : fusion terminée, deux parents, taux de scénario 3 %, dépôt propre
réparé rc=0
970.8737864077669
```

Ces SHA sont locaux et propres à ce test ; ils changent à la prochaine préparation. Le vérificateur ne lance pas un programme non fiable : il inspecte l'arbre syntaxique et l'historique Git. Aucun conflit n'a été provoqué dans le dépôt Cours_devops.
