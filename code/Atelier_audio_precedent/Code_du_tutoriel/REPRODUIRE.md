# Refaire les manipulations des vidéos

Regarde les MP4 dans l’ordre numérique. Les clips « bis » montrent les vraies corrections. Cette fiche accompagne les images ; elle ne remplace rien de ce qui a été filmé.

## 1 à 3 : environnement Python
Sur macOS ou Linux (ou Bash sous WSL) :
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
Ne recopie pas le chemin de cache affiché dans la vidéo : ce dossier n’existe que dans la VM du tournage. L’installation lourde de Whisper est séparée ; elle n’est pas utile pour démarrer la première démonstration.

## 4 : un service par terminal
Depuis la racine du projet, en activant `.venv` dans chaque terminal :
```bash
# Terminal 1 : doublure du modèle, pas un vrai LLM
python -m uvicorn services.stub:app --port 8003
# Terminal 2 : transcription de test
STT_BACKEND=fixture python -m uvicorn services.stt:app --port 8001
# Terminal 3 : traitement qui appelle la doublure sur 8003
python -m uvicorn services.processor:app --port 8002
```
Dans un quatrième terminal, attends `{"ok":true}` pour chacun des ports, avant de générer puis d’envoyer le WAV :
```bash
curl -fsS http://127.0.0.1:8001/healthz
curl -fsS http://127.0.0.1:8002/healthz
python3 scripts/make_wav.py
python3 scripts/chain.py essai.wav
```
Le WAV de test contient du silence. Le champ `backend: fixture` indique que la phrase vient de la doublure.

## 5 à 8 : variantes à essayer sur ta machine
Arrête les processus Python avant d’occuper les mêmes ports avec Compose. Docker, Docker Compose, GitHub Actions et le cluster Kubernetes sont expliqués dans les vidéos ; l’exécution des builds/rollouts n’a pas été validée sur la VM.
```bash
docker compose up --build --wait
docker compose ps
bash scripts/smoke.sh
docker compose down
```
Le CI du dépôt est défini dans `.github/workflows/atelier.yml`. Le cluster de test CI utilise les doublures : il ne déploie pas les modèles réels. Le registre sur `localhost:5000` est éphémère, non destiné à être exposé. Après `docker compose`, le pipeline publie les images déjà testées, enregistre leur digest et installe exactement ces références dans kind. Une mauvaise référence provoque un échec attendu, puis le rollback revient à l’image fonctionnelle. Le fichier `k8s/generate.py` produit le manifeste JSON (objet `List`). Dans le cluster kind de l’épisode 8, pour réutiliser le client, ouvre deux terminaux :
```bash
kubectl --context kind-atelier port-forward service/stt 8001:8001
kubectl --context kind-atelier port-forward service/processor 8002:8002
```
Les API sont conçues pour un laboratoire privé : ni autorisation d’accès ni déploiement public.

## 9 : reproduis la panne
Arrête le terminal 2 (Ctrl+C), laisse les autres ouverts et essaie en envoyant une clé erronée, puis la clé correcte :
```bash
curl -i -H 'Content-Type: application/json' --data '{"transcript":"Bonjour"}' http://127.0.0.1:8002/v1/process
curl -i -H 'Content-Type: application/json' --data '{"text":"Bonjour"}' http://127.0.0.1:8002/v1/process
```

## Aller plus loin : moteurs réels
Installe `requirements-whisper.txt`, prépare le modèle large-v3-turbo converti pour faster-whisper dans un dossier local, enregistre un WAV PCM mono 16 bits à 16 kHz, puis relance le STT avec `STT_MODEL=/chemin/local/turbo` sans `STT_BACKEND=fixture`. Pour le second service, remplace `LLM_LOCAL_URL`, `LLM_LOCAL_MODEL` et éventuellement `SYSTEM_PROMPT` par les paramètres de ton serveur local compatible. Teste chacun séparément avant le trajet complet. Ne supprime pas le contrôle de sortie JSON pour faire passer une réponse invalide.

### Refaire le test avec deux moteurs, pas à pas

Prérequis de référence : Linux x86-64 ou WSL, Python 3.12, Bash, curl, FFmpeg pour convertir tes propres entrées, 8 Gio de RAM conseillés. Le téléchargement de poids représente environ 2,1 Go ; garde au moins 4 Go disponibles. Les versions installées par `requirements*.txt` épinglent les dépendances directes, pas toutes les dépendances transitives. L’installation se fait une fois ; l’inférence n’appelle aucun service distant.

