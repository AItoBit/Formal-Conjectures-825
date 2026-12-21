#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 779 780 781 782 783; do python3 "$i.py"; done
