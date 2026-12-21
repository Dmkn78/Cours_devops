#!/usr/bin/env bash
# Optional models: outside the installation and the test suite. No account needed.
set -euo pipefail
out="${1:-models}"
mkdir -p "$out/whisper"
whisper=https://huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo/resolve/0a363e9161cbc7ed1431c9597a8ceaf0c4f78fcf
qwen=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/9217f5db79a29953eb74d5343926648285ec7e67/qwen2.5-0.5b-instruct-q4_k_m.gguf
verify() { printf '%s  %s\n' "$2" "$1" | sha256sum --check --status; }
fetch_checked() {
  local url="$1" dest="$2" hash="$3"
  if [[ -f "$dest" ]] && verify "$dest" "$hash"; then return; fi
  curl -fL --retry 2 -o "$dest.partial" "$url"
  verify "$dest.partial" "$hash" || { echo "Empreinte invalide : $dest.partial" >&2; exit 1; }
  mv -- "$dest.partial" "$dest"
}
for f in config.json preprocessor_config.json tokenizer.json vocabulary.json; do
  curl -fLsS --retry 2 "$whisper/$f" -o "$out/whisper/$f"
done
fetch_checked "$whisper/model.bin" "$out/whisper/model.bin" e76620f83d5f5b69efd3d87e3dc180c1bd21df9fbebacfd4335e5e1efcc018da
fetch_checked "$qwen" "$out/qwen.gguf" 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
echo "Modèles vérifiés et disponibles dans $out."
