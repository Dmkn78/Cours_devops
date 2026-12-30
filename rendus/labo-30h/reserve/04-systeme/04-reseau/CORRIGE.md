# Correction

Le port est choisi par le noyau (0 lors du bind). Lorsqu'un listener existe, le client envoie PRIX et le serveur retourne prix=98. Après arrêt, ce port de test ne possède plus de listener ; une connexion peut être refusée. Le vérificateur provoque le refus sur un port explicitement réservé sans écoute pour éviter de perturber un service existant. Un deuxième listener ne peut normalement pas reprendre le même endpoint déjà occupé (errno 98 ici). TCP ne définit pas la signification métier du message.
