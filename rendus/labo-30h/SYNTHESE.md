# Labo 30h — Synthèse des chantiers 0–7 (30/12/2026)

**Utilisable demain.** Les chantiers 0–2 ont été validés par Claude et par l'utilisateur. Les compléments 3–7 sont publiés. Le clone neuf de la branche a réussi les 49 contrôles (dont départs faux et resets) ; les 6 Pytest du cours, le trajet HTTP fixture/502 et le diff du manifeste ont été rejoués. Dix sources tirées au hasard ont été retrouvées ([relecture](RELECTURE-SOURCES.md)). Aucun nouveau moteur réel ni cluster n'a été exécuté.

### Séance de 45 minutes

1. [Verdict Obsidian](1-obsidian/VERDICT.md) : garder Markdown et rappel actif, 40 notions/60 questions/23 erreurs ; vérifier en usage si l'entretien tient sous deux minutes.
2. Choisir un [atelier](4-ateliers/COMPLEMENTS.md) : 5 min prédire, 15–25 min taper et réparer, 10 min expliquer sans support, reste pour une erreur utile. Treize ateliers au total. Ne lire le corrigé qu'après une tentative.
3. Pour la finance, [grecs](5-finance/03-grecs/EXERCICE.md), [swaps](5-finance/04-swaps/EXERCICE.md) puis [risque](5-finance/05-risque/ANALYSE.md). Toutes les valeurs repères tombent à six décimales ; 41 chocs sont vérifiés.

### Ce qui marche, ne marche pas, reste non vérifié

Git, Python, SQLite, fichiers persistants entre certaines sessions, captures publiques et localhost : preuves disponibles. Audit technique : 10 affirmations sourcées (5 justes, 4 imprécises, 1 périmée pour la CI actuelle). Bureau natif intégral, moteur Docker et Obsidian natif non démontrés ; Quartz 10 000 notes n'a pas terminé dans les délais essayés. Transcription/LLM locaux et cluster non rejoués ; TeX source livré, compilation bloquée. Banc tuteur : 30 cas, cinq critères, moyennes et intervalle apparié testés sur réponses fabriquées uniquement. Aucun score de modèle réel, aucune maîtrise d'apprenant mesurée.

### Cinq erreurs utiles

- PNG tronqué : vérifier le décodage complet, pas seulement la présence du fichier.
- Premier commit bisect : le texte de sortie varie ; vérifier le SHA et le code retour.
- Git ignore : un fichier suivi reste indexé et son ancien commit le conserve.
- SQL : filtrer avant agrégation supprime les couvertures ; net par devise puis HAVING.
- Finance : taux swap ≠ taux zéro, et vega pour 1,00 ≠ vega pour 1 point ; contrôle indépendant et unités.

### Temps observés et prochaines missions

Durées murales approximatives, relevées des horodatages de démarrage, checkpoints et fins (Paris, 30/12), pas un chronométrage CPU ou d'apprentissage. Les pauses longues entre reprises sont exclues ; les interruptions à l'intérieur d'une fenêtre peuvent rester incluses.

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

Prochaines missions, dans l'ordre : **Git Factory** avec vérification d'effets réels ; **guide de codage IA** (dictée, exécution, erreur, deuxième essai) ; **étude de trois bacs à sable**. Les six ateliers système viennent ensuite. Aucun achat ni compte requis.
