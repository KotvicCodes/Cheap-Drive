#!/usr/bin/env bash
# Install a saved copy of the official Spread kit. The demo, the week report
# and the kit-free tests need no setup at all.
set -euo pipefail

# The wheel the event published on 13 November 2026. Its download is offline.
kit_sha256=74f93ba5acd17edc17e484bb5ad5a6a200689587461374eb2b13f8af5a214b1c

if [[ $# -ne 1 || ! -f "$1" ]]; then
    echo "Usage: bash scripts/setup.sh path/to/spread-0.1.0-py3-none-any.whl" >&2
    echo "The event host no longer serves this wheel, so you need a saved copy." >&2
    echo "To try Cheap-Drive without it, run: python3 demo.py" >&2
    exit 2
fi

wheel="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python_command="${PYTHON:-python3}"

# Check before touching .venv, then let pip enforce the same checksum on the
# file it installs.
requirement="$("$python_command" - "$wheel" "$kit_sha256" <<'PY'
import hashlib
from pathlib import Path
import sys

wheel, expected = Path(sys.argv[1]), sys.argv[2]
if hashlib.sha256(wheel.read_bytes()).hexdigest() != expected:
    sys.exit("This file is not the original Spread kit: its checksum differs. Nothing was installed.")
print(f"{wheel.as_uri()}#sha256={expected}")
PY
)"

if ! "$python_command" -m venv .venv; then
    if command -v uv >/dev/null 2>&1; then
        echo "Python's venv bootstrap is unavailable; using uv to seed .venv."
        uv venv --python "$python_command" --seed --allow-existing .venv
    else
        echo "Install your Python's venv support (e.g. python3-venv on Debian/Ubuntu), or install uv, then rerun this command." >&2
        exit 1
    fi
fi

.venv/bin/python -m pip install --no-index --no-deps "$requirement"
.venv/bin/python -m pip check
echo "Ready. Activate with: source .venv/bin/activate"
