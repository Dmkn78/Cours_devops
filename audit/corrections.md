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

## Troisième essai des moteurs : contrat et contenu sur un exemple

Whisper : dépôt CTranslate2 `dropbox-dash/faster-whisper-large-v3-turbo@0a363e9161cb`, CPU int8. LLM : `llama.cpp` b13565 + Qwen2.5 0.5B Instruct Q4_K_M (`9217f5db79a2`), CPU. Les empreintes des fichiers lourds sont contrôlées dans le script de téléchargement. Audio de référence : `fixtures/reference-fr.wav`.

- Première reprise : mot de transcription incorrect sur l’ancien vocal et action vide de sens. Deuxième reprise : les deux actions, mais « réunion » inventée ; retirer cette amorce sans autre changement a ensuite fait manquer une action.
- Nouvelle correction : demander une tâche par verbe avec un exemple distinct. Test refait sur le vrai WAV : « Demain, je dois vérifier les chiffres et envoyer le rapport. » est reconnu. Le résumé conserve le contenu et la liste contient « Vérifier les chiffres » et « Envoyer le rapport ». Temps d’inférence combiné dans la prise : 26,5 s, hors chargement. Après arrêt de llama-server : traitement HTTP 502 ; Whisper reste prêt sur 18011.
- Ce score vérifie **un cas de référence**, pas la fidélité sur des données variées ni une qualité de production. Une sortie structurée peut rester fausse ; le cours le fait observer.

## Édition vidéo et navigation

Chapitres 14 à 16, capturés dans Chromium pendant les manipulations, narration française synthétisée et fichiers VTT. 14 utilise un clone neuf de `60b8b95` et un venv neuf, installés depuis des roues pré-téléchargées de PyPI. 15 exerce le prompt corrigé du cycle registre. 16 lit l’API publique de GitHub pour comparer l’exécution rouge et la verte ; ce n’est pas un enregistrement du bureau du runner. Deux longues attentes ont aussi été coupées dans les anciens chapitres 4 et 5 ; les originaux restent accessibles dans le dépôt. Le nouveau montage rassemble les 16 chapitres sur environ 14 minutes. Il n’est pas une formation DevOps universelle.

Le code actuel est dans le dépôt et dans `docs/sources-actuelles.zip`. Le premier ZIP et le premier PDF sont des documents historiques : ne pas leur donner priorité sur le README public. [Tableau de réévaluation](re-audit-cycle-1.md).

## Registre : publication réussie, premier pull Kubernetes non validé

Le [run 50795549776](https://github.com/Dmkn78/Cours_devops/actions/runs/50795549776) a poussé les images dans le registre éphémère avec les digests `f82e9447a213…` et `45be836c6069…`. Le Deployment STT n’était pas prêt après 90 secondes ; ce run ne prouve donc pas le déploiement depuis le registre. Le cycle suivant reprend la paire kind/kubectl par défaut de l’action de création du registre et conserve les événements des pods avant le nettoyage si le rollout échoue. Le rollout/rollback par images déjà chargées était vert dans le cycle précédent.
