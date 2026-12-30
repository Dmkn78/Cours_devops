# Compte rendu — Rouge puis vert

Dépôt public : Dmkn78/Cours_devops ; navigateur cloud non connecté, 30 décembre 2026.

| Capture | État | Observation vérifiée |
|---|---|---|
| 01-liste | Fait | Run 1 rouge, commit 8e57549 ; run 2 vert, commit 60b8b95. Les deux portent `pushed by Dmkn78` et la branche `main`. |
| 02-rouge-resume | Fait | Run 50794666119 : `Failure`, 8e57549, tests réussi (16s), deploy-lab échoué (14s), durée totale 36s. Annotation : `Process completed with exit code 56.` |
| 03-rouge-etapes | Fait | Job 156753538360 : croix rouge sur `Construire puis vérifier sous Compose`; nettoyage exécuté ; `Créer un cluster isolé sur le runner` et `Déployer et vérifier le rollback` sautés. |
| 04-correction-pipeline | Fait | Commit 60b8b95 (parent 8e57549) : lignes rouges 47–50 dont curl, ajout de `docker compose up --build --wait --wait-timeout 60` et `docker compose ps`. |
| 05-correction-compose | Fait | Même commit, premier bloc healthcheck vert (6–10) complet : requête HTTP du port 8001, interval 2s, timeout 3s, retries 20. |
| 06-vert-resume | Fait | Run 50794945237 : `Success`, 60b8b95, tests 25s, deploy-lab 1m 40s, total 2m 11s. |
| 07-vert-etapes | Fait | Job 156754557722 : succeeded, coches sur Compose, création du cluster et déploiement/rollback. |
| Logs détaillés du runner | Sauté volontairement | GitHub affiche exactement `Sign in to view logs`. Pas de connexion, pas de tentative de récupération des logs. Les étapes publiques restent visibles. |
| Taille 1600×900 | Non disponible | Fenêtre cloud habituelle conservée ; captures PNG 1348×894 après recadrage inférieur uniforme (32 px) exclusivement pour exclure le pointeur ; image native JPEG 1348×926. |

## Contrôles
- Les deux SHA courts et les statuts correspondent exactement à la mission. Les captures montrent des exécutions historiques, pas de nouveaux runs.
- Déclencheur push, branche main et jobs visibles. Aucune simulation ni reconstitution de l'interface.
- Interface anglaise, noms d'étapes et commits en français tels que GitHub les affiche. Thème clair, réglages inchangés.
- Seules les pages prescrites, les deux jobs et l'ancre du fichier compose ont été visités. Pas de connexion, CAPTCHA, refus de certificat ni limite de visites constatés. Aucun Re-run ou action d'écriture dans le navigateur.
- Les sept PNG ont la même taille. `positions.json` contient les coordonnées dans les PNG, les textes observés et un saut d'ancre mesuré.
- Aucun jeton, cookie, compte connecté, nom privé autre que le propriétaire ni donnée non publique visibles. Pas de voix ni montage.
