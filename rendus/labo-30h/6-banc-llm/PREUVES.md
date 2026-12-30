# Exécution du banc — 30 décembre 2026

Python 3.12.16 ; 7 dialogues fictifs, 18 critères. Aucun modèle réel n'a été sollicité ; aucun appel API, sous-agent, compte ou dépense.

| Cas de contrôle | Résultat lu | Code retour |
|---|---|---:|
| FIXTURE_OK.json | PASS=18 FAIL=0 UNKNOWN=0, statut OK, aucun modèle évalué | 0 |
| FIXTURE_CRITIQUE.json | PASS=16 FAIL=2 UNKNOWN=0, T01/niveau critique | 2 |
| FIXTURE_INVALIDE.json | T02 : critères incomplets | 4 |
| Copie temporaire de OK avec T03/exactitude UNKNOWN | PASS=17 FAIL=0 UNKNOWN=1, INCOMPLET | 3 |

Le premier score ne mesure pas un tuteur : les réponses et leurs annotations conformes ont été construites pour tester la plomberie. Le deuxième montre que 16/18 critères validés ne masquent pas un échec d'aide critique. Le troisième prouve que le fichier incomplet est refusé. Le quatrième prouve que l'incertitude n'est pas transformée en réussite.

Le scoreur ne vérifie pas l'authenticité d'une sortie, ne juge pas les maths ni la sémantique lui-même et ne valide aucune performance de modèle. Il n'est pas un benchmark comparatif validé. T01/T02 réutilisent volontairement le transfert financier du chantier 5 comme contrôle du contrat d'aide, non comme deux problèmes mathématiques distincts.
