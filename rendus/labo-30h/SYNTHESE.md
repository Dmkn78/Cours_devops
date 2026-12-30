# Labo 30h — Synthèse des chantiers 0–7 (30/12/2026)

**Utilisable demain.** Chantiers 0–2 validés par Claude et l’utilisateur. Compléments 3–7 publiés : 49 contrôles sur clone neuf, 6 Pytest, HTTP fixture/502, manifeste et [10 sources tirées au hasard](RELECTURE-SOURCES.md) revérifiés.

### Séance de 45 minutes

1. [Verdict Obsidian](1-obsidian/VERDICT.md) : garder Markdown et rappel actif, 40 notions/60 questions/23 erreurs ; vérifier en usage si l'entretien tient sous deux minutes.
2. Choisir un [atelier](4-ateliers/COMPLEMENTS.md) : 5 min prédire, 15–25 min taper et réparer, 10 min expliquer sans support, reste pour une erreur utile. Treize ateliers au total. Ne lire le corrigé qu'après une tentative.
3. Pour la finance, [grecs](5-finance/03-grecs/EXERCICE.md), [swaps](5-finance/04-swaps/EXERCICE.md) puis [risque](5-finance/05-risque/ANALYSE.md). Toutes les valeurs repères tombent à six décimales ; 41 chocs sont vérifiés.

### Ce qui marche, ne marche pas, reste non vérifié

Git, Python, SQLite, captures publiques, localhost prouvés ; persistance fichiers entre certaines sessions. Audit : 5 affirmations justes, 4 imprécises, 1 périmée. Bureau natif, moteur Docker et Obsidian natif non démontrés ; Quartz 10 000 notes hors délai. Moteurs réels et cluster non rejoués ; TeX livré, compilation bloquée. Banc tuteur : 30 cas, cinq critères, statistiques sur réponses fabriquées uniquement.

### Cinq erreurs utiles

- PNG tronqué : vérifier le décodage complet, pas seulement la présence du fichier.
- Premier commit bisect : le texte de sortie varie ; vérifier le SHA et le code retour.
- Git ignore : un fichier suivi reste indexé et son ancien commit le conserve.
- SQL : filtrer avant agrégation supprime les couvertures ; net par devise puis HAVING.
- Finance : taux swap ≠ taux zéro, et vega pour 1,00 ≠ vega pour 1 point ; contrôle indépendant et unités.

### Temps observés et prochaines missions

Durées murales observées (Paris, 30/12), arrondies ; pauses entre reprises exclues, interruptions internes possibles. Ni temps CPU ni temps d’apprentissage.

| Chantier | Fenêtres observées | Durée indicative |
|---|---|---:|
| 0 Machine | 17:05–17:10 | 5 min |
| 1 Obsidian | 17:10–17:30 | 20 min |
| 2 Captures | 17:30–18:06 | 36 min |
| 3 Audit | 18:06–18:20 ; 21:56–22:00 | 18 min |
| 4 Ateliers | 18:20–18:25 ; 20:04–20:06 ; 22:00–22:05 | 12 min |
| 5 Finance | 20:06–20:08 ; 22:05–22:09 | 6 min |
| 6 Banc LLM | 20:08–20:10 ; 22:09–22:12 | 5 min |
| 7 Relecture | 20:10–20:12 ; 22:12–22:15 | 5 min |

Relecture finale sur clone neuf : 51 contrôles au vert, main inchangée. Réserve terminée : [Git Factory](reserve/01-git-factory/GIT-FACTORY.html), [guide IA](reserve/02-guide-ia/GUIDE-CODAGE-IA.md), [étude sandbox](reserve/03-sandbox/ETUDE.md) et [six ateliers système](reserve/04-systeme/README.md).
**Trois prochaines missions d'apprentissage** : (1) refaire une API de valorisation fictive sans corrigé ; (2) dérouler Docker → CI sur une machine de laboratoire autorisée et mesurer les preuves ; (3) faire passer le banc tuteur à un modèle que l'utilisateur choisit, sans paiement ni inférence de maîtrise.
