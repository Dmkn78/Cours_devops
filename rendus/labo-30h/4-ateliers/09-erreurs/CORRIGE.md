# Correction

TypeError : deux chaînes du CSV ne se multiplient pas ; convertir q en int et p en float pour ce modèle simple. KeyError : utiliser get avec une valeur explicitement inconnue. ValueError : int("98.50") est invalide, float("98.50") donne 98.5. ZeroDivisionError : rendement non défini quand a=0 ; renvoyer None. IndexError : aucun dernier élément si la liste est vide ; renvoyer None.

Dans une vraie valorisation monétaire, préférer Decimal si le contrat exige une arithmétique décimale exacte ; cet exercice isole les exceptions. L'outil `python3 atelier.py corriger 6 essai6` installe les cinq corrections après tentative ; le vérificateur teste aussi les cas usuels.
