#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 731 732 733 734 735; do python3 "$i.py"; done
