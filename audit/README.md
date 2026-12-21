# Audit AudioOps · verdict et plan de correction

**Verdict : 43/100** (moyenne non pondérée : 43,2). Le cours est une introduction utilisable à Git et aux contrats HTTP, avec un vrai trajet local **sur doublures**. Il ne rend pas encore autonome sur le processus DevOps de bout en bout. Le saut à combler n’est pas d’ajouter des noms d’outils : c’est de partir d’un clone propre, faire tourner une vraie chaîne, passer de la PR à un déploiement, puis diagnostiquer et annuler un changement.

**Référence auditée :** [58ea518](https://github.com/Dmkn78/Cours_devops/tree/58ea5182654ea3c8fee040bf1e93ddc2de8d4db9), le 21 décembre 2026. **Conditions :** exécution directe sur le Dot, aucun sous-agent ni tâche ChatGPT Work/Codex, aucune API payante. GPT‑6.2 Astra était proposé, mais l’affectation du coût d’un lancement au quota propre du Dot n’était pas vérifiable. Les six rapports sont des lectures distinctes par le même auditeur, pas six avis indépendants. **Aucune correction n’a été appliquée.**

| Axe | Score | Décision |
|---|---:|---|
| [Pédagogie](01-pedagogie.md) | 55 | Bonne entrée en matière ; parcours de reconstruction à unifier. |
| [Audiovisuel](02-audiovisuel.md) | 48 | Vraies manipulations et 13 chapitres ; attentes longues et étapes professionnelles absentes. |
| [Architecture et API](03-technique.md) | 51 | Contrats et pannes locales rejoués ; moteurs réels ensemble non démontrés. |
| [DevOps](04-devops.md) | 24 | Support de configuration ; pas de PR → build → registre → déploiement → rollback validé. |
| [Observabilité et sécurité](05-observabilite-securite.md) | 23 | Métriques élémentaires rejouées ; diagnostic distribué et sécurité non validés. |
| [GitHub et UX](06-github-ux.md) | 58 | Dépôt téléchargeable et logique du lecteur testée ; GitHub Pages répond 404. |

[Journal de preuves, états et limites](preuves.md). Les pourcentages sont des scores d’audit selon les barèmes documentés, pas des probabilités de réussite ou une mesure des acquis de l’apprenant.

## Arbitrages entre les rapports

- **« Ça tourne » veut dire trois choses différentes.** Les tests et le flux avec doublures fonctionnent dans la VM. L’installation épinglée sur machine vierge n’a pas été vérifiée. Le montage et les scripts ne valident ni deux vrais moteurs ensemble, ni une livraison en production.
- **« CI présente » n’est pas « CI en place ».** Le YAML est dans le ZIP, pas sous `.github/workflows/` à la racine du dépôt. Même dans son dossier historique, il s’agit d’un smoke test manuel, pas d’une chaîne de livraison.
- **« Prometheus vérifié » ne signifie pas « observabilité intégrée ».** Le compteur du lab autonome est reproduit ; le résultat Prometheus est attesté dans un journal archivé. Aucune trace interservices vers une gateway n’a été rejouée ou trouvée dans le montage.
- **« MP4 intégral » décrit le fichier, pas la mission.** Les 13 clips présents figurent bien dans le montage. Les preuves hors montage et les outils simplement expliqués ne sont pas des tutoriels vidéo.
- **« Le dépôt existe » ne signifie pas « le site fonctionne ».** GitHub permet de cloner le commit, mais Pages renvoie 404 ; le test DOM isolé ne remplace pas le lecteur réel en ligne.

## Plan à valider avant modification

| Priorité | Chantier | Preuve de sortie |
|---|---|---|
| P0 | Rendre la publication et le démarrage fiables. Réparer le réglage de Pages, simplifier l’entrée et réparer les liens de documentation. | Site accessible sans connexion, lecture et accès partiel du MP4, procédure de démarrage vérifiée par un clone vierge et une installation résolue. |
| P0 | Construire deux parcours : doublures rapides et moteurs réels. | Soumettre un WAV parlé de test ; obtenir une transcription et un JSON conforme via un LLM local, sans `backend=fixture`. Mesurer le démarrage et le cas de panne. |
| P1 | Faire une tranche DevOps professionnelle, une seule stack. | PR qui échoue puis passe, image analysée et publiée par digest, déploiement sur cluster test, vérification de disponibilité et rollback. Helm et Argo CD après le premier rollout ; Terraform seulement pour le besoin d’infrastructure choisi. |
| P1 | Enseigner l’incident et la sécurité sur la même tranche. | Une requête corrélée dans métriques/logs/traces ; diagnostic et reprise. Gateway locale, vérification des règles d’accès et de l’absence de secrets dans le dépôt et les journaux. |
| P1 | Refilmer cette tranche, puis tester le transfert pédagogique. | Parcours chapitré lisible au téléphone, attentes coupées, sous-titres, commandes liées. L’apprenant refait seul le flux puis diagnostique une nouvelle panne avec une grille de correction. |

**Recommandation :** valider d’abord les deux P0. Sans cela, filmer davantage de logiciels multiplie les démonstrations non reproductibles. Ne lancer aucune correction majeure sans accord.
