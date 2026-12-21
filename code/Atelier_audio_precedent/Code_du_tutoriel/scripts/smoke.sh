#!/usr/bin/env bash
set -euo pipefail
python3 scripts/make_wav.py
python3 scripts/chain.py essai.wav > smoke.json
python3 -c 'import json; d=json.load(open("smoke.json")); assert d["transcription"]["backend"]=="fixture"; assert d["résultat"]["summary"]; print("Flux HTTP validé en mode fixture")'
