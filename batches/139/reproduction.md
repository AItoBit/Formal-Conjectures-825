# Reproducing the checks

Use separate disposable checkouts. Set CHECKS to the absolute path of this batch directory. For the Python experiments use CPython 3.12 with assertions enabled and run `sh "$CHECKS/replay.sh"`. The [earlier submission review](earlier.md) has its own check against untouched upstream sources.

## External proof of 787

At [wiseguy325's commit](https://github.com/wiseguy325/formal-conjectures/tree/cd934b98ebf794009f3fdd566792b96616a8acae) with Lean 4.33.1 run

```sh
lake exe cache get
lake --wfail build FormalConjectures/Arxiv/2607.08630/BalisterGyoriSchelp.lean
lake env lean -DwarningAsError=true "$CHECKS/CheckBGS.lean"
```

The abbreviations in [Fp.lean](https://github.com/wiseguy325/formal-conjectures/blob/cd934b98ebf794009f3fdd566792b96616a8acae/FormalConjecturesForMathlib/Data/ZMod/Fp.lean) expand 𝔽₂ s to Fin s → ZMod 2 at all three revisions checked (catalog, current upstream and PR). Rebuilding the PR verifies its own pinned environment, without a port to Lean 4.34.1.

## External proof of 786

At [Renneson's commit](https://github.com/sidequestbob/fonollosa-minimum-modulus/tree/e6ccf3cfecc7f4f59521d5d495be477a24771944/lean) in the lean directory with Lean 4.33.1 run

```sh
python3 "$CHECKS/audit_dependencies.py" . > audit.csv
cmp audit.csv "$CHECKS/dependencies.csv"
lake exe cache get
export LEAN_NUM_THREADS=3
sed -i '/^globs = /d' lakefile.toml
lake build +Fonollosa
lake env lean -s32768 -DwarningAsError=true "$CHECKS/CheckMinimum.lean"
```

The build-only adjustment allows Lake to discover library submodules under the declared roots. The comparison uses the two source definitions with A.card spelled out, in a separate namespace. It does not import the upstream placeholder. Consult the batch record for the actual status of the replay.

## Upstream compatibility

At [Formal Conjectures 280e5a84](https://github.com/google-deepmind/formal-conjectures/tree/280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6) with Lean 4.34.1 run

```sh
lake exe cache get
lake --wfail build FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean
lake env lean -DwarningAsError=true "$CHECKS/PrefixSpacing.lean"
git apply "$CHECKS/786-status.patch"
lake --wfail build FormalConjectures/Arxiv/2607.08366/MinModulus.lean
```

The last command checks a proposed status and citation edit. It leaves the existing upstream proof placeholder in place. It cannot certify the proof. No fresh-environment kernel replay or compilation of the entire upstream repository is claimed.
