# Pièges

- Un rapport de bug n'est pas une reproduction indépendante : ici, les résultats True/False sont visibles dans le rapport, mais aucune requête POST n'a été envoyée pendant ce travail.
- Deux objets peuvent avoir les mêmes données utiles et des métadonnées différentes. Une comparaison du texte entier introduit cette sensibilité.
- Un numéro d'issue et un numéro de PR ne sont pas identiques. Relever #6949 et #6960, puis le commit d568f47 qui les relie.
- Le badge Closed ne suffit pas à prouver une correction complète. Ici la correction documentaire apparaît dans le diff.
- Le saut de 02 à 03 évite de reproduire les identifiants de trace réels et une zone diagnostic non nécessaire à la leçon. Aucun contenu masqué par dessin ni changement du site.
