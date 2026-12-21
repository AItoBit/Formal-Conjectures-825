#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 746 747 748 749 755; do python3 "$i.py"; done
