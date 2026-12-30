# Pièges

- Ne jamais comparer linux/arm avec linux/amd64 : le digest et la taille changent.
- Un tag est un nom qui peut pointer vers une nouvelle image. Un digest identifie un contenu ; un index multi-plateforme diffère d'un manifeste d'une seule architecture.
- La taille compressée affichée n'est pas la RAM, ni la taille après téléchargement/décompression.
- Slim ne signifie pas « sans vulnérabilité » ni « compatible avec toutes les bibliothèques ». Les nombres Docker Scout sont ceux visibles à la date observée, et leur évolution ne constitue pas un test de sécurité de l'application.
- Le texte des couches expose des empreintes publiques de distribution (GPG_KEY/PYTHON_SHA256), qui ne sont pas des clés privées, jetons de connexion ou mots de passe.
- On montre les commandes pull sans les exécuter. Ne pas cliquer sur Run in Docker Desktop, Star, connexion, publicité ou téléchargement.
