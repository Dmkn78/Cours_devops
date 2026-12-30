# Journal d’exécution

- 30/12/2026 : initialisation. Point de départ main : `86d90aa5eee295caba6eb4b73307a819c8d4bd34`. Branche distincte, aucun autre fichier modifié. Les résultats restent à établir.

- 30/12/2026, 17 h 06–09 Paris — chantier 0. Ressources et versions mesurées, quatre HTTP 200. Chromium système absent malgré le launcher, binaire headless existant réutilisé ; DOM réel local et HTTP OK (retours 0). Xvfb a échoué avec les sockets locaux (retour 1). Fichiers et outil du précédent jour présents, processus heartbeat absent après fin de commande. Native cloud : 1363 × 936, zoom non démontré, défilement 187 px. Aucun changement de site, aucun login. 
- Contrôle négatif du rapport (ligne Python volontairement supprimée) : `python3.12 0-machine/verifier_capacites.py <copie incomplète>` → ÉCHEC : lignes absentes ou incomplètes : Python, rc=1.
- Contrôle positif : `python3.12 0-machine/verifier_capacites.py` → OK : 25 capacités documentées, commande et résultat présents., rc=0. C'est un contrôle de complétude, pas une réexécution des ressources matérielles.
- Reprise programmée quotidiennement sur plusieurs créneaux, jusqu'au 10 janvier inclus, à arrêter plus tôt si le programme est achevé.
- 30/12, 17 h 11 — chantier 1A. Documentation CLI, JSON Canvas 1.0, Bases YAML et Quartz 5 lues. Hypothèse Quartz : Node 24 et npm compatibles avec prérequis, build statique local depuis source officielle avec cache npm isolé.
- Quartz clone officiel SHA 260c208ebbb402fa1a70fb4122f9cc87ed943498 (5.6.0), npm ci 352 paquets en 2 min, rc=0. /usr/bin/time absent : premier appel build n'a pas démarré (127). Hypothèse suivante : utiliser time intégré à bash. Configuration de test distincte, analytics désactivées, sortie locale hors des fichiers à publier.
- Quartz build hors ligne : rc=0, 130 fichiers Markdown, 527 fichiers générés, 40,49 s réelles. AVERTISSEMENT : pas de dates Git pour les notes hors dépôt. La sortie ne sera pas publiée.

- verifier_coffre.py : rc=1

```text
Accueil.md : lien cassé ou ambigu [[inexistante]]
ÉCHEC : 1 erreur(s)
```

- verifier_coffre.py : rc=0

```text
OK : liens, propriétés, sources, longueur, Canvas et Bases (structure seulement).
```

- revision_du_jour.py : rc=1

```text
Traceback (most recent call last):
    main()
    jour=date.today(); etat=charger(args.etat,ids,jour); ds=dues(etat,ids,jour)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: boîte invalide : Q01
```

- revision_du_jour.py : rc=0

```text
1 dues ; au plus 10 aujourd’hui ; 0 reportées.

# Q01 — Dépôt Git

Réponds sans ouvrir la correction. Après git init puis modification de pricer.py, peux-tu retrouver une ancienne version ?
Réponds à voix haute ou sur papier ; Entrée pour révéler. Réponse (à ouvrir après avoir répondu)
> Non. Il faut d’abord enregistrer une version par un commit.
Correct sans aide ? [o/n] 
```

- nouvelle_erreur.py : rc=1

```text
Ne saisis ni donnée personnelle ni secret destiné à un dépôt public.
Titre : Commande et message exact : Cause : Réparation : Traceback (most recent call last):
    main()
    print(creer(args.coffre,*vals).name)
          ^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: Titre ambigu, utiliser des lettres, chiffres et espaces.
```

- nouvelle_erreur.py : rc=0

```text
Ne saisis ni donnée personnelle ni secret destiné à un dépôt public.
Titre : Commande et message exact : Cause : Réparation : Erreur-Prix absent.md
```
- 30/12, 17 h 18–20 — 40 notions/60 questions/23 erreurs dont 18 reproduites. `python3.12 -m unittest discover -s 1-obsidian/outils -p 'test_*.py' -v` : 6 tests OK (0,466 s). Quartz sur localhost, screenshot PNG 1280 × 900 ouvert : fraction, tableau et Mermaid lisibles ; rc=0. Aucun rendu natif .base/.canvas.
- Simulation 60 j : tirages déterministes sept oui et trois non mélangés par bloc de dix réponses, 501 réponses traitées ; 32 jours dépassent dix dues, retard maximal 50 au premier jour, nul au jour 60. Les questions non traitées restent dues.
- Essais Python : 200/2000/10000 notes, 0,214/1,856/9,886 s, rc=0. Renommage conteneur : 7 liens cassés + 1 orpheline, restauration rc=0. Accent, apostrophe, espace et alias rc=0 ; dièse rc=1. Conflits Git Markdown/Canvas reproduits et résolus localement, rc=0 après fusion ; JSON relisible.
