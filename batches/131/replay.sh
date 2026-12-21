#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
for i in 736 737 738 739 740; do python3 "$i.py"; done
