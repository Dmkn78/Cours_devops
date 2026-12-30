# Choisir une image de base Python

Site officiel : [python Docker Official Image](https://hub.docker.com/_/python), [tags](https://hub.docker.com/_/python/tags) consultés le 30/12/2026. Images disponibles en lecture ; aucun pull, aucun run.

| Image | Signal observé | Sens |
|---|---|---|
| 01 | Python, Docker Official Image, tag choisi initialement 3.12.16-slim | Identifier la source officielle et ne pas confondre choix initial et tag que l'on souhaite. |
| 02 | Tags, filtre, OS/ARCH, vulnérabilités, taille compressée | Un tag peut désigner plusieurs images selon le système et le processeur. |
| 03–04 | Filtre 3.12-slim, carte exacte 3.12-slim, Last pushed 7 days, linux/amd64, 41.3 MB | La variante allégée sur cette architecture est identifiée précisément. |
| 05–06 | Filtre 3.12 ; carte exacte 3.12, Last pushed 11 days, linux/amd64, 393.41 MB | Même génération Python mais image standard plus lourde ici. |
| 07 | [Image standard](https://hub.docker.com/layers/library/python/3.12/images/sha256-389e902ef17f72e4f0675962b09a07e584f26fab3d15f927926cade9dfcfa6c4) : 13 couches, base buildpack-deps, Python 3.12.16 | Les couches contiennent les éléments de l'image. Le digest d'index peut représenter plusieurs architectures ; le digest de manifeste identifie ici une image particulière. |
| 08 | [Image slim](https://hub.docker.com/layers/library/python/3.12-slim/images/sha256-c0f2c86bffc717a7b42cb53ff6022ff5f51f25f355ef496fca4b06b316e78fcd) : 10 couches, base Debian, même Python 3.12.16 | Une base plus minimaliste peut réduire la place et les dépendances disponibles. |

**Comparaison, Linux amd64, données observées** : 393,41 MB contre 41,3 MB. Différence 352,11 MB ; la variante slim représente environ 10,5 % de la taille compressée de la standard. Les dates affichées sont relatives (11 et 7 jours, respectivement), pas une date absolue vérifiée. Ces valeurs sont susceptibles de changer, et ne représentent pas la RAM nécessaire ni l'espace occupé après décompression.

Le [Dockerfile et la documentation de l'image officielle](https://hub.docker.com/_/python) décrivent les variantes. Pour un petit pricer Python avec peu de dépendances, proposer d'abord la version slim ; vérifier les dépendances de compilation et les tests avant tout choix durable.

Exercice : retrouve toi-même la même architecture et calcule le gain en taille, puis explique pourquoi il faut comparer les deux tags sur la même ligne OS/ARCH.
