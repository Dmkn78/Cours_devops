# Contrat du projet
WAV -> POST :8001/v1/transcriptions -> {text}
Texte -> POST :8002/v1/process -> {summary, actions}
Le processeur appelle un serveur de modèle local.
Le client orchestre; chaque API peut démarrer seule.
