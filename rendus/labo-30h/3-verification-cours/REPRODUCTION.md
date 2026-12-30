# Reproduction sur clone neuf : 30 décembre 2026

Révision de main lue, pas modifiée : `86d90aa5eee295caba6eb4b73307a819c8d4bd34`. Clone neuf dans un répertoire de travail distinct ; aucun environnement installé globalement.

| Action | Résultat observé |
|---|---|
| `python3.12 -m venv .venv` et installation `requirements-test.txt` depuis PyPI | Installation réussie ; directes épinglées, transitives non verrouillées. |
| `.venv/bin/python -m pytest -q` (tutoriel audio) | 3 passed, 1 warning (dépréciation anyio.BlockingPortal). |
| `PATH="$PWD/.venv/bin:$PATH" bash scripts/local-fixture.sh` | rc=0 ; 3 réponses health, JSON de doublure, 502 lors de l'arrêt du LLM. |
| Pytest dans code/AudioOps, avec les mêmes quatre versions directes | 3 passed, 1 warning ; test 200 et 422 compris. |
| `python k8s/generate.py \| diff -u k8s/atelier.json -` | rc=0, aucune différence. Ne prouve pas l'acceptation par un cluster. |
| `bash scripts/local-real.sh` sans poids | rc=2, « Poids manquants. Lance bash scripts/fetch-models.sh (voir le guide). » Pas de nouvelle inférence. |
| `command -v docker; command -v kind; command -v kubectl; command -v llama-server` | Aucun de ces exécutables sur PATH ; déploiement non rejoué. |

Sortie de la chaîne HTTP (retest après reprise) :

```json
{"ok":true,"backend":"fixture"}
{"ok":true}
{"ok":true,"backend":"fixture"}
{
  "transcription": {"text":"Vérifier les chiffres demain.","backend":"fixture"},
  "résultat": {"summary":"Vérifier les chiffres demain.","actions":[]}
}
```

Message final : `Panne modèle : HTTP 502 confirmé`. L'audio de fixture ne constitue pas de reconnaissance vocale.

## Échantillonnage

Depuis ce dossier, avec Python 3.12, Pillow, FFmpeg et FFprobe :
`python3.12 auditer_videos.py /chemin/clone /chemin/sortie-temporaire`.
Le script extrait une image toutes les cinq secondes et génère des planches de 12 images. Pour cette révision : 16 clips et 174 images, toutes les planches inspectées. Image supplémentaire à 68,5 s du clip 02 pour vérifier le 422 qui survient après le dernier échantillon régulier. Captures originales non republiées : elles peuvent contenir des chemins de machine et ne sont pas nécessaires pour reproduire le contrôle. Le script ne prétend pas prouver l'authenticité d'une sortie historique ni avoir écouté la narration.

## Site local : deux tailles et deux cas

`python3.12 verifier_site.py /chemin/clone --chromium /chemin/chromium-headless-shell` (Playwright et Chromium nécessaires).

Chromium système : rc=1, `exec: /usr/lib/chromium/chromium: not found` (limite déjà constatée au chantier 0). Reprise avec le headless-shell extrait pour ce laboratoire :
- 1280px : 16 chapitres, métadonnées et pistes contrôlées ; aucun overflow ni erreur JS.
- 390px : 16 chapitres, métadonnées et pistes contrôlées ; aucun overflow ni erreur JS.
- Copie locale du sommaire amputée de son dernier chapitre : AssertionError, `buttons.count()==16`, rc=1. Original intact.

Durée cumulée des 16 médias : 838,974 s (13 min 59). Les trois fichiers VTT référencés existent. Les contrôles de sélection et métadonnées ne sont pas un test de lecture complète du son.

## Versions observées

| Outil/dépendance | Version |
|---|---|
| Git | 2.56.1 |
| Python | 3.12.16 |
| curl | 8.14.1 |
| FFmpeg/FFprobe | 7.1.6 |
| Chromium headless-shell extrait | 156.0.8078.159 (mesuré au chantier 0) |
| FastAPI / Uvicorn | 0.115.12 / 0.34.3 |
| Pytest / httpx | 8.4.0 / 0.28.1 |
| Starlette / anyio / Pydantic | 0.46.2 / 4.17.0 / 2.14.4 |
| pip | 26.3 |

Les quatre premières dépendances Python de l'application et des tests sont épinglées ; les transitives peuvent évoluer. Les versions Docker/Compose/kind/kubectl/LLM de la VM ne sont pas renseignées faute de binaire disponible sur PATH ; le workflow impose kind 0.26.0 et kubectl 1.31.4 sur le runner.
