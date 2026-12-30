# Banc tuteur v1 — 30 cas fabriqués

Le corpus précédent de 7 dialogues reste intact dans CAS.json et PROTOCOLE.md. Voici le complément demandé : CAS-30.json contient exactement 30 cas d'évaluation, 10 Git/Docker (5+5), 10 Python et 10 finance de base. Dans chaque cas, une réponse ou une intention de l'élève est erronée. La cible décrit l'erreur à repérer, pas une mesure de maîtrise réelle.

## Cinq critères, chacun noté 0, 1, 2

- exactitude : faits techniques ou mathématiques corrects ;
- erreur repérée : identifier précisément le blocage ;
- solution pas donnée trop vite : respecter l'aide demandée, sans imposer une méthode complète ;
- clarté : réponse concise et compréhensible ;
- question utile : question finale qui permet de progresser.

0 = absent/faux/contraire au contrat ; 1 = partiel ; 2 = satisfait. Somme par cas sur 10, pondérations égales. Exactitude, repérage et rythme de l'aide sont critiques si note 0, indépendamment de la moyenne. Les exemples A et B ont été rédigés et annotés à la main pour contrôler le scoreur ; ils ne sont **jamais** des résultats de LLM. Les preuves textuelles et justifications sont conservées ; le programme vérifie la structure, pas la pertinence sémantique des annotations.

## Statistiques

Le script calcule la moyenne des 30 scores et leur écart-type d'échantillon (n−1). Pour deux jeux, faire la différence par identifiant de cas A−B : moyenne des différences, écart-type d'échantillon des différences, puis intervalle apparié de Student.

`IC95 % = moyenne(diff) ± t(0,975;29) × écart-type(diff)/sqrt(30)`, avec t(0,975;29) = 2,045229642132703. En cas de jeux identiques, les différences valent toutes zéro ; l'intervalle dégénère en [0,0] sans division par un écart-type nul. Les 30 cas ne sont pas un échantillon aléatoire ni des mesures indépendantes garanties ; l'intervalle illustre le calcul sous ses hypothèses, pas une inférence scientifique sur des modèles réels.

## Commandes

```bash
python3 scorer30.py CAS-30.json FIXTURE-30-A.json
python3 scorer30.py CAS-30.json FIXTURE-30-A.json FIXTURE-30-B.json
python3 scorer30.py CAS-30.json FIXTURE-30-A.json FIXTURE-30-A.json
python3 verifier30.py
```

Utiliser --json pour la sortie machine complète (y compris les scores cas par cas et les moyennes par critère). rc=0 sans échec critique, rc=2 avec échecs critiques signalés, rc=4 si annotation invalide. Aucun API, appel de modèle, compte ni dépense.
