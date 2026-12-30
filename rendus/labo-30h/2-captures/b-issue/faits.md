# D'un problème signalé à sa correction

Source publique, lue le 30/12/2026 : [issue #6949](https://github.com/psf/requests/issues/6949), [PR #6960](https://github.com/psf/requests/pull/6960), [diff](https://github.com/psf/requests/pull/6960/files).

| Image | Signal observé | Sens |
|---|---|---|
| 01 | Issue #6949 Closed, exemple documentaire qui compare deux réponses complètes | Une issue signale une erreur ou une amélioration ; le comportement attendu par cet exemple est True. |
| 02 | Actual Result et Reproduction Steps : comparaison des textes False, des formulaires True | Le rapport contient un moyen de reproduire le problème. Il attribue l'écart à des métadonnées variables ; ces requêtes ne sont pas exécutées pendant la capture. |
| 03 | Clôture completed dans d568f47 ; même commit référence #6960 | Le journal GitHub rattache la clôture à un commit. Le titre du commit relie ce commit à la PR. |
| 04 | #6960 Merged, titre « fixes #6949 », deux commits | La proposition explicite le numéro de l'issue et la correction. |
| 05 | docs/user/quickstart.rst ; comparaison de tout le texte retirée, comparaison du champ form ajoutée | Comparer ce qui est pertinent, et non les métadonnées susceptibles de changer. La correction est documentaire. |

GitHub explique le mécanisme de clôture par référence dans [sa documentation](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue). Le lien concret est prouvé ici par l'événement de clôture et le commit, pas par le seul titre. 

Exercice : dans les captures 01 et 02, distingue l'attendu de l'observé. Quel champ faudrait-il comparer ? Cherche dans 03 la relation à une modification, puis vérifie la réponse en 05.
