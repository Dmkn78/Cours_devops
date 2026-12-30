from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Position(BaseModel):
    quantite:int
    prix_centimes:int
@app.get('/healthz')
def health():
    return {'ok':True}
@app.post('/exposition')
def exposure(p:Position):
    return {'valeur_centimes':abs(p.quantite)*p.prix_centimes}
