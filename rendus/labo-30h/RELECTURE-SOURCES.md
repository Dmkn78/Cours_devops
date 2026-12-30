# Vérification aléatoire de 10 sources — 30/12/2026

Population : 35 URL distinctes de SOURCES.md et des colonnes « Source officielle » des 10 affirmations d'AUDIT.md, triées lexicalement. Graine 3869311699 (entier hexadécimal e6a102d3, tête avant relecture) ; Python 3.12 `random.Random(seed).sample(pool,10)`. Tirage fixé avant consultation. Chaque source a été ouverte en lecture publique, sans connexion.

| URL tirée | Observation de confirmation | Verdict |
|---|---|---|
| https://kind.sigs.k8s.io/docs/user/quick-start/ | Section Interacting With Your Cluster : exemples de noms et contextes kind-kind et kind-kind-2. | concordant |
| https://github.com/psf/requests/issues/6949 | QuickStart documentation error #6949, Closed. | concordant |
| https://obsidian.md/help/cli | Installateur 1.12 requis ; l'application doit fonctionner, la commande peut la lancer. | concordant, ne valide pas notre VM |
| https://pypi.org/project/PyYAML/6.0.3/ | Projet PyYAML et distribution de la version 6.0.3. | concordant |
| https://github.com/psf/requests/pull/6960 | PR Quickstart fixe #6949, état Merged, deux commits. | concordant |
| https://packages.debian.org/trixie/xvfb | Version 2:21.1.16-1.3+deb13u4 affichée. | concordant |
| https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell | Branche = référence mobile à un commit, pas copie entière. | concordant |
| https://docs.github.com/en/pull-requests/reference/pull-request-merges | Distinction merge commit, squash et rebase. | concordant |
| https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax | Filtres de branche du push et des PR, déclenchements conditionnels. | concordant |
| https://packages.debian.org/trixie/chromium-headless-shell | Version 156.0.8078.159-1~deb13u1 affichée. | concordant |

Les 10 pages ont retourné un contenu et la caractéristique citée a été retrouvée. Ces contrôles ne prouvent pas que les pages n'ont pas changé depuis le premier relevé, ni la réussite de l'exécution locale des logiciels.
