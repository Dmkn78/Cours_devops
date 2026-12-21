# 06 · GitHub et expérience utilisateur — 58/100

**Barème :** organisation et cohérence des fichiers 19/25 ; GitHub Pages et lecture publique 5/25 ; navigation locale 17/20 ; accessibilité 8/15 ; paquet livrable et traçabilité 9/15.

## Validé

- Clone public à la révision indiquée dans [les preuves](preuves.md#périmètre-et-méthode). Code séparé de `docs/`. Le ZIP est valide et les fichiers communs comparés sont identiques au code exposé. Les 13 chemins de chapitres, les ancres et les fichiers principaux existent. Le MP4 assemblé existe et se décode.
- Le DOM simulé valide la création des 13 boutons, la sélection d’un chapitre, son enchaînement et l’indication `aria-current` ; ce test ne charge pas de vidéo dans un navigateur. Le HTML est en français, les boutons sont natifs, un lien d’évitement est prévu et les exercices disposent de volets natifs.
- Cohérence de base : le texte identifie les doublures et nomme les étapes non exécutées. Le site et l’archive distinguent le cours et le code.

## Défauts et manques

- **P0 — Pages** : le 21 décembre vers 11 h 56 (Paris), la requête HTTP retourne 404 avec « Site not found · GitHub Pages ». Le contrôle navigateur géré a expiré ; pas de lecture du site en production confirmée. Le commit et le MP4 GitHub sont distincts du déploiement Pages. Aucun réglage Pages modifié lors de l’audit.
- **P1 — lecteur et accessibilité** : [atelier.js](../docs/atelier.js#L5-L17) masque l’échec de `play()` ; aucun traitement visible d’une erreur de média. Le HTML ne fournit pas de piste de sous-titres ni de transcript. Pas d’audit complet écran mobile, clavier seul ou lecteur d’écran.
- **P1 — navigation de reconstruction** : [README](../README.md) et les deux dossiers n’offrent pas de parcours unique ou de correspondance systématique vidéo ↔ fichier ↔ commande. Le renvoi interne vers le guide audio manque son niveau `Code_du_tutoriel`. Le PDF et le ZIP mentionnent des essais qui ne sont pas des chapitres de la version publique.
- **P2 — qualité produit** : un seul document à ancres, sans page par atelier, objectifs évaluables par chapitre ou état de progression. Suffisant pour un premier site statique, insuffisant pour une longue formation à refaire par sessions.

## Corrections proposées

1. Remettre Pages en ligne et vérifier depuis un navigateur non connecté : page, 13 chapitres, changement de chapitre, décodage et accès partiel du MP4, mobile et clavier.
2. Ajouter erreur média explicite, sous-titres ou transcript et table des preuves par chapitre.
3. Lier le vrai guide depuis un index « commence ici », indiquer les deux dossiers et fournir une vérification d’intégrité pour chaque livraison.

**Verdict :** dépôt téléchargeable, cours hébergé non accessible lors de l’audit.
