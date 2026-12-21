#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 699 700 701 702 703; do python3 "$i.py"; done
