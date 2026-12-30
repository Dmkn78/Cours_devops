---
type: notion
domaine: kubernetes
niveau: 1
source: https://kubernetes.io/docs/concepts/workloads/pods/probes/
verifie_le: '2026-12-30'
statut: a_apprendre
---
# Sondes Kubernetes

**En une phrase :** Une sonde vérifie un état : readiness pour recevoir du trafic, liveness pour décider une relance, startup pour le démarrage.
**Le problème que ça règle :** Éviter d’envoyer des requêtes à un pricer non prêt.
**Exemple avec un pricer :** Readiness vérifie un endpoint de santé avant l’acheminement du trafic.
**L'erreur classique :** [[E23]]
**À ne pas confondre avec :** [[service]]
**Question :** [[Q33]]
