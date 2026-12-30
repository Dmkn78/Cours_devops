# Pièges

- Une PR fusionnée ne prouve pas que tous les tests sont passés. Ici Checks 0 et aucun job visible : l'approbation humaine est distincte du contrôle automatique.
- Ne pas confondre le SHA d48d75e de la proposition avec d58d8aa fusionné. La conversation montre un squash, qui crée un commit de fusion différent.
- Les lignes rouges du diff ne signalent pas un échec du programme ; elles sont les lignes retirées.
- Une correction de la documentation n'est pas une réparation du comportement d'exécution. En 05, seul le texte à propos du timeout est changé.
- Le commentaire ultérieur nuance la couverture de la correction. On ne déduit pas d'un état Merged que chaque occurrence est corrigée.
- Les captures sont publiques et non connectées. Aucun bouton d'action n'a été activé. Les profils n'ont pas été ouverts.
