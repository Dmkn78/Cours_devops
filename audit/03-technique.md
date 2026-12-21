# 03 · Architecture et API — 51/100

**Barème :** contrats FastAPI et Swagger 17/20 ; flux et pannes 17/20 ; Whisper réel 5/20 ; LLM réel 6/20 ; Docker/Kubernetes/gateway 6/20.

## Validé, rejoué au commit audité

- Deux services FastAPI distincts, un client et une doublure de modèle. Swagger et OpenAPI répondent sur les deux API ; les deux routes sont dans les schémas.
- Trois fonctions de test AudioOps passent, appelées directement avec `TestClient` et les versions préinstallées, **pas** avec le venv épinglé du dépôt. Le flux HTTP avec trois processus locaux réussit : le WAV silencieux donne une phrase fixe avec `backend=fixture`, puis le modèle de test la renvoie avec une liste d’actions vide.
- Une mauvaise clé donne 422 ; traitement texte avec STT arrêté donne 200 ; arrêt du modèle de test donne 502. Cela démontre le contrat et l’indépendance du service texte, pas une inférence réelle. [Résultats et versions](preuves.md#exécution-python).
- Bruno : la collection est disponible et le [ZIP](../docs/sources.zip) contient un journal de tournage avec 2 requêtes, 2 assertions, 200 et 422. Preuve archivée, non-rejouée dans cet audit.

## Défauts et manques

| Sujet | Preuve et portée |
|---|---|
| Whisper large-v3-turbo | [stt.py](../code/Atelier_audio_precedent/Code_du_tutoriel/services/stt.py#L19-L38) traite le PCM mono 16 kHz, charge le modèle local `turbo`/CPU int8, puis transcrit. Le parcours ne livre ni préparation vérifiée à partir d’un clone propre, ni latence et résultat d’un vrai fichier parlé sur ce commit. Compose et le cluster forcent la fixture. |
| LLM local | [processor.py](../code/Atelier_audio_precedent/Code_du_tutoriel/services/processor.py#L15-L34) appelle une API compatible et vérifie le JSON. [stub.py](../code/Atelier_audio_precedent/Code_du_tutoriel/services/stub.py) renvoie le texte reçu ; aucun modèle n’est installé par Compose. Contrat validé ; qualité de la sortie et interchangeabilité de serveurs réels non démontrées. |
| Résilience | [chain.py](../code/Atelier_audio_precedent/Code_du_tutoriel/scripts/chain.py#L5-L13) attend 10 s alors que le processeur peut attendre jusqu’à 30 s. La santé indique qu’un processus répond, pas que les modèles sont prêts. Inference STT synchronisée dans une route async ; concurrence et démarrage à froid non mesurés. |
| Docker et Kubernetes | Compose analysé : 3 services. Manifeste généré byte-à-byte : 6 objets ; ce n’est pas une validation par API Kubernetes. Pas d’exécution des builds, des conteneurs ni du cluster sur la VM. Gateway seulement décrite. |
| Reproduction propre | `pip download -r code/AudioOps/requirements.txt` n’a pas résolu le premier pin dans cet environnement. Ne prouve pas une absence globale de la version ; valide la nécessité d’éprouver les pins sur un index et une machine propres. |

## Corrections proposées

1. Deux modes affichés : **fixture** prêt à démarrer, **réel** avec audio parlé de référence, modèle local identifié et résultat JSON attendu. Critères d’acceptation distincts.
2. Vérifier les dépendances depuis un environnement vide et documenter les moteurs avec RAM, espace, délai et réglages. Procéder service par service avant la chaîne.
3. Ajouter critères de disponibilité, budgets de délai cohérents et tests de contrat/panne ; leur faire réussir la chaîne interne, puis via une seule gateway de test.

**Verdict :** garder le découpage. Refactorer la préparation réelle et la fiabilité avant de qualifier le projet de déployable.
