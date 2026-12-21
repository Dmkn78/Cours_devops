import json
from fastapi import FastAPI
app = FastAPI()
@app.post("/v1/chat/completions")
def complete(body: dict):
    result = {"summary":body["messages"][1]["content"], "actions":[]}
    return {"choices":[{"message":{"content":json.dumps(result)}}]}


@app.get("/healthz")
def health():
    return {"ok": True, "backend": "fixture"}
