# Trois voies pour un coffre de notes

| Voie | Manipulation réelle | Résultat et limite |
|---|---|---|
| Obsidian natif | `Xvfb :77 -screen 0 1600x900x24 -nolisten tcp` (binaire local déjà présent) | rc=1 : « Cannot establish any listening sockets - Make sure an X server isn't already running ». Pas de DISPLAY. Le CLI exige l'application ouverte ; `unresolved`, `orphans`, `backlinks`, `properties`, `bases`, `base:query`, `dev:screenshot` non exécutés. Aucun contournement. |
| Quartz | clone officiel 5.6.0, `npm ci --cache ../npm-cache --no-audit --no-fund`, `node quartz/bootstrap-cli.mjs build --directory ../quartz-content --output ../quartz-public --offline` | 130 Markdown, 527 fichiers en 40,49 s, rc=0. Serveur HTTP local 127.0.0.1 et Chromium headless : capture de 1280 × 900. La fraction, le tableau et Mermaid sont visibles. Pas de publication du site. |
| Fichiers seuls | `python3.12 outils/verifier_coffre.py` | rc=0 sur le coffre réel, rc=1 sur copie avec lien absent ; 6 tests unitaires OK. Structure, pas exécution native. |

Documentation officielle : [CLI](https://obsidian.md/help/cli), [Canvas 1.0](https://jsoncanvas.org/spec/1.0/), [Bases](https://obsidian.md/help/bases/syntax), [Quartz](https://quartz.jzhao.xyz/). Lues le 30/12/2026. **Les .canvas et .base sont non vérifiés dans l'application**, même si leur structure est lisible. Le tableau Questions est une vue manuelle du statut, pas une vue dynamique du fichier JSON de révision.

## Utilisation minimale

- Ouvrir `coffre/Accueil.md` dans un éditeur ou, sur une machine où il fonctionne, dans Obsidian.
- Depuis ce dossier : `python3.12 -m pip install -r outils/requirements.txt` dans un environnement virtuel personnel, puis `python3.12 outils/verifier_coffre.py`. Aucun paquet à télécharger chaque jour.
- `python3.12 outils/revision_du_jour.py` pose les questions et conserve l'état dans revision.json (exclu du suivi Git). Après réflexion, Entrée révèle la réponse ; o/n évalue une réponse faite sans aide.
- `python3.12 outils/nouvelle_erreur.py chemin/vers/coffre-prive` demande quatre réponses, crée la note et le lien retour dans Parcours. Ne jamais pousser les données personnelles ou secrets.
- Le coffre se copie et s'ouvre sans Quartz. Quartz n'est utile que pour lire les leçons dans un site généré ; la révision reste une action locale.
