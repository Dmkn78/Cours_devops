---
type: notion
domaine: tests
niveau: 1
source: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
verifie_le: '2026-12-30'
statut: a_apprendre
---
# Job CI

**En une phrase :** Un job rassemble des étapes exécutées selon une configuration de runner ; needs impose une dépendance.
**Le problème que ça règle :** Séparer les tests du déploiement.
**Exemple avec un pricer :** Le job deploy déclare needs: tests afin d’attendre son résultat.
**L'erreur classique :** [[E17]]
**À ne pas confondre avec :** [[workflow]]
**Question :** [[Q24]], [[Q55]]
