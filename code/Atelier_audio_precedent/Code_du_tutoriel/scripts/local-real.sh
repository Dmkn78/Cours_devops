#!/usr/bin/env bash
# End-to-end smoke with real local models. Model files must be downloaded first.
set -euo pipefail
cd "$(dirname "$0")/.."
models="${MODELS_DIR:-$PWD/models}"
llama="${LLAMA_SERVER:-llama-server}"
gguf="${LLM_MODEL_FILE:-$models/qwen.gguf}"
test -r "$models/whisper/model.bin" && test -r "$gguf" || {
  echo "Poids manquants. Lance bash scripts/fetch-models.sh (voir le guide)." >&2; exit 2;
}
command -v "$llama" >/dev/null || { echo "llama-server introuvable." >&2; exit 2; }
for port in 18011 18012 18013; do
  if curl -sS --connect-timeout 1 "http://127.0.0.1:$port/healthz" >/dev/null 2>&1; then
    echo "Port $port occupé : aucun processus existant ne sera arrêté." >&2; exit 1
  fi
done
tmp="$(mktemp -d)"
pids=()
cleanup() {
  for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null || true; done
  wait || true
  rm -r -- "$tmp"
}
trap cleanup EXIT
echo '[1/5] Charger les poids du LLM sur 18013 et de Whisper sur 18011.'
"$llama" --host 127.0.0.1 --port 18013 --model "$gguf" --alias qwen-audioops --ctx-size 1024 \
  --threads 4 --n-gpu-layers 0 >"$tmp/model.log" 2>&1 &
pids+=("$!")
STT_BACKEND=whisper STT_LANGUAGE=fr STT_MODEL="$models/whisper" \
  python -m uvicorn services.stt:app --port 18011 >"$tmp/stt.log" 2>&1 &
pids+=("$!")
LLM_LOCAL_URL=http://127.0.0.1:18013/v1 LLM_LOCAL_MODEL=qwen-audioops LLM_JSON_MODE=1 \
  python -m uvicorn services.processor:app --port 18012 >"$tmp/processor.log" 2>&1 &
pids+=("$!")
for url in 18013/health 18011/healthz 18012/healthz; do
  for ((n=0;n<150;n++)); do
    if curl -fsS --max-time 1 "http://127.0.0.1:$url" >/dev/null 2>&1; then break; fi
    if (( n % 15 == 0 )); then echo "Attente : $url ($n s)"; fi
    sleep 1
  done
  curl -fsS --max-time 2 "http://127.0.0.1:$url" || { tail -n 25 "$tmp"/*.log; exit 1; }
  printf '\n'
done
echo '[2/5] Vérifier le modèle effectivement servi sur le port local.'
curl -fsS http://127.0.0.1:18013/v1/models >"$tmp/models.json"
python -c 'import json,sys; m=json.load(open(sys.argv[1]))["data"][0]; assert m["id"]=="qwen-audioops"; print(m["id"])' "$tmp/models.json"
echo '[3/5] Envoyer le véritable WAV puis le texte ; deux inférences CPU.'
time python scripts/chain.py fixtures/reference-fr.wav --stt-url http://127.0.0.1:18011 \
  --processor-url http://127.0.0.1:18012 --expect-backend whisper >"$tmp/result.json"
cat "$tmp/result.json"
echo '[4/5] Vérifier la transcription et les deux actions de référence.'
python - "$tmp/result.json" <<'PY'
import json, sys, unicodedata
d=json.load(open(sys.argv[1]))
def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))
t=norm(d["transcription"]["text"])
a=" ".join(norm(x) for x in d["résultat"]["actions"])
assert all(word in t for word in ("demain","chiffres","rapport")), "Transcription incomplète"
assert all(word in a for word in ("chiffres","rapport")), "Actions incomplètes ; examiner la sortie et le prompt"
print("Les deux sujets d’action sont retrouvés. Contrôler aussi les ajouts inventés à la lecture.")
PY
echo '[5/5] Arrêter uniquement le LLM et observer les deux ports.'
kill "${pids[0]}"; wait "${pids[0]}" || true
unset 'pids[0]'
test "$(curl -sS -o "$tmp/error" -w '%{http_code}' -H 'Content-Type: application/json' \
   --data '{"text":"Envoie le rapport."}' http://127.0.0.1:18012/v1/process)" = 502
echo 'Processeur : HTTP 502 attendu.'
curl -fsS http://127.0.0.1:18011/healthz
printf '\nWhisper reste prêt.\n'
