#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 784 785 786 787 788; do python3 "$i.py"; done
