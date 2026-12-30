# Exposition nette par devise, GROUP BY et HAVING (15–20 min)

`python3 atelier.py preparer 10 essai10`. Base SQLite en mémoire contenant des positions fictives. Les valeurs sont exprimées en centimes de la devise indiquée : on ne totalise pas des devises différentes. Produire deux colonnes devise, exposition nette signée et conserver seulement les groupes dont la valeur absolue de l'exposition nette est au moins 5 000 centimes, triés par devise.

Calcule à la main EUR (+8 000, −4 000), USD (+6 000,+2 000), JPY (−7 000,+1 000), CHF (+1 000). Prédit quels groupes dépassent le seuil. Ouvre travail.sql : le filtrage WHERE des positions est-il équivalent au filtrage du total ? Répare avec GROUP BY/HAVING. Test depuis 4-ateliers : `python3 atelier.py verifier 10 essai10`.
