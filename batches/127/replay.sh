#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 715 716 717 718 719; do python3 "$i.py"; done
python3 check716.py
