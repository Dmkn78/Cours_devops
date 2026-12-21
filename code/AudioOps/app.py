from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AudioOps | Contrat HTTP")

@app.get("/healthz")
def health():
    return {"ok": True}

class Document(BaseModel):
    text: str

@app.post("/v1/process")
def process(doc: Document):
    # Doublure explicite : aucun LLM ne tourne dans ce test.
    return {"summary": doc.text, "actions": [], "backend": "fixture"}
