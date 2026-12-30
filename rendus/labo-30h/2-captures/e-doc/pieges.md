# Pièges

- Ne pas inverser le port de l'hôte et le port dans le conteneur ou Pod.
- Ne pas publier sur toutes les interfaces par habitude : Docker rappelle le risque d'exposition. L'avertissement de versions antérieures à 28.0.0 fait partie de la page, et doit rester visible.
- kubectl port-forward n'est pas un Ingress ni un Service public durable ; c'est un tunnel de test qui exige déjà l'accès autorisé au cluster. Respecter les permissions.
- La sortie attendue d'un tutoriel n'est pas un journal exécuté. Aucune commande Docker ou Kubernetes de ces pages n'a été exécutée.
- Le sommaire de Kubernetes a été suivi directement jusqu'à la section de réponse. La création du déploiement MongoDB est un prérequis, pas une étape effectuée.
- L'adresse 192.168.1.100 visible dans la documentation Docker est un exemple du site, pas une adresse personnelle. Ne pas copier les adresses de documentation comme des adresses réelles.
