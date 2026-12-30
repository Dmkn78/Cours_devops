# Labo 30 h — bilan intermédiaire et chemin d'apprentissage

**30 décembre 2026.** Les huit chantiers ont reçu un résultat ou un travail partiel. Les chantiers 0–3 ont des preuves publiées ; les ateliers, la finance et le banc LLM sont utilisables mais leur conformité à toutes les sous-exigences exactes reste non vérifiée. Le message original complet est temporairement inaccessible dans l'historique ; seul son début, son sommaire et les consignes de reprise sont récupérables. Ne pas transformer ce bilan en déclaration de complétude. La réserve n'est pas commencée.

## 1. Trois ressources à regarder, dans cet ordre

1. [Verdict Obsidian](1-obsidian/VERDICT.md) : choisir un outil seulement s'il facilite la révision active, et non le rangement. Le coffre et le script de révision sont utilisables comme Markdown.
2. [Atelier Git : conflit réel](4-ateliers/01-git/EXERCICE.md) : prédire, exécuter, observer le conflit, réparer, vérifier. Enchaîner [Python](4-ateliers/02-python/EXERCICE.md) puis [SQL](4-ateliers/03-sql/EXERCICE.md) sur des données fictives.
3. [Audit du cours](3-verification-cours/AUDIT.md) : voir ce que démontrent les 16 clips et ce qu'ils ne démontrent pas. Puis [pricer](5-finance/01-pricer/EXERCICE.md) et [courbe](5-finance/02-courbe/EXERCICE.md) pour passer de l'outil au problème quantitatif.

Les corrigés sont séparés. Une séance de 45 min : 8 min observer une preuve ciblée, 25 min refaire un seul atelier, 10 min expliquer sans support ce qui a cassé et pourquoi, 2 min consigner une seule erreur utile. C'est une proposition opérationnelle ; aucun temps d'apprentissage personnel n'a été mesuré.

## 2. Obsidian : réponse honnête

Commencer par Markdown + rappel actif. 40 notions, 60 questions, 23 entrées erreur, un Canvas et trois Bases ont passé les contrôles de structure et de population. Les tests de révision simulent des choix d'état, ils ne prouvent pas qu'un apprenant les conserverait en mémoire. L'interface Obsidian native n'a pas été validée ici ; Quartz a rendu le petit coffre mais la construction de 10 000 notes n'a pas terminé dans les délais essayés. Le plafond de deux minutes d'entretien quotidien reste une condition d'usage personnel, non une mesure sur l'utilisateur. Si ce plafond n'est pas tenable, garder les exercices et abandonner l'usine de notes.

## 3. Ce que la machine sait effectivement faire

| Acquis avec preuve | Limites constatées |
|---|---|
| Terminal, Git local, Python, tests, installation Python locale ; fichiers conservés entre sessions | Pas de garantie pour les processus en arrière-plan ni après réinitialisation de la VM |
| Chromium headless sur fichier local et localhost ; cloud browser public, captures de zones observées | Chromium système absent, Xvfb bloque, pas de capture native plein bureau validée |
| Six leçons publiques, 40 PNG, rectangles contrôlés, décodage PNG positif/négatif | Captures par étapes, pas micro/vidéo complète de bureau ni logs GitHub authentifiés |
| Clone neuf du cours, 6 Pytest, fixture HTTP, 502 attendu, manifeste de référence ; site local en deux tailles | Aucun nouveau run du cluster, moteur Docker, whisper ou LLM réel ; captures historiques ≠ exécution nouvelle |
| Git, Python, SQL : erreurs réelles locales puis réparation ; pricer et courbe : erreurs silencieuses détectées | Modèles financiers pédagogiques, pas de prix de marché ni de système de production |
| Scoreur de tuteur : 7 dialogues fictifs, 18 critères, cas contradictoires contrôlés | Aucun modèle réellement évalué ; aucune preuve de maîtrise ou comparaison scientifique |

Le détail matériel est dans [CAPACITES.md](0-machine/CAPACITES.md).

## 4. Relecture reproductible

Le commit `8dc6d9af73f747e2db39d465fd7f360b6bcb4107` a été récupéré par Git et extrait dans un répertoire neuf (lecture seule du dépôt réel). La comparaison contre main `86d90aa5eee295caba6eb4b73307a819c8d4bd34` donne 287 nouveaux/modifiés, tous dans `rendus/labo-30h/`. Taille 27 407 384 octets ; plus gros fichier 733 323 octets ; sous les plafonds 100 Mo et 10 Mo/fichier. Scanner de motifs de secrets textuels : aucun résultat selon les motifs testés (pas de garantie exhaustive). Les captures ont été inspectées lors de leurs chantiers, pas de nouvelle recherche de données privées.

`python3 verifier_labo.py` : 32 commandes ou contrôles exécutés sur copie neuve, tous les codes attendus, dont cas négatifs ; le vérificateur global lui-même refuse le rapport machine amputé (rc=1). Ce script requiert Python, Git, PyYAML et Pillow ; il ne réinstalle pas d'outils, ne publie rien et ne rejoue pas les moteurs, le cluster, les sites publics ni les observations vidéo historiques. Tous les essais qui mutent des données utilisent un dossier temporaire. Voir les preuves locales de chaque chantier pour le détail ; un contrôle de document ne prouve pas une nouvelle capacité matérielle.

## 5. Reste à faire

- Réconcilier impérativement les chantiers 4–7 et la réserve avec le programme original complet dès qu'il redevient accessible. Les trois ateliers fondamentaux, deux exercices finance et le banc de tuteur constituent un résultat partiel utile, non une complétude certifiée.
- Ne pas déclencher des appels payants, connecter un compte ou simuler une exécution réelle manquante pour améliorer un score.
- Le planning de reprise reste actif jusqu'à résolution ou date limite du 10 janvier 2027 ; la réserve n'est pas ouverte tant que les chantiers précédents restent partiels.
