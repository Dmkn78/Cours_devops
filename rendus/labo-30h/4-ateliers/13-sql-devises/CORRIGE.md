# Correction

```sql
SELECT devise, SUM(valeur_centimes) AS exposition
FROM positions
GROUP BY devise
HAVING ABS(SUM(valeur_centimes)) >= 5000
ORDER BY devise;
```

WHERE filtre les lignes avant l'agrégation et perd ici les couvertures ou les petites positions. HAVING filtre les groupes après agrégation. SUM(ABS(valeur_centimes)) calcule un montant brut, pas la valeur absolue de l'exposition nette. Le résultat initial est JPY −6 000, USD 8 000. Le test ajoute ensuite une position EUR de +1 000 : l'exposition nette devient exactement 5 000 et doit être conservée.
