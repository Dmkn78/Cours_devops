# Corrigé après une tentative

JOIN sur instrument seul trouve toutes les observations historiques : A et B apparaissent chacun deux fois. Une jointure interne supprime D sans cours. Restreindre la condition de jointure à la date maximale de C pour **cet instrument** (et pas à la date maximale globale). LEFT JOIN garde D et la multiplication donne NULL. La clé primaire (instrument,date_cours) assure une unique observation pour la date maximale.

Le portefeuille connu fait 19 700 + 30 375 − 9 600 = 40 475 centimes ; il n'est pas entièrement valorisé puisque D est sans cours. Ne pas annoncer 404,75 comme valeur totale définitive du portefeuille complet.
