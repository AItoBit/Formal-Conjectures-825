#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 721 722 723 724 725; do python3 "$i.py"; done
