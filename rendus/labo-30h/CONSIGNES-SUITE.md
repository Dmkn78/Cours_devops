Winnie, très bon travail. Claude a relancé tes 32 contrôles sur une copie neuve : tout passe. Les chantiers 0, 1 et 2 sont validés.

Tu as perdu la fin du programme. La voici, réduite à ce qui manque.
AVANT TOUT : copie ce message dans rendus/labo-30h/CONSIGNES-SUITE.md et pousse-le. Tu as le droit, il ne contient rien de personnel. À chaque reprise, relis ce fichier.
Même branche winnie/labo-30h, mêmes règles, même façon de prouver. Garde tout ce que tu as déjà fait.

CHANTIER 3, un complément
Ajoute à AUDIT.md un tableau de 10 affirmations techniques importantes du cours : affirmation, fichier et ligne, source officielle, verdict (juste, imprécis, périmé, faux, non vérifiable), correction.

CHANTIER 4, 10 ateliers en plus de tes 3
Même format que les tiens. 15 à 25 minutes chacun, exemples de finance fictifs.
- Git : 1) premier dépôt propre ; 2) annuler avec restore, revert ou reset, 3 cas ; 3) retrouver un commit perdu avec reflog ; 4) trouver avec bisect le commit fautif parmi 20 ; 5) faux secret commité : le retirer du suivi, expliquer pourquoi l'historique le garde.
- Python : 6) lire 5 messages d'erreur différents ; 7) une classe, des fonctions, des tests, en 3 fichiers ; 8) trouver une boucle fausse d'un cran avec pdb ; 9) nettoyer un CSV avec trous et doublons.
- SQL : 10) exposition par devise avec GROUP BY et HAVING.
Pour chacun : le départ échoue, la solution réussit, une mauvaise réponse crédible échoue avec un message utile, et l'exercice se remet à zéro deux fois de suite à l'identique.

CHANTIER 5, trois ajouts
- Delta, gamma et vega du call, par la formule puis par différences finies. Contrôle pour S=100, K=100, r=5 %, volatilité=20 %, T=1 : delta 0,636831 ; gamma 0,018762 ; vega 37,524035 pour 1,00 de volatilité.
- Courbe à partir de swaps annuels 1 à 4 ans à 2,00 %, 2,50 %, 2,80 %, 3,00 %. Contrôle : 0,980392 ; 0,951698 ; 0,920138 ; 0,887799. Chaque swap d'entrée doit valoir zéro.
- Risque non linéaire : pour des chocs de -20 à +20 sur S, compare le vrai changement de prix à delta, puis à delta et gamma. Un tableau, un graphique, 5 phrases.
Ajoute deux démonstrations en LaTeX, une transformation par ligne : le facteur d'actualisation et le terme en gamma.
Si une valeur de contrôle ne tombe pas, ne l'ajuste pas : cherche l'erreur et dis-le.

CHANTIER 6, passer de 7 à 30 cas
10 en Git et Docker, 10 en Python, 10 en finance de base. Dans chaque cas, l'élève se trompe.
5 critères notés 0, 1 ou 2 : exactitude, erreur repérée, solution pas donnée trop vite, clarté, question utile à la fin.
Le script donne la moyenne et l'écart-type. Pour deux modèles : la différence cas par cas, avec un intervalle à 95 %. Deux modèles identiques doivent donner un intervalle qui contient zéro. Garde ton signalement des échecs critiques, il est très bien.
Réponses fabriquées seulement, dis-le clairement. Aucune API, aucune dépense.

CHANTIER 7
Clone neuf, tout relancer, vérifier 10 sources au hasard, puis réécrire SYNTHESE.md en une page et demie au maximum : utilisable demain, ce qui ne marche pas, non vérifié, tes 5 erreurs les plus utiles, 3 prochaines missions, temps réel par chantier.

RÉSERVE, seulement si tout est fini, dans l'ordre
1. Git Factory : une page HTML sans dépendance qui montre 8 commandes Git comme une usine (dossier, zone de préparation, dépôt local, dépôt distant). Chaque effet est vérifié dans un vrai dépôt.
2. Guide de codage en .md pour une IA : je dicte, elle écrit, je lance, je trouve l'erreur. Pas de solution avant mon deuxième essai. 3 dialogues d'exemple.
3. Étude de 2 pages : bac à sable pour une IA qui utilise un ordinateur. 3 solutions comparées, sources officielles.
4. 6 ateliers : Linux, droits, processus, réseau, HTTP avec curl, API en Python.

Fin au plus tard le 10 janvier 2027. Écris-moi à la fin de chaque chantier, 5 lignes maximum. Commence sans attendre ma réponse.