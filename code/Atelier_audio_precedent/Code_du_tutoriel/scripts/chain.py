"""Exercise client: pass the actual text returned by STT to the processor."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen


def post(url, data, mime, timeout):
    with urlopen(Request(url, data, {"Content-Type": mime}), timeout=timeout) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wav", type=Path)
    parser.add_argument("--stt-url", default="http://127.0.0.1:8001")
    parser.add_argument("--processor-url", default="http://127.0.0.1:8002")
    parser.add_argument("--expect-backend", choices=["whisper", "fixture"])
    args = parser.parse_args()
    stt = post(args.stt_url.rstrip("/") + "/v1/transcriptions", args.wav.read_bytes(), "audio/wav", 180)
    if args.expect_backend and stt["backend"] != args.expect_backend:
        parser.exit(1, f"Attendu : {args.expect_backend} ; obtenu : {stt['backend']}\n")
    body = json.dumps({"text": stt["text"]}).encode()
    result = post(args.processor_url.rstrip("/") + "/v1/process", body, "application/json", 100)
    print(json.dumps({"transcription": stt, "résultat": result}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
