#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 661 662 663 664 665; do python3 "$i.py"; done
