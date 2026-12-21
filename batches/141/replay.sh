#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 794 795 796 797 798; do python3 "$i.py"; done
