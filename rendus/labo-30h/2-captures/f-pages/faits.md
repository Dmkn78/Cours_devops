# Du code GitHub au site publié

Sources ouvertes publiquement le 30/12/2026 : [dossier docs](https://github.com/Dmkn78/Cours_devops/tree/main/docs), [index.html](https://github.com/Dmkn78/Cours_devops/blob/main/docs/index.html), [chapitres.json](https://github.com/Dmkn78/Cours_devops/blob/main/docs/chapitres.json), [site](https://dmkn78.github.io/Cours_devops/docs/).

| Image | Signal observé | Sens |
|---|---|---|
| 01 | Branche main, dossier docs, fichiers index.html, style.css, atelier.js, chapitres.json, vidéos | Le dépôt conserve des fichiers sources, accessibles par navigation en lecture. |
| 02 | Le HTML contient un bloc de commandes du premier laboratoire | Le HTML décrit le contenu que le navigateur affiche ; le code du site n'est pas le laboratoire exécuté lui-même. |
| 03 | JSON chapitres, premier et deuxième titre, durée et fichier vidéo | Le fichier structure les données de navigation. Un premier titre et sa durée dans la source peuvent être comparés au site. |
| 04 | Adresse publique Pages, titre rendu Du vocal au JSON., navigation | Le navigateur rend un site statique, au lieu de montrer le texte HTML. |
| 05 | Le bloc de commandes de 02 est rendu lisible dans le site ; explication explicite des doublures | Le contenu du cours correspond visuellement à l'index. Le site ne lance pas ces commandes pour le visiteur. |
| 06 | Lecteur avec image de première vidéo à 0:00, titre des démonstrations ; narration et écran partiel annoncés | Les médias peuvent être intégrés à la page ; l'affichage initial a été observé, pas l'intégralité de la vidéo. |
| 07 | Sommaire réel 1/16, titre Git 01:03 et Swagger 01:09 ; chapitres 9–12 indiqués non exécutés | Les deux premiers titres concordent avec 03. Les limites sont visibles. Le montage MP4 est lié ; la lecture et toutes les durées seront auditées au chantier suivant. |

La correspondance visuelle n'établit pas le réglage de publication ou le commit déployé ; on ne consulte pas les réglages (aucune connexion). Documentation [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Ce service héberge ici le résultat public. Le site de cours est naturellement en français et n'est pas traduit.

Exercice : retrouve dans 03 la durée du premier chapitre puis dans 07 sa durée affichée. Propose quel fichier il faudrait modifier si seul le titre du chapitre change, sans publier quoi que ce soit.
