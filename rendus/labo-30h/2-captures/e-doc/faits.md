# Trouver une réponse dans les documentations officielles

**Question de départ :** mon programme tourne dans un environnement isolé. Comment y accéder depuis ma machine uniquement pour le tester ? Je dois distinguer le port sur ma machine du port du programme. Lire avant d'exécuter.

| Image | Chemin et constat | Réponse |
|---|---|---|
| 01 | Docker Docs → Application development → Docker Engine → Networking → Port publishing and mapping | Le titre et le fil d'Ariane permettent de vérifier qu'on est dans la bonne partie de la documentation. |
| 02 | Publishing ports ; exemple -p 8080:80 | Port gauche = hôte, port droit = conteneur. Le navigateur utiliserait le port 8080 de l'hôte pour atteindre le service interne port 80. |
| 03 | Important : publier ouvre potentiellement l'accès à l'extérieur ; adresse localhost, avertissement versions < 28.0.0 | Pour un labo, préférer une adresse de boucle locale et vérifier la version/configuration : attention à l'exception historique et aux règles réseau. |
| 04 | Kubernetes Documentation → Tasks → Access Applications in a Cluster | Le chapitre distingue accès par Service, redirection locale, autres méthodes. |
| 05 | Use Port Forwarding ; Before you begin | Il faut un cluster fonctionnel et kubectl configuré. Le tutoriel officiel utilise MongoDB. |
| 06 | Sommaire Forward a local port to a port on the Pod ; commande deployment/mongo ou service/mongo, 28015:27017 | kubectl crée ici une redirection temporaire : port 28015 local → port 27017 du Pod choisi. |
| 07 | Exemple de sortie Forwarding from 127.0.0.1 et [::1] ; terminal distinct | Laisser la commande tourner, utiliser un autre terminal pour le client. Les sorties photographiées sont celles de la documentation, pas une exécution réelle sur la VM. |
| 08 | Port laissé vide à gauche | Le client peut sélectionner un port local disponible ; lire le port produit plutôt que le deviner. |
| 09 | Discussion, TCP seulement et autorisation Kubernetes | Seul TCP est décrit pour port-forward ; accès soumis à RBAC, contrôle des droits sur la ressource et le sous-objet portforward. Cela n'est pas une publication de production. |

Sources lues le 30/12/2026 : [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/), [index des tâches d'accès](https://kubernetes.io/docs/tasks/access-application-cluster/), [Kubernetes port-forward](https://kubernetes.io/docs/tasks/access-application-cluster/port-forward-access-application-cluster/), documentation Kubernetes CC BY 4.0, The Kubernetes Authors. Les explications ci-dessus sont reformulées.

**Application à un pricer (non exécutée avec Docker/Kubernetes ici)** : si son serveur HTTP écoute sur port 8000, une correspondance locale 127.0.0.1:8080 → 8000 permet de le tester avec localhost:8080. Docker : option de publication ; Kubernetes : redirection temporaire via une ressource autorisée. Une démonstration réelle du réseau Docker ou Kubernetes requiert l'environnement prévu.

Exercice sans outil : pour `-p 9000:8000`, sur quel port le navigateur doit-il aller ? Pourquoi utiliser une adresse locale pour un test ? Puis explique pourquoi un autre terminal est nécessaire pour port-forward.
