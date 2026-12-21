#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 704 705 706 708 709; do python3 "$i.py"; done
