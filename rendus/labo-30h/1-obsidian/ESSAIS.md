# Essais du coffre, 30 décembre 2026

Les tests s'exécutent dans des dossiers temporaires. Pas de coffre fabriqué ni de site produit dans le Git public. Python 3.12.16 ; Quartz 5.6.0 ; VM de ce labo, pas un ordinateur représentatif de tous les utilisateurs.

## Taille et temps

`python3.12 essais/essais_coffre.py` fabrique des notes à deux liens chacune. La mesure inclut le lancement du vérificateur, pas la génération des fichiers. Pour Quartz : même générateur et un index supplémentaire ; commande `time -p timeout 180 node quartz/bootstrap-cli.mjs build --directory <coffre> --output <sortie> --offline`. Configuration de Quartz par défaut, analytics null, hôte localhost, ressources locales. Les builds incluent le coût de production du site et de ses images ; ne pas comparer leur fonction au simple contrôle structurel.

| Notes synthétiques | Python (s) | Quartz (s, + 1 index) | Résultat |
|---:|---:|---:|---|
| 200 | 0,214 | 38,83 | deux rc=0 |
| 2 000 | 1,856 | 133,04 | deux rc=0 |
| 10 000 | 9,886 | 181,80 (arrêt à 180 s) | Python rc=0, Quartz rc=124 ; sortie incomplète |

La sortie de 10 000 notes n’est pas déclarée valide : 10 001 fichiers Markdown analysés, émission interrompue, 15 617 fichiers seulement observés. Deuxième essai : sans le plugin officiel og-image, plafond 240 s, rc=124 à 243,12 s ; analyse 37 s, émission annoncée de 20 153 fichiers, mais pas de fin de processus avec rc=0. L’hypothèse des images sociales seules ne suffit pas. Configuration originale restaurée. Pas de temps de build complet à 10 000.

## Manipulations

| Essai | Résultat réel |
|---|---|
| Renommer une note fréquente | conteneur → Nouveau. 7 liens cassés, 1 orpheline, rc=1 en 0,736 s ; ancien nom restauré rc=0 en 0,805 s. |
| Accents, apostrophes, espaces et alias | L'été à Paris.md avec alias : 0,259 s, rc=0. Renommée en L'été # Paris.md : 4 anomalies, rc=1 en 0,730 s ; # ambigu avec un fragment de titre. |
| Alias et titre | `test_alias_et_titre` : alias et titre réel OK ; titre absent détecté. |
| Conflit de Markdown | `git merge` rc=1, CONFLICT (content): Merge conflict in note.md. Les deux valeurs concurrentes sont 3 % et 4 %. Résolution explicite en deux scénarios, commit et état propre ; 0,052 s. |
| Conflit de Canvas | Même erreur de merge ; deux contenus de nœud A et B. Remplacement par un champ text « A et B », `json.loads` OK, git status propre ; 0,036 s. Rendu natif non vérifié. |
| Fraction, tableau, Mermaid | Build Quartz du coffre, 130 Markdown en 40,49 s ; Chrome headless local HTTP, PNG 1280 × 900 ouvert et inspecté, fraction P=100/1,05, tableau Prix/Taux et flèche Code → Test visibles. Voir [quartz.png](essais/quartz.png). Pas de contrôle d'Obsidian natif. |

### Simulation de révision

`python3.12 outils/revision_du_jour.py --simuler` : [60 jours](simulation-60j.csv), 60 questions initiales, graine 30. Blocs de dix réponses contenant exactement sept positives et trois négatives, mélangés ; un bloc final peut être incomplet. 501 réponses traitées, 32 jours dépassent dix dues. Maximum de retard : 50 au jour 1. Au jour 60 : 4 dues, 4 traitées, 0 retard. Les échéances passées restent dues, aucune question n'est éliminée. Cet essai ne mesure pas la mémoire réelle d'un élève.

### Preuve contradictoire

Six tests unitaires OK (0,466 s). Scripts en CLI testés sur cas correct et faux : vérification lien inexistant rc=1/normal rc=0 ; révision boîte invalide rc=1/normal rc=0 ; création titre interdit rc=1/normal rc=0. Vérification population note absente rc=1 / coffre complet rc=0. Sorties dans JOURNAL.md.

