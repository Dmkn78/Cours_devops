# API Python : contrat valide, calcul faux (20–25 min)

Dans ce dossier, FastAPI/Uvicorn nécessaires. Crée un venv local si besoin et installe requirements.txt. Copie depart.py en mon_api.py, puis lance :
```bash
python3 -m uvicorn mon_api:app --host 127.0.0.1 --port 0
```
Le terminal affiche le port choisi. Appelle /docs pour inspecter les champs attendus. Depuis un autre terminal, substitue PORT :
```bash
curl -sS -H 'Content-Type: application/json' --data '{"qty":-2,"prix_centimes":100}' -w '\n%{http_code}\n' http://127.0.0.1:PORT/exposition
curl -sS -H 'Content-Type: application/json' --data '{"quantite":-2,"prix_centimes":100}' -w '\n%{http_code}\n' http://127.0.0.1:PORT/exposition
```
Prédit d'abord les statuts. Le second appel retourne 200 mais la valeur métier d'une position courte devrait être -200, pas +200. Répare la copie, relance et teste aussi une position longue et nulle. Arrête le serveur avant de le relancer. Le vérificateur global teste réellement deux serveurs locaux et trois positions.
