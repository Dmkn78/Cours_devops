# Décisions

## But et réalisme
- Construire des exercices courts où l’on prédit, tape, casse, répare et vérifie, sur des exemples financiers fictifs.
- Limiter l’entretien quotidien à deux minutes ; les liens et tableaux servent à l’entraînement, pas à collectionner des notes.
- Tester chaque outil en réalité, avec preuve positive et négative ; distinguer fichier valide, rendu et exécution.
- Le bureau virtuel, Obsidian natif, Quartz et les logs publics restent incertains : ne pas confondre une possibilité documentée avec un résultat.
- Travailler dans l’ordre, livrer par petits commits isolés, sans toucher main ; si une limite survient, consigner et reprendre. Le calendrier n’est pas une garantie de huit chantiers réussis.

## Réversibilité
- Les livrables sont autonomes dans un seul dossier. Retour arrière possible par lecture d’un commit précédent, sans réécriture de l’historique.

- 30 décembre : conserver Chrome cloud pour les sites réels ; les artefacts locaux passent par Chromium headless. Pas de Xvfb ni tentative de forcer les sockets. Aucun résultat de rendu Obsidian natif ne sera revendiqué.
- Les fichiers du 29 décembre et le binaire headless ont survécu à la reconnexion ; les processus ne sont pas persistants de façon prouvée. Le journal et l'arbre Git restent la référence.
- Quartz 5.6.0 est une option de consultation locale, pas une obligation de révision. Aucun dépôt du site généré. Les vues Obsidian ne pilotent pas l'état JSON : un seul état de révision, local, évite deux sources de vérité.
- Les 5 erreurs Docker/Kubernetes non provoquées sont explicitement non vérifiées ; aucun message simulé présenté comme réel.
- 30/12, 17 h 31 — leçon A : Requests #6994 (une ligne de doc, revue, squash et une réelle absence de jobs affichés ; excellent pour distinguer preuve positive et manque de preuve). Deux candidats écartés : Requests #6960 (2 commits, 1 fichier, discussion moins riche pour lire une revue, conservé comme candidat pour la leçon B) et #7354 (6 fichiers, +49/−328, plus complexe). Source : métadonnées publiques des trois PR consultées en lecture.
- Leçon B : issue Requests #6949 et PR #6960, comparaison avant/après visible, numéro et commit de clôture vérifiables. Écartés : #6813 (déjà mobilisé indirectement dans A, aucun commentaire, un seul mot corrigé) ; #7352 (traduction gettext et modèles sidebar plus complexes). Les pages publiques ont été lues, pas les profils.
- Leçon C : jq 1.8.1, patch et distribution distincte par OS/architecture, 27 artefacts listés par API plus 2 archives automatiques (29 dans l'interface). Écartés : Flask 3.1.2 (2 assets, moins de diversité d'architectures) et Requests v2.32.5 (2 assets, déjà deux leçons sur Requests). Version plus récente jq 1.8.2 visible ; exemple historique assumé.
- Ateliers : dépôt Git jetable sans remote, CSV et données de marché fictives, SQLite en mémoire ; un exercice, une erreur réelle, un corrigé isolé, un contrôle positif/négatif. Les essais ne touchent pas aux dépôts réels.
- Finance : Black–Scholes sans dividendes en bibliothèque standard ; courbe annualisée par bootstrap et interpolation log-linéaire explicite. Données fictives, aucune exécution financière, aucun accès marché. Séparer énoncé et correction, utiliser une erreur silencieuse et une référence indépendante, puis un problème dont l'information disponible change.
- Banc LLM : cas fictifs annotés humainement et scoreur déterministe de structure/agrégation. Les fixtures positives et contradictoires contrôlent les codes retour ; aucune évaluation réelle n'est représentée. Le cas financier d'identifiabilité est réutilisé pour distinguer demande H1 et demande de solution complète, pas comme échantillons indépendants.
- Compléments 4 : contrôleur commun, chaque atelier crée un dossier jetable marqué, pas de distant. Reset volontaire uniquement de ce dossier. Identité du reset attestée par empreinte des octets des fichiers utiles et état Git (références, reflog, statut) ; métadonnées physiques de l'index/cache exclues. Les durées 15–25 min sont indicatives, pas des mesures utilisateur.
- Complément banc 30 : scores cas sur 10, écart-type échantillon et différence appariée par identifiant, IC de Student 95 % à 29 ddl. Constante t documentée, cas A/A dégénéré [0,0]. Critiques non masquées. Les notes sont des annotations de fixtures ; aucune généralisation à des modèles réels.
