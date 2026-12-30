# Correction

Dans pdb : b 4 ; c ; p i ; p values ; p len(values) ; c ; p i ; c ; q. La trace réelle doit montrer i=0, puis i=1, alors que len(values)=3 ; le programme retourne 2 en oubliant le dernier jour. range(len(values)-1) produit les indices 0 et 1 seulement. Remplacer par range(len(values)) ; une boucle directe sur les valeurs serait également logique. Le vérificateur contrôle 4 listes. La solution qui commence range à 1 oublie le premier jour et échoue également.
