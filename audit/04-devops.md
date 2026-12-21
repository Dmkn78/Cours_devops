# 04 · Pratiques DevOps — 24/100

**Barème :** Git/PR 10/20 ; CI 5/20 ; images et registre 5/20 ; déploiement Kubernetes/Helm/Argo 4/25 ; SonarQube/Terraform/NGINX 0/15.

## Validé

- Le premier épisode montre un vrai dossier, un ticket local, un commit et une branche : gestes utiles pour débuter. Le [guide AudioOps](../code/AudioOps/REPRODUIRE.md#L22-L36) et le bundle Git présentent un historique reproductible. La mise en ligne du dépôt est vérifiée ; ce n’est pas une démonstration filmée de pull request et de revue distante.
- Le [Dockerfile](../code/Atelier_audio_precedent/Code_du_tutoriel/Dockerfile) sépare deux cibles et [Compose](../code/Atelier_audio_precedent/Code_du_tutoriel/compose.yaml) relie les API à une doublure. Fichiers inspectés, syntaxe et manifeste vérifiés hors exécution ; pas de publication de digest ni de déploiement.
- Le [ZIP](../docs/sources.zip) contient `Atelier_audio_precedent/Code_du_tutoriel/.github/workflows/atelier.yml`. C’est un exemple **manuel** : checkout, Compose, requêtes de santé, smoke test et arrêt.

## Défauts et manques, par étape métier

| Étape | Preuve présente | Preuve manquante |
|---|---|---|
| Préparer, revoir et fusionner | Git local, ticket Markdown | PR avec review, CI obligatoire, échec bloquant et merge, sans prétendre au contrôle d’une équipe. |
| Tester en CI | Workflow manuel **dans le ZIP uniquement**, pas de `.github/workflows` à la racine du dépôt audité ; `workflow_dispatch` et commandes relatives au dossier historique. | Runner réussi, suite Python au changement, qualité SonarQube, contrôle d’images et journaux exploitables. Copier le YAML à la racine ne suffit pas : son contexte de travail doit être corrigé. |
| Construire et distribuer | Dockerfile et Compose | Build exécuté, image versionnée par digest, JFrog/registre, trace de publication et réutilisation de la même image lors du déploiement. |
| Déployer et revenir | JSON généré, 3 Deployments et 3 Services, images locales `imagePullPolicy: Never`. | Cluster exécuté, readiness, Helm chart, suivi du rollout, rollback observé. Argo CD, synchronisation et dérive non démontrés. |
| Infrastructure et exposition | Terraform et NGINX expliqués | Aucun `.tf`, aucun fichier NGINX, aucun plan appliqué ni proxy validé dans le commit étudié. |

**Corrections proposées :** commencer par une PR dont un test échoue réellement, puis faire passer CI et publier une image vers un registre de lab. Déployer ce digest dans un cluster test, observer disponibilité et rollback, puis ajouter Helm/Argo et Terraform séparément. Traiter SonarQube et JFrog comme des choix d’outils, pas comme des prérequis si une première alternative équivalente fournit la preuve.

**Verdict :** pas de processus professionnel vérifié de la PR au rollback.
