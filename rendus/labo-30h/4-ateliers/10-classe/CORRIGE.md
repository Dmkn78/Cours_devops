# Correction

Dans Position.valeur(), remplacer abs(self.quantite) par self.quantite : une quantité négative doit donner une valeur négative. Dans pricing.py, accumuler les valeurs de même devise, ne pas écraser le total à chaque position. Le rôle d'une classe ici est de porter les données et le contrat de valorisation d'une position ; la fonction agrège les positions ; le troisième fichier exprime les tests du comportement. Exécuter unittest puis le vérificateur indépendant. Le script de correction est aussi accessible via atelier.py corriger 7 essai7 après une tentative.
