#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 666 695 696 697 698; do python3 "$i.py"; done
