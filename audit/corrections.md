# Corrections · cycle 1

Référence de départ : [43/100 et les six rapports](README.md). Ce journal sépare un changement écrit d’une preuve d’exécution. Aucun score n’est augmenté sur la seule présence d’un fichier.

- Pages : au contrôle initial du cycle, le chemin public `/docs/` renvoyait HTTP 200 et le MP4 global répondait 206 sur une requête Range. La racine servait le README généré par Jekyll. Le commit `e62f84a6` remplace cette entrée par une redirection vers la leçon et désactive la génération Jekyll. [Build Pages réussi](https://github.com/Dmkn78/Cours_devops/actions/runs/50793876782).
- Installation : pins directs utilisables sur Python 3.12 depuis PyPI. Le guide pointe vers les vrais dossiers et distingue le ZIP historique du code courant.
- Contrat : six tests pytest dans les deux parcours ; script HTTP réel sur des doublures, puis arrêt du modèle de test et réponse 502. La limite audio est appliquée pendant la lecture du corps ; Whisper charge ses poids au démarrage et travaille hors de la boucle réseau.
- Moteurs : première inférence CPU intégrale réalisée avec les poids Whisper et Qwen dans la VM. L’audio de référence initial a donné une erreur de transcription (« serment » au lieu de « serveur ») et le LLM a copié un symbole du prompt dans les actions. Réponse JSON valide, fidélité insuffisante. Le prompt et le fichier de référence ont donc été repris avant nouvelle vérification.
- Le lecteur propose un lien direct si la lecture échoue ; le cours commence maintenant par un clone et trois contrôles. Un cas de mauvais port vérifie le transfert pédagogique.
- Le workflow de laboratoire doit encore être validé par une exécution GitHub du commit qui l’introduit. Ne pas confondre ce workflow avec le build Pages déjà réussi.

## Premier passage CI : tests verts, mise en conteneur à corriger

[Exécution 50794666119](https://github.com/Dmkn78/Cours_devops/actions/runs/50794666119) : suite de tests réussie, images Docker construites. Le premier curl a été lancé juste après le démarrage du conteneur et a reçu une connexion réinitialisée (curl 56). Kubernetes a été sauté. Le cycle suivant change le critère : attendre des checks HTTP verts dans Compose et attendre explicitement les ports de Kubernetes avant le smoke test.

## Second passage : Docker et Kubernetes réellement exécutés

[Exécution 50794945237](https://github.com/Dmkn78/Cours_devops/actions/runs/50794945237) : tests, Compose, déploiement kind en laboratoire isolé, échec provoqué d’une mise à jour et retour à l’image initiale ont passé leurs étapes. Le test porte sur les contrats et les images de démonstration, pas sur un cluster de production ni sur des poids de modèles dans des conteneurs. Une itération supplémentaire ajoute la publication par digest dans un registre éphémère, sans compte de registre.
