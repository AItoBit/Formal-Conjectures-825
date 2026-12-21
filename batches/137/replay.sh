#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 773 774 776 777 778; do python3 "$i.py"; done
