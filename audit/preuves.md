# Journal de preuves

## Périmètre et méthode

- Dépôt public cloné en lecture seule : [58ea5182654ea3c8fee040bf1e93ddc2de8d4db9](https://github.com/Dmkn78/Cours_devops/tree/58ea5182654ea3c8fee040bf1e93ddc2de8d4db9), arbre Git `2349208cde763be7630ea29d3bedaa3fdffe6c0f`. Le résultat ci-dessous concerne ce commit. Les essais ont été effectués sur la machine native du Dot, non sur un environnement de production. Les services de test n’écoutaient que sur la boucle locale.
- **Rejoué** : exécution observée lors de cet audit. **Archivé** : résultat attesté dans un artefact du commit ; pas une nouvelle exécution. **Statique** : fichier, image ou code inspecté ; ne valide pas le fonctionnement complet. **Non vérifié** : pas de preuve suffisante. Les sorties ci-dessous sont résumées ; aucune donnée utilisateur ni sortie brute sensible n’a été copiée.
- Aucun sous-agent lancé. Aucun lancement ChatGPT Work/Codex ni API payante. L’absence de route de facturation attestée pour Astra excluait le lancement délégué ; elle ne permet pas de déduire un relevé de consommation à partir d’un affichage de quota.

## Exécution Python

| Essai | Résultat et qualification |
|---|---|
| Rejouer les trois fonctions de `code/AudioOps/test_app.py` via `TestClient` | `test_health`, `test_valid_payload`, `test_wrong_key` : 3/3 PASS. Paquets présents : FastAPI 0.141.1, Uvicorn 0.52.1, httpx 0.28.1. Appel direct des fonctions, pas une exécution pytest du venv épinglé. |
| Installation propre | `pip download -r code/AudioOps/requirements.txt` n’a pas résolu le premier pin dans l’index de l’environnement ; vérification directe PyPI non concluante (délai réseau). Non vérifiée. |
| Swagger/OpenAPI local | `/docs` et `/openapi.json` : HTTP 200 pour les deux services ; routes `/v1/transcriptions` et `/v1/process` exposées. |
| Trois processus locaux + `bash scripts/smoke.sh` | PASS, « Flux HTTP validé en mode fixture ». `backend=fixture`, texte et résumé « Vérifier les chiffres demain. », actions `[]`. Le WAV utilisé par le script est silencieux ; ce n’est pas un échantillon de vérification de Whisper. |
| Indépendance et dégradation | Mauvaise clé : 422. STT arrêté et processeur appelé seul : 200. Doublure LLM arrêtée : 502. |
| Bruno | `docs/sources.zip` → `Verifications/preuves-Immersion_06_Bruno_CLI.json` : 2 requêtes, 2 assertions, 200 et 422. Archivé. |
| Outils de plateforme | Analyse Compose : 3 services. `python k8s/generate.py` comparé au JSON versionné : identique, 6 objets ; `bash -n scripts/smoke.sh` valide la syntaxe. Pas de binaire Docker/kubectl/Helm/Terraform accessible pour rejouer leurs déploiements. |

## Audiovisuel

- 13 clips : tous ont un flux vidéo et un flux audio. Le MP4 assemblé comporte 13 chapitres et FFmpeg décode le fichier intégral sans erreur (code 0). Donner la préférence au temps global du montage pour retrouver ces scènes.
- Échantillonnage de six clips (Git, Swagger, STT, Docker, Kubernetes, incidents) à +8 s et à +20 s, et vérification supplémentaire de l’interface Swagger à +48 s. L’image montre le terminal/éditeur d’atelier, le texte saisi et les sorties. La vidéo publiée ne prouve pas une capture du bureau complet. Aucun test utilisateur de lisibilité ou validation exhaustive de la voix.
- Silences mesurés avec `silencedetect=n=-40dB:d=1.5` : l’installation STT contient 101,388 s à partir de 3:11,503 ; le dépannage d’installation contient 32,610 s à partir de 5:42,203. Ce seuil est une mesure de niveau sonore, pas une évaluation humaine du rythme.
- Débuts de chapitres : 0:00 Git, 1:03 Swagger, 2:13 architecture, 2:45 STT, 5:19 dépannage installation, 6:31 traitement, 7:09 client, 7:46 attente API, 8:28 Docker, 9:14 Compose, 9:43 CI, 10:13 Kubernetes, 10:47 panne. Le JSON des chapitres est cohérent avec les 13 liens.

## Observabilité

- Rejoué via `TestClient` en dossier temporaire, avec le fichier témoin de panne prévu par le cours : `[200,503,503,503,200]`. `/metrics` donne `audioops_http_responses_total{route="/healthz",status="200"} 2` et la série `status="503"` vaut 3.
- `docs/sources.zip` → `Verifications/preuves-Immersion_04_Prometheus.json` : script observé demandant la requête Prometheus et vérifiant la collecte réelle de trois 503 pendant la panne du lab isolé. Résultat archivé, non-rejoué par un Prometheus dans cet audit.

## Site et archives

- [GitHub Pages](https://dmkn78.github.io/Cours_devops/) : HTTP **404** vers 11 h 56 (Paris), HTML « Site not found · GitHub Pages ». La tentative de navigateur géré n’a pas chargé la page dans le délai. Aucun rendu ni lecture réelle validés en production. Le fichier est présent dans le [dépôt](../docs/videos/atelier-complet.mp4).
- HTML : ancres et fichiers de premier niveau présents, zéro piste `<track>`. Node avec DOM factice : 13 boutons, sélection, succession et `aria-current` PASS. Cela ne teste ni lecture du média ni clavier/mobile dans le navigateur.
- ZIP : CRC de tous les membres OK ; aucun écart de contenu entre les fichiers communs aux sources directes et à l’archive. Le workflow manuel est dans le ZIP et absent de la racine du dépôt.
