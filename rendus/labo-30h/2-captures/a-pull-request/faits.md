# Lire une pull request réelle

Source publique : https://github.com/psf/requests/pull/6994, consultation 30/12/2026. La bibliothèque Requests est un projet Python de la PSF ; la modification est une clarification de documentation, pas un changement de logique. Voir le fichier modifié en [05](captures/05-diff.png).

| Image | Ce qu'elle montre | Signification et source |
|---|---|---|
| 01 | Merged, #6994, Conversation 2, Commits 1, Checks 0, Files changed 1 ; une approbation | Une pull request propose des changements à examiner et fusionner. Le bandeau indique une fusion dans psf:main, et la conversation contient l'explication et une revue. Source : [PR](https://github.com/psf/requests/pull/6994), [GitHub sur les PR](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests). |
| 02 | Auto-merge (squash), puis commit d58d8aa fusionné le 18 juillet 2025 | La fusion est déjà effectuée, et le commit final est distinct du commit proposé. Source : [conversation](https://github.com/psf/requests/pull/6994), [méthodes de fusion](https://docs.github.com/en/pull-requests/reference/pull-request-merges). |
| 03 | Le commit proposé d48d75e et son message | Un commit identifie un état enregistré ; ici un seul commit est proposé. Source : [commits de la PR](https://github.com/psf/requests/pull/6994/commits). |
| 04 | Checks 0 ; « Workflow runs completed with no jobs » | Aucun job n'est visible sur ce commit dans cet onglet public ; preuve insuffisante de tests réellement exécutés. Source : [checks](https://github.com/psf/requests/pull/6994/checks). |
| 05 | src/requests/sessions.py, ligne 538, avant / après ; une suppression et une addition | Le texte est précisé : le délai est en secondes. Rouge = ancienne ligne, vert = nouvelle. Source : [diff](https://github.com/psf/requests/pull/6994/files). |

À la fin de la conversation, un commentaire signale que la correction ne couvrait qu'un emplacement et mentionne #6814. Cette remarque est visible en 02 ; elle ne prouve pas indépendamment qu'il reste un défaut.

Pour refaire seul : avant d'ouvrir Files changed, prédis si cette PR modifie le calcul ou seulement le texte. Puis vérifie le diff. Pour les contrôles, dis ce qu'il faudrait voir pour prouver un test réussi.
