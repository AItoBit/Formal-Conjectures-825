#!/bin/sh
# Run in a Formal Conjectures checkout at 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
lake --wfail build FormalConjectures/Arxiv/1701.08900/SecondMoment.lean
curl -fsSL 'https://raw.githubusercontent.com/lefttosolve2/open-math-agents/4093c8c2eb4234db381283cd2a425ab95bcf1e39/proofs/Arxiv.1701.08900.second_moment_one_extra_worker.lean' -o "$d/Check.lean"
echo "9d36229cfcf2d74c9cb1d32e3cef4e56afd16d582f8d2408855697428c840208  $d/Check.lean" | sha256sum -c -
sed -i 's/prod_le_prod /prod_le_prod₀ /g;s/prod_le_one /prod_le_one₀ /g' "$d/Check.lean"
cat "$(dirname "$0")/Replay.lean" >> "$d/Check.lean"
lake env lean "$d/Check.lean"
