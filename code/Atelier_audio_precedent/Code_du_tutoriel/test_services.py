import io
import wave

from fastapi.testclient import TestClient

from services.processor import app as processor
from services.stt import app as stt


def wave_bytes(rate=16000):
    output = io.BytesIO()
    with wave.open(output, "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        w.writeframes(b"\0" * 640)
    return output.getvalue()


def test_stt_fixture(monkeypatch):
    monkeypatch.setenv("STT_BACKEND", "fixture")
    with TestClient(stt) as client:
        assert client.get("/healthz").json()["backend"] == "fixture"
        result = client.post("/v1/transcriptions", content=wave_bytes(), headers={"Content-Type": "audio/wav"})
        assert result.status_code == 200 and result.json()["backend"] == "fixture"


def test_invalid_audio(monkeypatch):
    monkeypatch.setenv("STT_BACKEND", "fixture")
    with TestClient(stt) as client:
        assert client.post("/v1/transcriptions", content=b"a").status_code == 415
        for data, code in [(b"invalid", 422), (wave_bytes(8000), 422), (b"x" * 2_000_001, 413)]:
            assert client.post("/v1/transcriptions", content=data, headers={"Content-Type": "audio/wav"}).status_code == code


def test_processor_rejects_bad_schema():
    client = TestClient(processor)
    for payload in [{"transcript": "x"}, {"text": " "}, {"text": "x", "extra": True}, {"text": "x" * 4001}]:
        assert client.post("/v1/process", json=payload).status_code == 422
