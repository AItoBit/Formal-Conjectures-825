#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 768 769 770 771 772; do python3 "$i.py"; done
