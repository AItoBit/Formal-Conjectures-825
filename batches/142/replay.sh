#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 799 800 801 802 803; do python3 "$i.py"; done
testbin=$(mktemp)
trap 'rm -f "$testbin"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra -Werror 800.cpp -o "$testbin"
"$testbin"
