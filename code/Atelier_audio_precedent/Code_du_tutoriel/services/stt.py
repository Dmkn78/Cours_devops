import io, os, wave
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()
fixture = os.getenv("STT_BACKEND") == "fixture"
engine = None

@app.get("/healthz")
def health():
    return {"ok": True}

@app.post("/v1/transcriptions")
async def transcribe(request: Request):
    if request.headers.get("content-type") != "audio/wav":
        raise HTTPException(415, "WAV attendu")
    data = await request.body()
    if len(data) > 2_000_000:
        raise HTTPException(413, "WAV trop volumineux")
    try:
        with wave.open(io.BytesIO(data), "rb") as wav:
            if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (16000,1,2):
                raise ValueError()
            pcm = wav.readframes(wav.getnframes())
            if not pcm or len(pcm) != 2 * wav.getnframes():
                raise ValueError()
    except (ValueError, wave.Error, EOFError):
        raise HTTPException(422, "PCM 16-bit, mono, 16 kHz attendu")
    if fixture:
        return {"text":"Vérifier les chiffres demain.", "backend":"fixture"}
    from faster_whisper import WhisperModel
    import numpy as np
    global engine
    if engine is None:
        engine = WhisperModel(os.getenv("STT_MODEL","turbo"), device="cpu",
                              compute_type="int8", local_files_only=True)
    samples = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768
    segments, _ = engine.transcribe(samples, beam_size=1)
    return {"text":" ".join(s.text.strip() for s in segments), "backend":"whisper"}
