# AudioOps · Cours DevOps

Construire deux microservices pour passer d’un vocal à une synthèse JSON. Ce cours s’adresse à un débutant et explique le rôle des outils avant les commandes.

- [Ouvrir la leçon et ses vidéos](https://dmkn78.github.io/Cours_devops/) une fois GitHub Pages activé.
- [Code du laboratoire](code/) : API FastAPI, tests, collection Bruno et configuration du socle audio.
- [Guide de reconstruction](docs/guide.pdf) et [archive du code](docs/sources.zip).

## Lire le site en local

```bash
python3 -m http.server 8080 --directory docs
```

Ouvrir `http://localhost:8080/`. Pour GitHub Pages : **Settings → Pages → Deploy from a branch → main → /docs → Save**. Les données dont le lecteur a besoin sont dans `docs/`. Il n’y a ni backend à héberger, ni mot de passe à configurer.

## Portée de la démonstration

Les vidéos couvrent Git, Swagger et le trajet HTTP avec des doublures, dont une panne provoquée. Docker, Compose, GitHub Actions et Kubernetes sont présentés avec des fichiers écrits et des étapes non exécutées. Rien ici ne prouve un déploiement complet ni un passage de bout en bout avec deux moteurs réels.
