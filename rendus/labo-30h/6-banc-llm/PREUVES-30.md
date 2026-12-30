# Preuves réelles du scoreur — 30 décembre 2026

Les réponses et annotations des deux jeux A et B sont entièrement fabriquées ; aucun modèle évalué.

```text
A (A fictif) : moyenne 10.0000/10 ; écart-type 0.0000
B (B fictif) : moyenne 3.1667/10 ; écart-type 1.3667
Différence moyenne 6.8333 ; écart-type 1.3667 ; IC95 % [6.3230, 7.3437]
Zéro dans intervalle : False
critique rc=2

Différence moyenne 0.0000 ; écart-type 0.0000 ; IC95 % [0.0000, 0.0000]
Zéro dans intervalle : True
identique rc=0

Identique A/A : IC [0,0], contient zéro ; rc=0
A/B : statistiques recalculées, 30 différences, échecs critiques signalés rc=2
Notes hors échelle et cas absent : refusés rc=4
OK : banc 30, moyenne, écart-type, intervalle et contrôles négatifs ; fixtures uniquement
```

Le test recalcule indépendamment les statistiques à partir des 30 sommes de notes. Les dix cas de chaque domaine, les cinq notes requises et les identifiants uniques sont contrôlés ; un jeu tronqué ou une note hors échelle est refusé. Ce test n'établit ni la justesse automatique d'une annotation humaine, ni une différence réelle de performance entre modèles.
