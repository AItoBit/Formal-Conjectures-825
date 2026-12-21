#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 741 742 743 744 745; do python3 "$i.py"; done
