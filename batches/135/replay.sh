#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 762 763 764 766 767; do python3 "$i.py"; done
