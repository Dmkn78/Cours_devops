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
docker compose up --build -d
docker compose ps
bash scripts/smoke.sh
docker compose down
```
Le workflow GitHub Actions est manuel. Le fichier `k8s/generate.py` produit le manifeste JSON (objet `List`). Dans le cluster kind de l’épisode 8, pour réutiliser le client, ouvre deux terminaux :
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
