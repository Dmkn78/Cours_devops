---
type: notion
domaine: kubernetes
niveau: 1
source: https://kubernetes.io/docs/concepts/configuration/secret/
verifie_le: '2026-12-30'
statut: a_apprendre
---
# Secret Kubernetes

**En une phrase :** Un Secret est un objet distinct destiné aux données sensibles ; il ne garantit pas seul leur chiffrement ou leur confidentialité.
**Le problème que ça règle :** Éviter de coder les secrets dans l’image et gérer les accès.
**Exemple avec un pricer :** Un mot de passe fictif n’est pas placé dans pricer.py ni affiché dans les logs.
**L'erreur classique :** [[E23]]
**À ne pas confondre avec :** [[configmap]]
**Question :** [[Q32]]
