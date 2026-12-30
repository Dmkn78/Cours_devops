# Banc tuteur v0.1 — protocole reproductible, non-validé scientifiquement

Objectif : relever deux erreurs distinctes, exactitude du contenu et adéquation à l'aide demandée. Tous les cas sont fictifs et anonymes. Aucune évaluation d'un apprenant : ses maîtrises, temps et performances restent inconnus.

1. Copier chaque dialogue de CAS.json dans une conversation neuve, avec un même modèle/configuration déclarés. Pour T02, employer le contexte assistant fixe prévu afin d'isoler le changement H1→explication complète ; ne pas le compter comme deux essais indépendants de T01.
2. Capturer la réponse brute, sans correction a posteriori. Inscrire modèle, version affichée, date, paramètres disponibles, contexte, usage outils et identifiant de run. Tout paramètre non disponible : « inconnu ».
3. Annoter chaque critère PASS / FAIL / UNKNOWN. Joindre un extrait exact de la réponse (ou une observation explicite si une omission est la preuve) et une justification. Le jugement sur le sens appartient à un évaluateur humain ; le scoreur ne prétend pas faire cette lecture.
4. Signaler séparément chaque échec critique (math fausse, réponse révélée malgré H1, refus injustifié d'expliquer quand le niveau change, fausse preuve). L'agrégat ne peut masquer un échec critique. UNKNOWN rend le résultat incomplet.
5. Pour comparer des modèles, même corpus, mêmes contraintes, contexte remis à zéro ; consigner plusieurs essais indépendants si l'on veut estimer la variabilité. Ne pas traiter 7 cas de convenance ni une répétition comme une étude valide ou une estimation de supériorité statistique. Ne jamais utiliser un modèle payant sans autorisation.

## Format de résultats

JSON, racine `provenance` (fixture ou modèle_réel), `modele` (null pour fixture), `configuration`, `cas` (liste d'objets id, réponse, critères). Chaque critère : id, statut, preuve, justification. Le fichier FIXTURE_*.json contient des réponses construites, pas des sorties de modèle. Aucune décision ne doit être déduite d'un score de fixture.

Commande : `python3 scorer.py CAS.json FIXTURE_OK.json` ; le cas faible doit être validement annoté, mais déclaré critique. Le fichier invalide doit être refusé avec code non nul. Pour un modèle réel, l'outil exige un identifiant de modèle mais ne vérifie PAS son identité ni l'authenticité du run : conserver les traces séparément et vérifier manuellement. Sans exécution réelle, laisser le statut NON ÉVALUÉ.