```bash
python --version
python -m pip install -r requirements.txt -r requirements-whisper.txt
bash scripts/fetch-models.sh
```

Installe [llama.cpp](https://github.com/ggml-org/llama.cpp/releases/tag/b13565) (version de référence : b13565 ; prends le binaire correspondant à ton système et compare son empreinte avec celle publiée par le projet). Ajoute le répertoire du binaire à ton `PATH`. Le serveur du LLM ne doit écouter que sur la boucle locale : pas de mise en ligne publique.

```bash
# Même dossier de travail, trois terminaux. Active .venv pour chaque processus Python.
# 1. Le modèle local écoute sur 8003. L'alias est le nom réservé au client HTTP.
llama-server --host 127.0.0.1 --port 8003 --model models/qwen.gguf \
  --alias qwen-audioops --ctx-size 1024 --threads 4 --n-gpu-layers 0
# 2. Whisper charge les poids AVANT d'accepter une requête.
STT_BACKEND=whisper STT_MODEL="$PWD/models/whisper" STT_LANGUAGE=fr \
  python -m uvicorn services.stt:app --port 8001
# 3. Le processeur appelle le serveur sur 8003 et valide le format de la réponse.
LLM_LOCAL_URL=http://127.0.0.1:8003/v1 LLM_LOCAL_MODEL=qwen-audioops LLM_JSON_MODE=1 \
  python -m uvicorn services.processor:app --port 8002
```

Dans un quatrième terminal :

```bash
curl -fsS http://127.0.0.1:8003/v1/models
curl -fsS http://127.0.0.1:8001/healthz
python scripts/chain.py fixtures/reference-fr.wav --expect-backend whisper
```

Vérifie trois choses : le modèle affiché est `qwen-audioops`, le backend est `whisper`, le JSON final contient un résumé et une liste d’actions. Vérifie aussi le sens des actions contre le vocal : **un JSON valide ne prouve pas une synthèse fidèle**. Si la sortie ne convient pas, ajuste le prompt et conserve la validation du format. Qwen n’est pas imposé par le code : un autre serveur local qui implémente `/v1/chat/completions` se configure avec les mêmes variables. Sur un serveur qui ne gère pas le mode JSON, retire `LLM_JSON_MODE` mais conserve la réponse structurée exigée par l’API.

### Reconstruire sans vidéo (exercice de transfert)

1. Dessine les trois ports. Pour chaque flèche, écris ce que contient le corps de la requête.
2. Arrête le service de transcription. Prédis ce qui se passe si tu appelles directement le processeur avec du texte. Vérifie.
3. Redémarre la transcription puis arrête le serveur du LLM. Prédis le résultat de la chaîne. Vérifie que le STT reste disponible et que seul le traitement renvoie 502.
4. Redémarre le LLM et rejoue la même requête. Explique à voix haute, sans jargon, pourquoi on ne corrige pas un 502 par un changement du format WAV.

### Test réel en une commande

Après installation et téléchargement, `bash scripts/local-real.sh` prépare les trois services sur les ports 18011 à 18013, vérifie le modèle local, exécute le même trajet et provoque un 502 en coupant uniquement le LLM. Ce script libère ses propres processus. La validation automatique vérifie les mots de référence ; relis aussi le sens du résumé et les éventuels ajouts du modèle.

## Repères pour suivre la formation

| Chapitre | À ouvrir pendant la vidéo | Contrôle indépendant |
|---|---|---|
| 14 · Clone vierge | `requirements-test.txt`, `test_services.py` | `python -m pytest -q`, puis `bash scripts/local-fixture.sh`. Le 502 final est attendu, et `fixture` ne parle pas de reconnaissance vocale. |
| 15 · Moteurs réels | `scripts/local-real.sh`, `services/stt.py`, `services/processor.py` | Regarde le modèle sur 18013, le champ `whisper` et les deux actions. Lance le script avec tes propres fichiers de modèle en local, sans envoyer de voix personnelle à un tiers. |
| 16 · CI et rollback | Le YAML à la racine du dépôt et l’onglet Actions sur GitHub | Lis le run rouge, puis le vert. Explique ce qui était prêt dans chaque cas : conteneur lancé, endpoint disponible, application vérifiée. Le cluster est éphémère. |

Sur le tournage, le paquet Python est parfois installé depuis des roues déjà téléchargées. Pour le parcours standard, utilise l’installation PyPI de la section 1. Certaines attentes sont raccourcies au montage ; aucune réponse ou sortie d’outil n’est simulée pour ces nouveaux chapitres.
