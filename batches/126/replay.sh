#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 710 711 712 713 714; do python3 "$i.py"; done
