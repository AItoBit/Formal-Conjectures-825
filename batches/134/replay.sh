#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
for i in 756 758 759 760 761; do python3 "$i.py"; done
