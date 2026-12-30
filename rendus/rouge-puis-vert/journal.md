# Journal — rouge-puis-vert

- Départ : 30 décembre 2026. Main vérifiée à 86d90aa5eee295caba6eb4b73307a819c8d4bd34 ; branche cible absente.
- Navigateur cloud uniquement, sans connexion ni action modifiant GitHub.

- 2026-12-30T10:50:15.969Z : 01-liste : Liste réelle : Run 1 rouge 8e57549, Run 2 vert 60b8b95, pushed by Dmkn78, main. Interface anglaise, thème clair, 1363×936, DPR 1 ; zoom inchangé. ; défilement 0px.

- 2026-12-30T10:50:25.564Z : 02-rouge-resume : Failure ; 8e57549 ; tests vert 16s ; deploy-lab rouge 14s ; exit code 56. GitHub affiche Sign in to view logs. ; défilement 0px.

- 2026-12-30T10:50:58.584Z : 03-rouge-etapes : Job deploy-lab failed, Compose croix rouge ; Nettoyer Compose avec coche ; cluster et rollback sautés (cercle barré). Logs détaillés bloqués par Sign in to view logs ; aucune connexion. ; défilement 0px.

- 2026-12-30T10:51:22.012Z : 04-correction-pipeline : Diff public du commit 60b8b95, parent 8e57549 : suppression du démarrage détaché et de la boucle curl, ajout de --wait --wait-timeout 60 et docker compose ps. ; défilement 0px.

- 2026-12-30T10:51:35.005Z : 05-correction-compose : Même commit, navigation via ancre du fichier compose.yaml : premier bloc vert complet lignes 6–10, URL locale healthz sur port 8001. Les trois blocs verts sont visibles. Saut d’ancre vers fichier différent, pas un scroll continu. ; défilement 1934px.

- 2026-12-30T10:51:45.504Z : 06-vert-resume : Success, 60b8b95, tests vert 25s, deploy-lab vert 1m 40s ; 2m 11s total. ; défilement 0px.

- 2026-12-30T10:52:01.735Z : 07-vert-etapes : Job deploy-lab succeeded last week in 1m 40s ; coches visibles à Compose, cluster et rollback, aucun saut dans ces étapes ; logs détaillés derrière connexion. ; défilement 0px.

- 2026-12-30T10:52:23.811Z : Recontrôle du job rouge : coordonnées de l’étape Compose corrigées grâce au libellé visible (le premier sélecteur avait trouvé un texte masqué). Les icônes réelles confirment croix et saut. Toutes les cibles utiles tiennent sur un écran par vue.
- Contrôle visuel : les sept captures ont été montrées et inspectées. Taille de la session cloud non modifiée (viewport CSS 1363 × 936, DPR 1 ; JPEG natif 1348 × 926). Pas de contrôle de taille 1600 × 900 disponible ; pas de zoom changé.
- Conversion en PNG : les JPEG natifs sont décodés et recadrés de 32 pixels en bas, uniformément, pour retirer le pointeur garé en bas à droite. Taille finale 1348 × 894. Aucun changement de contenu utile ni d'état de GitHub. Les coordonnées sont corrigées selon les dimensions mesurées des images.
- Les sept vues montrent les cibles entièrement sans besoin de sous-captures. Le saut de fichier atelier.yml vers compose.yaml est un saut d'ancre de 1934 pixels CSS, non une transition scroll continue.
- Inspection finale : les sept PNG exportés ont été ouverts individuellement ; aucun pointeur, survol ou infobulle visible. Aucun identifiant secret ou nom privé ; cibles et couleurs visibles. Les deux commits correspondent aux valeurs demandées.
- Publication : uniquement les sept fichiers PNG et les trois documents demandés, sur branche distincte créée à partir de main ; aucun PR, changement de réglage, force push ou modification de main.
