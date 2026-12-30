# Correction

Lire avec DictReader, valider chaque champ et convertir quantité en int, prix en Decimal, puis mémoriser les ids déjà vus et leurs données. Garder T1, T3 et T5 ; rejeter les numéros 3 et 6 (champs manquants) ; ignorer le doublon identique T1. Si le même id réapparaît avec des valeurs différentes, le protocole fictif conserve la première version et signale la ligne contradictoire : dans une vraie chaîne il faudrait la réconcilier avec la source, pas inventer une donnée. Le second jeu de test exerce aussi le conflit, le prix NaN et une ligne tronquée.
