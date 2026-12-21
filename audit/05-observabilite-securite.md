# 05 · Observabilité et sécurité — 23/100

**Barème :** métriques et incident 16/30 ; collecte et alertes 4/20 ; logs et traces 0/20 ; contrôle d’accès/séparation du périmètre 3/20 ; secrets et vulnérabilités 0/10.

## Validé

- [observability.py](../code/AudioOps/observability.py#L12-L33) expose un compteur par statut pour `/healthz`. Rejoué sur copie locale : 200 → 503 × 3 → 200 ; deux succès et trois erreurs dans l’exposition finale. Le compteur ne diminue pas après reprise et ne couvre pas l’ensemble de la chaîne. [Preuve](preuves.md#observabilité).
- [prometheus.yml](../code/AudioOps/prometheus.yml) décrit une collecte locale toutes les deux secondes. Le journal de tournage dans le ZIP confirme trois 503 via l’API Prometheus. La collecte n’a pas été rejouée avec le binaire dans cet audit, et la vidéo Prometheus n’est pas incluse dans l’édition publique.
- La panne HTTP de la chaîne est visible dans le montage et reproduite séparément. Périmètre de lab : Compose lie les deux ports client à `127.0.0.1`, le guide interdit l’exposition publique.

## Défauts et manques

- **Majeur :** compteur en mémoire, local à un processus, sur une seule route de santé. Pas d’histogramme de latence, pas de corrélation entre WAV et traitement ni d’alerte testée. Les logs et traces d’une même requête ne sont pas reliés dans le matériel publié.
- OpenTelemetry, Grafana, Loki, Jaeger : rôles expliqués, aucun pipeline d’instrumentation, collecte, dashboard ni trace interservices vérifié.
- Pas de gateway exécutable, d’identité ou de preuve d’autorisation ; Keycloak, limites de débit et coffre de secrets restent des pistes. Aucun résultat de scan d’images, SBOM, politique de traitement des vulnérabilités ou rotation de secrets. L’absence d’un secret évident dans les sources ne vaut pas audit des secrets.
- Les exemples n’offrent pas de garantie de production. Les limites de requêtes et l’isolation des moteurs doivent être spécifiées avant toute exposition. Ce sont des constats défensifs ; aucun test offensif ni examen d’un service tiers n’a été réalisé.

## Corrections proposées

Instrumenter un flux unique avec un identifiant de trace, des logs structurés et métriques de latence/erreurs ; montrer dans un exercice comment les trois signaux identifient la même panne et le retour à la normale. En lab isolé, ajouter une seule gateway, authentifier l’accès, vérifier les refus normaux et la gestion des secrets sans valeurs réelles dans Git. Ajouter des contrôles de dépendances et d’images en CI avec une règle de décision documentée.

**Verdict :** métriques et scénario d’incident de base utiles ; aucune validation de l’observabilité distribuée ni de la sécurité de production.
