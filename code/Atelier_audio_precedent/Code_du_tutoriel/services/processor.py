import json, os
from urllib.request import Request, urlopen
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Document(BaseModel):
    text: str

@app.get("/healthz")
def health():
    return {"ok": True}

@app.post("/v1/process")
def process(doc: Document):
    base = os.getenv("LLM_LOCAL_URL","http://127.0.0.1:8003/v1")
    model = os.getenv("LLM_LOCAL_MODEL","fixture")
    prompt = os.getenv("SYSTEM_PROMPT","Return JSON with summary and actions.")
    body = {"model":model, "messages":[
        {"role":"system","content":prompt},
        {"role":"user","content":doc.text}], "stream":False}
    request = Request(base.rstrip("/")+"/chat/completions",
        json.dumps(body).encode(), {"Content-Type":"application/json"})
    try:
        with urlopen(request, timeout=30) as reply:
            value = json.loads(json.load(reply)["choices"][0]["message"]["content"])
        if not isinstance(value["summary"],str) or not isinstance(value["actions"],list):
            raise ValueError("Format incorrect")
        if not all(isinstance(item,str) for item in value["actions"]):
            raise ValueError("Action invalide")
    except (OSError,ValueError,KeyError,IndexError,TypeError):
        raise HTTPException(502,"Modèle inaccessible ou résultat invalide")
    return value
