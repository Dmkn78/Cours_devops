# 01 · Pédagogie et autonomie — 55/100

**Périmètre :** une personne qui débute, part d’un clone propre et doit pouvoir apprendre sans formateur. **Barème :** progression 15/20 ; explication avant usage 14/20 ; reproduction 12/30 ; Feynman et transfert 9/20 ; critères de réussite 5/10.

## Validé

- La [leçon HTML](../docs/index.html#L7-L19) part d’un besoin concret, montre les quatre échanges et sépare le service audio du traitement texte. Le programme introduit le rôle des outils avant les exercices. La distinction contrat, doublure et modèle réel est explicitement enseignée.
- Le retour Swagger propose un contraste observable : JSON conforme → 200 ; clé erronée → 422. L’apprenant doit distinguer réseau, contrat et moteur ; la réponse est masquée sous un volet ([exercices](../docs/index.html#L21-L23)). Les exemples réels incluent une erreur de démarrage et le rétablissement du test.
- Le PDF est un guide de reconstruction distinct, pas une preuve d’exécution. Il annonce les limites de chaque bloc. Le [guide audio](../code/Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md#L14-L31) donne une séquence de commandes exploitable pour le flux avec doublures.

## Défauts et manques

| Sévérité | Constat et preuve | Conséquence |
|---|---|---|
| Bloquant pour un débutant sur clone propre | Le [guide AudioOps](../code/AudioOps/REPRODUIRE.md) renvoie à `Atelier_audio_precedent/REPRODUIRE.md` ; ce fichier n’existe pas à cet emplacement. Le guide est un niveau plus bas, sous `Code_du_tutoriel`. | Hésitation sur le dossier, le port et le bon `requirements.txt` avant même le premier succès. |
| Majeur | Deux laboratoires et plusieurs ports ; le petit contrat retourne un `backend=fixture` sur 8129, le flux final utilise trois processus sur 8001–8003. Pas de tableau « dossier / entrée / résultat attendu ». | Peut confondre l’API de démonstration et le vrai point d’entrée de la chaîne. |
| Majeur | Le téléchargement des versions épinglées a échoué depuis l’index accessible au Dot ; les essais ont nécessité les paquets déjà installés. L’installation propre n’est donc pas validée ([preuves](preuves.md#exécution-python)). | Une démonstration réussie ne garantit pas que la recette fonctionne au premier clone. |
| Majeur | Feynman : une explication guidée et une réponse modèle, pas de reformulation sans aide suivie d’un problème différent et d’une correction. Des notions lourdes arrivent par blocs dans le HTML. | Mesure la reconnaissance et non la capacité à reconstruire ou dépanner seul. |
| Majeur | Les exercices sur les outils avancés demandent « observe le rollout » et « repère où ça casse » sans fournir toujours de point de départ concret ni la sortie attendue. | Découverte utile, autonomie sur CI, infra et incidents non démontrée. |

## Corrections proposées, non appliquées

1. Un parcours par défaut clairement balisé : dossier exact, prérequis, commandes, captures et résultat attendu à chaque étape ; distinguer ensuite le lab de contrat du flux complet.
2. À chaque chapitre : prédire → exécuter → expliquer sans jargon → refaire hors vidéo. Exercice de transfert : reconnaître un 502 de dépendance sans indication de la couche, puis montrer la preuve.
3. Épreuve de sortie : reconstruire dans un espace vide, obtenir un résultat avec un WAV parlé et deux moteurs réels, isoler une panne, déployer et revenir à la version précédente. Donner à l’apprenant une grille vérifiable, pas juste la liste des outils.

**Verdict :** initiation exploitable avec accompagnement ; autonomie complète non démontrée.
