#!/usr/bin/env bash
# Runs against real HTTP, with explicit model fixtures. For local practice and CI.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"
pids=()
cleanup() {
  for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null || true; done
  wait || true
  rm -r -- "$tmp"
}
trap cleanup EXIT
ports=(18003 18001 18002)
for port in "${ports[@]}"; do
  if curl -sS --connect-timeout 1 "http://127.0.0.1:$port/healthz" >/dev/null 2>&1; then
    echo "Port $port occupé : aucun processus existant ne sera arrêté." >&2; exit 1
  fi
done
python -m uvicorn services.stub:app --port 18003 >"$tmp/model.log" 2>&1 &
pids+=("$!")
STT_BACKEND=fixture python -m uvicorn services.stt:app --port 18001 >"$tmp/stt.log" 2>&1 &
pids+=("$!")
LLM_LOCAL_URL=http://127.0.0.1:18003/v1 LLM_LOCAL_MODEL=fixture python -m uvicorn services.processor:app --port 18002 >"$tmp/proc.log" 2>&1 &
pids+=("$!")
for port in 18001 18002 18003; do
  for ((i=0;i<20;i++)); do
    if curl -fsS "http://127.0.0.1:$port/healthz" >/dev/null 2>&1; then break; fi
    sleep 0.25
  done
  curl -fsS "http://127.0.0.1:$port/healthz" || { cat "$tmp"/*.log; exit 1; }
  printf '\n'
done
# make_wav.py écrit essai.wav dans le dossier courant.
(cd "$tmp" && python "$OLDPWD/scripts/make_wav.py")
python scripts/chain.py "$tmp/essai.wav" --stt-url http://127.0.0.1:18001 \
  --processor-url http://127.0.0.1:18002 --expect-backend fixture
kill "${pids[0]}"
wait "${pids[0]}" || true
unset 'pids[0]'
test "$(curl -sS -o "$tmp/error" -w '%{http_code}' -H 'Content-Type: application/json' \
   --data '{"text":"Je teste la panne du modèle."}' http://127.0.0.1:18002/v1/process)" = 502
echo 'Panne modèle : HTTP 502 confirmé'
