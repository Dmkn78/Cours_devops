# Preuves réelles — 30/12/2026

```text
41 chocs ; erreurs absolues max delta=4.145449024, delta-gamma=0.770556118
OK : 41 lignes recalculées, choc nul, erreur max et PNG décodé
ÉCHEC : choc -20 valeur incohérente : 0 au lieu de -8.591163999373387
faux rc=1
```

Le test négatif modifie une copie du CSV, pas l'original. Graphique PNG ouvert et vérifié visuellement : axes, trois courbes, deux erreurs signées et légendes lisibles. Matplotlib a affiché des avertissements de cache non inscriptible ; répertoire de cache Matplotlib temporaire utilisé, avertissements Fontconfig subsistent sans échec du rendu. Le vérificateur de données n'importe plus Matplotlib au chargement ; il recalcule les 41 données et décode l'image.
