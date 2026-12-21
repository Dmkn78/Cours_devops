"""Speech-to-text boundary: raw WAV in, plain transcription out."""
import io
import os
import wave
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from starlette.concurrency import run_in_threadpool

MAX_BYTES = 2_000_000


def load_engine():
    from faster_whisper import WhisperModel

    return WhisperModel(
        os.environ.get("STT_MODEL", "turbo"),
        device="cpu",
        compute_type="int8",
        cpu_threads=int(os.environ.get("STT_THREADS", "4")),
        local_files_only=True,
    )


@asynccontextmanager
async def lifespan(app):
    app.state.backend = os.environ.get("STT_BACKEND", "whisper")
    if app.state.backend not in {"fixture", "whisper"}:
        raise ValueError("STT_BACKEND doit valoir fixture ou whisper")
    if app.state.backend == "whisper":
        app.state.engine = await run_in_threadpool(load_engine)
    yield


app = FastAPI(title="AudioOps · Transcription", lifespan=lifespan)


@app.get("/healthz")
def health():
    return {"ok": True, "backend": app.state.backend}


def transcribe_pcm(engine, pcm):
    import numpy as np

    samples = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768
    segments, _ = engine.transcribe(samples, beam_size=1, language=os.getenv("STT_LANGUAGE") or None)
    return " ".join(s.text.strip() for s in segments)


@app.post("/v1/transcriptions")
async def transcribe(request: Request):
    if request.headers.get("content-type", "").split(";", 1)[0].strip().lower() != "audio/wav":
        raise HTTPException(415, "WAV attendu")
    data = bytearray()
    async for chunk in request.stream():
        if len(data) + len(chunk) > MAX_BYTES:
            raise HTTPException(413, "WAV trop volumineux")
        data.extend(chunk)
    try:
        with wave.open(io.BytesIO(data), "rb") as wav:
            if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (16000, 1, 2):
                raise ValueError()
            pcm = wav.readframes(wav.getnframes())
            if not pcm or len(pcm) != 2 * wav.getnframes():
                raise ValueError()
    except (ValueError, wave.Error, EOFError):
        raise HTTPException(422, "PCM 16-bit, mono, 16 kHz attendu")
    backend = app.state.backend
    if backend == "fixture":
        return {"text": "Vérifier les chiffres demain.", "backend": backend}
    text = await run_in_threadpool(transcribe_pcm, app.state.engine, pcm)
    if not text:
        raise HTTPException(422, "Aucune parole détectée")
    return {"text": text, "backend": backend}
