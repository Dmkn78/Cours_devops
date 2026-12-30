# Corrigé après une tentative

CSV DictReader renvoie des chaînes. La multiplication de deux chaînes provoque `TypeError`. Convertir la quantité en entier ; créer un Decimal à partir de la chaîne du prix, pas d'un float déjà arrondi. Initialiser le total comme Decimal("0") garantit le type même si le fichier ne contient aucune position.

Résultat attendu : 2×98,50 + 3×101,25 − 96 = 404,75. La position négative retranche de la valeur. Le test négatif à décimales n'autorise pas une réponse codée en dur ni un arrondi approximatif en float.
