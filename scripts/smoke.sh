#!/usr/bin/env bash
set -euo pipefail
kubectl -n dev port-forward service/rover 18080:80 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
url=http://127.0.0.1:18080
curl -fsS --retry 12 --retry-all-errors --retry-delay 1 "$url/health"
echo
curl -fsS "$url/speed?x=1" | tee results/"$1".json
echo
python3 - "$1" <<'PY'
import json, sys
expected = sys.argv[1]
data = json.load(open("results/" + expected + ".json"))
if data["version"] != expected or data["speed"] != 0:
    raise SystemExit("Smoke test failed")
print("PASS: stop at 1 m, version", expected)
PY
