# Refaire les manipulations : Git, Swagger, tests et observabilité

Deux dossiers séparés : **AudioOps** est le lab du nouveau tournage ; **Atelier_audio_precedent** est la chaîne audio à deux services du tournage précédent. Ne mélange pas les environnements ni les ports.

## Installation d’AudioOps

Dans ce dossier, sous Linux/macOS ou WSL :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --port 8129
```

Ouvre http://127.0.0.1:8129/docs. Déplie POST /v1/process → Try it out → Execute. Essaie d’abord `{"text":"Bonjour"}`, puis `{"transcript":"Bonjour"}`. Tu dois obtenir 200, puis 422. La réponse 200 contient `backend=fixture` : c’est un test de contrat, pas un LLM.

Dans un deuxième terminal, retourne à la racine d’AudioOps, active l’environnement, lance `python -m pytest -q`. Essaie de faire échouer le dernier test en remplaçant son attente par 200. Rétablis-la ensuite.

## Git

```bash
git init -b main
git add README.md tickets
git commit -m "OPS-01: préciser le contrat"
git switch -c feat/ops-01-api
git add .gitignore app.py test_app.py requirements.txt
git diff --cached --check
git commit -m "OPS-01: API et tests"
git log --oneline --graph --all
```

Le fichier AudioOps-historique.bundle dans le ZIP peut être cloné avec `git clone -b feat/ops-01-api AudioOps-historique.bundle AudioOps-git`. Il conserve les deux commits filmés. Le dossier source complet du ZIP ajoute les exercices indépendants.

Le ticket Markdown reproduit les critères d’acceptation, sans compte Jira. La branche locale n’est pas une pull request distante.

## Bruno CLI

API démarrée sur 8129, entre dans `bruno` et lance `npx --yes @usebruno/cli@4.4.0 run`. Deux requêtes et deux assertions doivent passer. Cela utilise la CLI, pas l’interface de bureau.

## Observabilité

Si le complément Prometheus est présent, lance dans un premier terminal :

```bash
python -m uvicorn observability:app --port 8130
```

Puis avec un exécutable Prometheus local, dans un autre :

```bash
prometheus --config.file=prometheus.yml --storage.tsdb.path=.prom-data --web.listen-address=127.0.0.1:8190
```

Ouvre http://127.0.0.1:8190/query puis exécute `audioops_http_responses_total`. Appelle http://127.0.0.1:8130/healthz, crée `unavailable.flag`, appelle de nouveau la route trois fois, puis supprime le fichier. Observe que la série 503 reste à trois après le retour de la route à 200. Le laboratoire ne doit pas être exposé publiquement.

## Parcours audio

Pour les deux services audio et LLM, reprends [le guide des deux services](../Atelier_audio_precedent/Code_du_tutoriel/REPRODUIRE.md). Le chemin avec doublures a été exécuté. Les moteurs réels ensemble, Docker, Kubernetes, la passerelle et le déploiement ne sont pas validés par cet atelier.
