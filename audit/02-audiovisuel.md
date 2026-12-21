# 02 · Audiovisuel — 48/100

**Barème :** visibilité des gestes/interfaces 13/25 ; rythme 6/20 ; narration et synchronisation 10/20 ; montage, lisibilité, chapitrage 15/20 ; couverture de la mission 4/15. Audit de l’édition publiée, pas des prises privées ou simplement citées dans les logs.

## Validé

- Les 13 clips existent. Le [montage intégral](../docs/videos/atelier-complet.mp4) dure 718,522 s (11 min 59 s) et contient 13 chapitres. Vidéo H.264, 1280 × 720, environ 15 i/s ; son AAC mono 22,05 kHz. Décodage complet FFmpeg : code 0. [Chronologie et tests](preuves.md#audiovisuel).
- Captures effectives d’une fenêtre de navigateur : terminal/éditeur d’atelier, commandes et résultats visibles. À **1:51 dans le montage** (clip Swagger à +48 s), l’interface réelle affiche la route POST dépliée et le JSON en cours de saisie. À **8:48**, la recette Docker est saisie ; à **10:33**, on voit le résultat du générateur Kubernetes et l’absence de kind/kubectl. Ces séquences attestent le geste montré, pas un déploiement.
- Le code précise le statut de la démonstration : les chapitres Docker/CI/Kubernetes sont annoncés comme non exécutés. Les prises incluent des refus de connexion et une correction de disponibilité ; ce n’est pas une simple présentation statique.

## Défauts et manques

- **P0 — rythme.** Au seuil −40 dB pendant ≥ 1,5 s : **101,4 s** entre **3:11,5 et 4:52,9** pendant l’installation STT, puis **32,6 s** entre **5:42,2 et 6:14,8**. Ce sont des attentes audibles comme silence, pas des explications lentes. À l’inverse, Kubernetes tient en 34,8 s : temps insuffisant pour reconstruire les objets et le déploiement.
- **P1 — immersion.** Un navigateur filme surtout un éditeur et un terminal d’atelier. L’interface Swagger est visible ; les déplacements de pointeur et la localisation des clics ne sont pas explicitement matérialisés sur toutes les captures. Ce n’est ni le bureau complet ni une visite des interfaces professionnelles. Certaines lignes sont denses à 720p, surtout sur petit écran.
- **P1 — audio accessible.** La narration française synthétisée est annoncée ; les cartouches de texte sont lisibles sur les scènes échantillonnées. Le lecteur ne propose pas de piste de sous-titres ou transcript synchronisé. L’audit a objectivé le décodage, les silences et les cartouches ; il n’a pas écouté et transcrit de bout en bout, donc ne certifie ni la diction ni la synchronisation phonétique.
- **P1 — montage incomplet au sens du cahier des charges.** Le montage contient les 13 épisodes publiés. Pas de chapitre distinct VS Code Web, Bruno CLI, Pytest ou Prometheus, malgré des preuves historiques de certains essais dans le ZIP. Pas de prise dédiée SonarQube, registre, gateway, Argo CD ou Terraform. Ne pas confondre « fichier intégral des clips présents » avec « parcours complet ».

## Corrections proposées

Couper ou accélérer les attentes visibles et les annoncer ; ralentir la saisie des commandes importantes et ajouter des pauses « fais-le maintenant ». Filmer des séquences par objectif avec zoom, repère de pointeur, sous-titres français et checkpoint avant/après. Vérifier la lisibilité à largeur mobile. Ajouter uniquement des épisodes d’outils réellement manipulés ; publier un index vidéo ↔ fichier ↔ test exécuté.

**Verdict :** screencast réel et chapitré, mais pas encore la formation immersive et reproductible demandée.
