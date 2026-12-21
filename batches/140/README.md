# Batch 140 · Local IDs 789, 790, 791, 792, 793

21 December 2026 · [Prior review](../139/README.md) · [Results](../../RESULTS.md)

A counting implication in Lean, collinear bounds, local solubility for triangular pairs and a parity restriction.

| ID | Evidence | Submission decision |
|---|---|---|
| [789](789.md) | Elementary O(X^(5/6)) bound and conditional infinitude in Lean. | No logarithmic asymptotic. · [Related PR #9837](https://github.com/google-deepmind/formal-conjectures/pull/9837) |
| [790](790.md) | At most four for collinear signed triples. | The other variants in the linked PR do not cover general triangles. · [Related PR #9441](https://github.com/google-deepmind/formal-conjectures/pull/9441) |
| [791](791.md) | At most n(n−1) in the collinear Morse case. | No uniform bound for arbitrary geometry. · [Related PR #9441](https://github.com/google-deepmind/formal-conjectures/pull/9441) |
| [792](792.md) | All permitted classes have witnesses modulo every modulus. | The integer existence question survives. · [Related PR #9835](https://github.com/google-deepmind/formal-conjectures/pull/9835) |
| [793](793.md) | A logarithmic bound for the odd-sum subfamily at odd multipliers. | No infinitude argument. · [Related PR #9828](https://github.com/google-deepmind/formal-conjectures/pull/9828) |

[Lean check](Counting.lean) · [Actions](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50767388490) · [Workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/a8f629e109404996644f4c7a0dfdb866b5437412/.github/workflows/verify-140.yml). Only the listed lemmas were checked, with warnings as errors against the upstream revision below.

```
2026-12-21T09:17:10.3025907Z 'Research825.infinite_of_count_law' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The formal implication is 789 ⇒ 788. All mathematical estimates are written arguments. Use SymPy 1.14.0 for the exact root counts. The literature check used the indexed text of Fang and Bagchi–Zhou-Zheng, the Maxwell paper and the source description of Fatehizadeh–Luca. No exhaustive literature coverage is implied.

**Earlier work.** AItoBit's bibliography [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) for 406 is open and [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) for 209 merged. The register includes the pre-batch evidence for 209, 757 and 775. For 757, third-party draft [#7661](https://github.com/google-deepmind/formal-conjectures/pull/7661) and open [#8632](https://github.com/google-deepmind/formal-conjectures/pull/8632) overlap. Open third-party PRs [#10902](https://github.com/google-deepmind/formal-conjectures/pull/10902), [#10492](https://github.com/google-deepmind/formal-conjectures/pull/10492) and [#8758](https://github.com/google-deepmind/formal-conjectures/pull/8758) cover 766, 775 and 787 respectively. No new evidence displaces [139's prior audit](../139/earlier.md).

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite140.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
