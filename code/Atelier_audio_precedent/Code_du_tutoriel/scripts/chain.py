import json, sys
from pathlib import Path
from urllib.request import Request, urlopen

def post(port, endpoint, data, mime):
    url = f"http://127.0.0.1:{port}/v1/{endpoint}"
    with urlopen(Request(url,data,{"Content-Type":mime}),timeout=10) as r:
        return json.load(r)

wav = Path(sys.argv[1]).read_bytes()
stt = post(8001,"transcriptions",wav,"audio/wav")
out = post(8002,"process",json.dumps({"text":stt["text"]}).encode(),"application/json")
print(json.dumps({"transcription":stt,"résultat":out},ensure_ascii=False,indent=2))
