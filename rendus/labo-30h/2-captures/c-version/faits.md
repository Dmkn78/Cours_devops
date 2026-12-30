# Publier une version : jq

L’utilitaire jq transforme des données JSON. Sources publiques directement lues le 30/12/2026 : [tags](https://github.com/jqlang/jq/tags), [releases](https://github.com/jqlang/jq/releases), [jq 1.8.1](https://github.com/jqlang/jq/releases/tag/jq-1.8.1). On observe une ancienne version pour comprendre le processus, pas pour recommander son installation.

| Image | Signal observé | Sens |
|---|---|---|
| 01 | jq-1.8.2, jq-1.8.2rc1, jq-1.8.1 ; un SHA et une date par tag | Un tag désigne une version du code dans Git. Une release peut être associée à ce tag ; tous les tags n'ont pas les mêmes liens Notes/Downloads. |
| 02 | jq 1.8.2 marqué Latest ; navigation par release | Une release est une publication décrivant une version. Latest est un état GitHub observé ici, pas une preuve de compatibilité. |
| 03 | jq 1.8.1 datée du 1/07/2025, tag jq-1.8.1, commit 4467af7 ; lien de comparaison avec 1.8.0 | Les notes annoncent des corrections de sécurité, performance et construction. Le SHA rattache la version à un état du code. |
| 04 | Rubriques CLI, fonctions, langage, documentation, build ; Assets 29 | Les notes classent les changements et le bloc Assets liste des fichiers distribués. |
| 05 | jq-linux-amd64 2,15 MB et jq-linux-arm64 1,71 MB, empreinte SHA-256 et date | Les exécutables ciblent différentes architectures processeur. Il faut sélectionner le bon fichier pour la machine. |
| 06 | exécutables Mac Intel/ARM, Windows, sha256sum.txt et deux archives source | Les artefacts de release ne sont pas tous interchangeables ; les sources permettent de reconstruire, les binaires sont déjà compilés. Une empreinte permet de comparer un fichier reçu à une valeur attendue. Aucune empreinte n'a été recomputée ici, aucun binaire téléchargé. |

Documentation officielle : [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), [Git tag](https://git-scm.com/docs/git-tag). 

Exercice : choisis sur 05 le fichier pour Linux x86_64 et sur 06 pour Mac Apple Silicon. Dis ensuite ce que tu ferais pour contrôler son intégrité. Ne télécharge rien pour cet exercice.
