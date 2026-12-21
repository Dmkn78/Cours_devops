"""The processor speaks an HTTP protocol; it never loads a model itself."""
import json
import os
from urllib.request import Request, urlopen

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="AudioOps · Traitement")
DEFAULT_PROMPT = (
    "Réponds en JSON avec deux clés : summary (résumé fidèle de la note) et "
    "actions (liste de toutes les tâches citées). Une tâche par verbe. Pour une note "
    "contenant « je dois relire le mail et appeler Marie », actions contient deux "
    "éléments : « Relire le mail » et « Appeler Marie ». Ne change pas les faits "
    "ou le moment et n'ajoute pas de contexte."
)


class Document(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    text: str = Field(min_length=1, max_length=4000)


class Result(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    summary: str = Field(min_length=1)
    actions: list[str]


@app.get("/healthz")
def health():
    # Liveness only. An inference request checks the actual upstream.
    return {"ok": True}


@app.post("/v1/process", response_model=Result)
def process(doc: Document):
    base = os.getenv("LLM_LOCAL_URL", "http://127.0.0.1:8003/v1")
    model = os.getenv("LLM_LOCAL_MODEL", "fixture")
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": os.getenv("SYSTEM_PROMPT", DEFAULT_PROMPT)},
            {"role": "user", "content": doc.text},
        ],
        "stream": False,
        "temperature": 0,
        "max_tokens": 256,
    }
    # Optional: retain compatibility with servers that only implement basic chat.
    if os.getenv("LLM_JSON_MODE") == "1":
        body["response_format"] = {"type": "json_object"}
    try:
        request = Request(
            base.rstrip("/") + "/chat/completions",
            json.dumps(body).encode(),
            {"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=90) as reply:
            value = json.loads(json.load(reply)["choices"][0]["message"]["content"])
        return Result.model_validate(value)
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        raise HTTPException(502, "Modèle inaccessible ou résultat invalide") from None
