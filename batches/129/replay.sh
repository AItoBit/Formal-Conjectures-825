#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 726 727 728 729 730; do python3 "$i.py"; done
