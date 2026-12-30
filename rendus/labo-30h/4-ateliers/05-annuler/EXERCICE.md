# Annuler trois erreurs sans perdre le bon historique (20–25 min)

`python3 atelier.py preparer 2 essai2` crée trois dépôts jetables isolés, chacun valorise un taux fictif de référence 2 %. Une faute de frappe passe le taux à 20 %.

- restore : la modification n'est pas commitée. Revenir au contenu suivi sans nouveau commit.
- revert : le mauvais commit a déjà été partagé fictivement. Corriger la valeur tout en conservant ce commit comme ancêtre.
- reset : le dernier mauvais commit est purement local et jetable. Revenir au commit de référence, sans créer un commit inverse.

Avant chaque action, examine log/status, décide quelle partie (fichier, index, pointeur de branche ou historique) sera modifiée. Ne fais aucun reset dans un vrai dépôt. Contrôle depuis 4-ateliers : `python3 atelier.py verifier 2 essai2`.
