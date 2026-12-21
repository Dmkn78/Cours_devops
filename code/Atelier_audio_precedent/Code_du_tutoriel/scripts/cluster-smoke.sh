#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
context="${1:?Indique le contexte de ton cluster kind}"
[[ "$context" == kind-* ]] || { echo "Cluster kind uniquement." >&2; exit 2; }
k=(kubectl --context "$context")
namespace=audioops-smoke
"${k[@]}" create namespace "$namespace" # fails rather than overwriting a lab
k+=(-n "$namespace")
pids=()
tmp="$(mktemp -d)"
cleanup() {
  for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null || true; done
  kubectl --context "$context" delete namespace "$namespace" --wait=false || true
  rm -r -- "$tmp"
}
trap cleanup EXIT
"${k[@]}" apply -f k8s/atelier.json
for d in stt model processor; do
  "${k[@]}" rollout status "deployment/$d" --timeout=90s
done
wait_port() {
  local port="$1"
  for ((i=0;i<20;i++)); do
    if curl -fsS --max-time 2 "http://127.0.0.1:$port/healthz" 2>/dev/null; then
      printf '\n'; return
    fi
    sleep 1
  done
  cat "$tmp"/*.log >&2
  return 1
}
for target in stt:8001 processor:8002; do
  name="${target%:*}"; port="${target#*:}"
  "${k[@]}" port-forward --address 127.0.0.1 "svc/$name" "$port:$port" >"$tmp/$name.log" 2>&1 &
  pids+=("$!")
  wait_port "$port"
done
bash scripts/smoke.sh
# Panne contrôlée du déploiement : image inexistante, sans accès registre.
"${k[@]}" set image deployment/processor processor=atelier-processor:introuvable
if "${k[@]}" rollout status deployment/processor --timeout=25s; then
  echo 'Le rollout aurait dû échouer' >&2
  exit 1
fi
"${k[@]}" get pods -l app=processor
"${k[@]}" rollout undo deployment/processor
"${k[@]}" rollout status deployment/processor --timeout=90s
test "$("${k[@]}" get deployment processor -o jsonpath='{.spec.template.spec.containers[0].image}')" = atelier-processor:lab
# Un port-forward était lié à un Pod, pas au Deployment : reconnecter après rollback.
kill "${pids[1]}" 2>/dev/null || true
wait "${pids[1]}" 2>/dev/null || true
"${k[@]}" port-forward --address 127.0.0.1 svc/processor 8002:8002 >"$tmp/processor.log" 2>&1 &
pids[1]="$!"
wait_port 8002
bash scripts/smoke.sh
