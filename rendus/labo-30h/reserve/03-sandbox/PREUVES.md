# Contrôle de périmètre

Étude documentaire, trois solutions ; aucune installation ni tentative de contournement. Vérification réelle des disponibilités dans la VM au 30/12/2026 :

```text
docker absent du PATH
runsc absent du PATH
firecracker absent du PATH
/dev/kvm absent
1000
```

Sources officielles recherchées et consultées ; comparaison et test d'acceptation révisés pour distinguer contrôle d'accès, isolation du système et garde-fous applicatifs. Le plan de tests d'acceptation est une proposition conditionnelle et n'a pas été exécuté.
