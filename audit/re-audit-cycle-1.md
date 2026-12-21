# Ré-audit · cycle 1 · 66/100

Réévaluation selon les six barèmes de l’audit de départ. Même auditeur ; aucune indépendance statistique ou mesure des acquis. Le gain est constaté sur les preuves listées, pas sur les fonctionnalités seulement annoncées. Moyenne : 66,2/100 (contre 43,2). L’objectif 90/100 n’est pas atteint.

| Axe | Départ → cycle 1 | Détail selon l’ordre du barème initial | Ce qui manque encore |
|---|---:|---|---|
| Pédagogie | 55 → 76 | 16/20, 15/20, 24/30, 13/20, 8/10. Clone vierge, prérequis, exercice où il faut localiser un mauvais port et vérifier une reprise. | Corrigés de reconstruction sans vidéo et parcours autonome complet pour les outils avancés. |
| Audiovisuel | 48 → 65 | 16/25, 12/20, 13/20, 17/20, 7/15. Trois nouveaux chapitres avec vrais processus ou résultats et sous-titres français ; deux anciennes attentes coupées. | Capture de fenêtre, pas du bureau entier. Pas de visite filmée de toutes les interfaces ni de démonstration complète de la PR au cluster. Sous-titres nouveaux chapitres uniquement. |
| Technique | 51 → 82 | 18/20, 18/20, 17/20, 16/20, 13/20. Deux modèles réels sur CPU, même vocal, deux actions correctes, panne du LLM isolée. Docker et cluster sur les doublures. | Corpus de validation plus varié, tests de charge, sécurité d’exposition et déploiement des vrais moteurs derrière une gateway. |
| DevOps | 24 → 63 | 12/20, 16/20, 17/20, 18/25, 0/15. Le runner pousse les deux images par digest ; un cluster neuf les récupère, valide le trajet HTTP, puis vérifie le rollback. Le registre n’est pas permanent. | Revue de PR attestée, déploiement durable, scan d’image, SonarQube, Helm/Argo et Terraform. |
| Observabilité / sécurité | 23 → 23 | Pas de crédit supplémentaire d’observabilité distribuée ou de sécurité sans preuve d’exécution dédiée. L’incident de laboratoire et l’erreur 502 ne prouvent ni traces ni autorisation d’accès. | Corréler trace, logs et métriques, dashboard, politique d’accès et de secrets, résultat Trivy exploitable. |
| GitHub / UX | 58 → 88 | 23/25, 23/25, 18/20, 11/15, 13/15. Site public et accès partiel du média, test Chromium au clavier à 390 et 1280 px, sources actuelles séparées des archives historiques. | Sous-titrage intégral, audit lecteur d’écran et test sur appareils physiques. |

## Preuves et reprises

- [Journal du cycle, révisions et sorties](corrections.md).
- [Reconstruction guidée](../code/Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md).
- [Exécution rouge du premier déploiement](https://github.com/Dmkn78/Cours_devops/actions/runs/50794666119), [exécution verte avec rollback](https://github.com/Dmkn78/Cours_devops/actions/runs/50794945237), [cycle du registre éphémère](https://github.com/Dmkn78/Cours_devops/actions/runs/50795549776).
- [Montage 16 chapitres](../docs/videos/atelier-v2.mp4) ; le volet CI est une lecture filmée de sorties réelles, pas la captation du bureau du runner.
- À tester ensuite dans l’ordre : (1) une vraie PR avec échec et correction revus, (2) une tranche de sécurité et d’observabilité complète sur un incident, (3) le même déploiement avec les deux moteurs réels, (4) filmer les interfaces et le diagnostic sans raccourcir les manipulations importantes, (5) reconstruction à froid sans vidéo.

## Validation du registre : quatrième passage CI

[Exécution verte 50860924961](https://github.com/Dmkn78/Cours_devops/actions/runs/50860924961), commit [8fafc48](https://github.com/Dmkn78/Cours_devops/commit/8fafc48c8171daeeaaaf94b306879b1679ebb0e3). Le run précédent confirmait l’erreur `ImagePullBackOff` : depuis le nœud kind, `localhost:5000` désignait le nœud lui-même. L’alias containerd relie désormais ce nom au conteneur du registre, selon [la documentation kind](https://kind.sigs.k8s.io/docs/user/local-registry/).

Les logs attestent l’envoi de deux digests (STT `fe932de3…`, processeur `2137000e…`), le smoke test après récupération par un cluster neuf, puis le retour au digest initial et un nouveau test HTTP réussi après un déploiement volontairement invalide. Les moteurs du cluster restent des doublures ; l’inférence réelle a été validée séparément sur la VM. L’archive du cycle initial précède ce changement : pour reproduire exactement ce run, utiliser le workflow au commit ci-dessus.
