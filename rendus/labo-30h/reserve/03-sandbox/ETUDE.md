# Bac à sable pour une IA qui utilise un ordinateur

**Étude documentaire — 30 décembre 2026.** Trois mécanismes de confinement Linux, non installés pour cette étude. Le besoin : donner à une IA un terminal, un navigateur et éventuellement une fenêtre graphique sur un projet fictif, en protégeant les données, l'hôte et le réseau. L'environnement doit pouvoir être recréé à zéro, avec preuves d'exécution transférables.

## Page 1 — Comparaison et choix

| Critère | Docker rootless | gVisor (runsc) | Firecracker (microVM KVM) |
|---|---|---|---|
| Frontière | Processus avec namespaces, cgroups, capacités et seccomp ; noyau Linux partagé avec l'hôte. | Noyau applicatif Sentry en espace utilisateur qui interpose les opérations du workload ; Gofer et mappings contrôlés pour les fichiers. | Noyau invité distinct, virtualisation KVM, VMM minimal et jailer en production. |
| Mise en route | Image OCI + runtime rootless configuré ; simple à recréer si prérequis. | Image OCI et runtime runsc ; nécessite configuration et compatibilité. | Hôte Linux/KVM et accès autorisé à /dev/kvm ; noyau invité, rootfs, réseau et orchestration. |
| Compatibilité | Bonne pour outils Linux et navigateur headless ; GUI à ajouter. | Syscalls et fichiers système pas tous implémentés ; tester les outils et navigateur avant usage. | Programmes Linux invités compatibles, mais microVM sans bureau graphique fourni ; mettre en place interface de rendu/contrôle. |
| Coût opérationnel | Le plus simple des trois pour un exercice local déjà autorisé ; pas de benchmark chiffré ici. | Couche d'interposition : surcoût variable et problèmes possibles de compatibilité. | Frontière VM, gestion de kernels/images/snapshots et réseau plus complexe ; coûts d'infrastructure éventuels non estimés. |
| Risque résiduel | Bug noyau, montage excessif, socket Docker ou partage de secrets. Rootless réduit certains risques mais ne garantit pas l'isolation. | Vulnérabilités de Sentry/hôte, système de fichiers et réseau autorisés ; aucune protection générale contre canaux auxiliaires matériels. | VMM/KVM et hôte à mettre à jour, accès réseau à filtrer ; l'isolation VM ne rend pas les actions de l'IA sûres à elles seules. |

**Choix raisonné :** Docker rootless est adapté aux exercices de code de confiance sur une machine préparée et dédiée. Pour des binaires tiers peu fiables, évaluer gVisor contre un jeu de tests instrumenté ; pour des workloads multi-utilisateurs non fiables, préférer une frontière de VM si l'infrastructure le permet. Ce classement est une décision de conception, pas une mesure de sécurité ni de performance.

Dans le Dot actuel, docker, runsc, firecracker sont absents du PATH, /dev/kvm absent, UID 1000. Le moteur Docker et le bureau natif avaient déjà échoué lors de l'audit. Aucun des trois mécanismes n'est donc acquis sur cette VM. Pour les leçons, conserver le terminal, les fichiers temporaires et les pages locales ; ne pas chercher à débloquer des privilèges système.

## Page 2 — Architecture de l'agent et preuve attendue

```text
Utilisateur → politique/approbations → courtier d'outils
                                  │
                     bac à sable jetable
           repo de travail + terminal + navigateur isolé
                                  │
                 sorties filtrées / preuves expurgées
                                  │
                publication strictement autorisée
```

Le contrôle des outils doit rester à l'extérieur du workload : une page web, un fichier ou la sortie d'un programme peut contenir des instructions malveillantes. L'IA ne doit pas interpréter ce contenu comme une nouvelle permission. Le courtier offre des actions étroites (commande, navigation autorisée, capture, export) et garde les secrets et la politique d'approbation séparés.

**Contrat minimal de confinement :**
- image de départ versionnée, tentative fraîche, stockage temporaire et copie de projet ; aucun montage du home, cache de navigateur personnel, clé, socket d'administration ou répertoire sensible ;
- identité non privilégiée, réseau sortant bloqué par défaut ou limité à des domaines explicitement autorisés ; plafonds CPU/RAM/disque/processus/temps ; pas de passage direct d'un navigateur connecté ;
- journaux horodatés, traces de commandes, code de retour, captures inspectées ; sortie filtrée et expurgée avant publication ; réinitialisation vérifiée ;
- jamais de privilège ajouté pour faire réussir une démonstration ; une demande d'approbation doit être spécifique à l'opération et au destinataire.

**Tests d'acceptation à exécuter sur une infrastructure autorisée**, avec ressources de test non sensibles : modifier un fichier dans l'espace autorisé (succès), vérifier qu'un fichier sentinelle extérieur est inaccessible (échec), essayer une sortie réseau vers un endpoint de test non autorisé (refus), atteindre un endpoint local permis (succès), atteindre un plafond contrôlé (arrêt), restaurer l'image et comparer les empreintes. Vérifier séparément l'interface graphique et les effets métier. Ces tests sont proposés, non exécutés ici, et ne constituent pas une preuve d'absence de faille.

### Sources officielles consultées

- Docker : [Engine security](https://docs.docker.com/engine/security/), [rootless](https://docs.docker.com/engine/security/rootless/), [seccomp](https://docs.docker.com/engine/security/seccomp/).
- gVisor : [architecture](https://gvisor.dev/docs/), [security model](https://gvisor.dev/docs/architecture_guide/security/), [performance](https://gvisor.dev/docs/architecture_guide/performance/).
- Firecracker : [projet](https://firecracker-microvm.github.io/), [getting started](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md), [production host setup](https://github.com/firecracker-microvm/firecracker/blob/main/docs/prod-host-setup.md), [design](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md). Comparaison limitée au mode KVM, pas au mode Nitro.
