# AudioOps · Cours DevOps
Deux services : un WAV entre dans l’API de transcription, son texte entre dans l’API de traitement, un résultat JSON en sort. Le but : refaire le trajet seul, puis être capable de localiser une panne.

**[Ouvrir la formation, ses vidéos et exercices](https://dmkn78.github.io/Cours_devops/docs/)** · [Audit initial](audit/) · [Journal des corrections](audit/corrections.md)

## 1. Démarrer depuis un clone vide
Il te faut Git, Bash (Linux/macOS ou WSL), Python 3.12 et curl. Pas besoin de Docker, de modèle ou de compte d’API pour ce premier test. Une connexion PyPI est nécessaire à l’installation.

```bash
git clone https://github.com/Dmkn78/Cours_devops.git
cd Cours_devops/code/Atelier_audio_precedent/Code_du_tutoriel
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-test.txt
python -m pytest -q
bash scripts/local-fixture.sh
```

Tu dois voir des tests au vert, un JSON marqué `backend=fixture` et un `HTTP 502 confirmé` quand le script arrête sa doublure de LLM. La doublure renvoie une phrase connue : c’est un test de trajet, pas une transcription.

## 2. Choisir la prochaine manipulation
- **Les deux moteurs réels** : [méthode et contrôles](code/Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md#refaire-le-test-avec-deux-moteurs-pas-à-pas). Whisper large-v3-turbo et un serveur LLM local, sans API payante et sans audio personnel.
- **Explorer une API** : [lab séparé Git, Swagger, Bruno et Prometheus](code/AudioOps/REPRODUIRE.md). Ne mélange pas ses ports avec ceux de la chaîne audio.
- **Industrialiser en laboratoire** : voir le [workflow CI](.github/workflows/atelier.yml) et les [exécutions GitHub](https://github.com/Dmkn78/Cours_devops/actions). Un test HTTP en cluster privé et un déploiement public de la page HTML ne prouvent pas qu’un service d’IA est déployé en ligne.
- **Lire l’atelier localement** : à la racine du clone, `python3 -m http.server 8080 --directory docs --bind 127.0.0.1`, puis ouvre `http://127.0.0.1:8080/`.

Le [ZIP](docs/sources.zip), le [PDF](docs/guide.pdf) et le montage historique conservent le contexte de tournage. Pour les commandes actuelles, suis ce README et le guide dans `code/`. Pas de données personnelles ni de poids de modèles dans le dépôt.
