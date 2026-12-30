# Correction

Dans les trois sous-dossiers de essai2, respectivement :

```bash
git restore taux.txt
git revert --no-edit HEAD
git reset --hard HEAD^
```

La commande hard est ici réservée au dépôt jetable, après vérification de status/log ; elle peut détruire des modifications locales. Pour le cas partagé, un reset au commit précédent ramène certes le bon taux, mais efface la trace du commit sur la branche : le vérificateur le refuse. Revert produit un commit inverse. Les trois dossiers doivent être propres.
