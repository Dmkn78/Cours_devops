from pathlib import Path
P = Path(__file__).parent
from collections import Counter
from threading import Lock
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse

app = FastAPI(title="AudioOps | Observabilité")
counts = Counter()
lock = Lock()

@app.middleware("http")
async def count_requests(request: Request, call_next):
    response = await call_next(request)
    if request.url.path == "/healthz":
        with lock:
            counts[response.status_code] += 1
    return response

@app.get("/healthz")
def health():
    if (P / "unavailable.flag").exists():
        return PlainTextResponse("Service indisponible", status_code=503)
    return PlainTextResponse("OK")

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    with lock:
        values = {code: counts[code] for code in (200, 503)}
    rows = ["# TYPE audioops_http_responses_total counter"]
    for code, value in values.items():
        rows.append(f'audioops_http_responses_total{{route="/healthz",status="{code}"}} {value}')
    return "\n".join(rows) + "\n"
