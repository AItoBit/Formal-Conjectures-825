# Batch 135 · Local IDs 762, 763, 764, 766, 767

21 December 2026 · [Prior review](../134/README.md) · [Results](../../RESULTS.md)

Three external answers, a quantitative grid argument and partial results on block extension and exponent classes.

| ID | Evidence | Submission decision |
|---|---|---|
| [762](762.md) | Heddon gives the general degree-two answer. | Existing third-party status PR. · [Related PR #10900](https://github.com/google-deepmind/formal-conjectures/pull/10900) |
| [763](763.md) | Extension criterion for blocks including interaction forests. | Higher degree in general remains. · [Related PR #9435](https://github.com/google-deepmind/formal-conjectures/pull/9435) |
| [764](764.md) | Exact low-digit survivor counts and a sublinear bound. | Cannot exclude every exceptional exponent. · [Related PR #9927](https://github.com/google-deepmind/formal-conjectures/pull/9927) |
| [766](766.md) | Han Wu’s counterexample replayed in Lean with the source definitions. | Third-party refutation pending upstream. · [Related PR #10902](https://github.com/google-deepmind/formal-conjectures/pull/10902) |
| [767](767.md) | External answer 2n−2 with an independent check for n=3. | Two existing status proposals. · [Related PR #10875](https://github.com/google-deepmind/formal-conjectures/pull/10875) |

The [degree-two specification](https://github.com/9mdlr975/strong-coloring-cycles-four/blob/e11d0c2604f641f06d138630eafd1fb3972a6f09/StrongColoringFour/Spec/Defs.lean) uses the same degree disjunction and nonempty block condition. Neither Heddon's nor Hoogendijk's full dependency graph was rebuilt here. For 767 both [#10874](https://github.com/google-deepmind/formal-conjectures/pull/10874) and [#10875](https://github.com/google-deepmind/formal-conjectures/pull/10875) are open.

For 766 we replayed Han Wu's proof after replacing its local voting definitions with the live Formal Conjectures module. The first run failed on a missing module docstring. The corrected [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/d8c04bb9d44e682d494d8cf375c40883a194961f/.github/workflows/verify-135.yml) runs with warnings as errors. Only the original negative conclusion was machine checked. The polynomial evaluation variant in the notes is written work.

[CI 50749123323](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50749123323)

```
2026-12-21T07:16:59.8388189Z 'MajorityProof.not_growthExponent_isBigO' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite135.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
