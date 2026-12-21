#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 789 790 791 792 793; do python3 "$i.py"; done
