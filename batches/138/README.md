# Batch 138 · Local IDs 779, 780, 781, 782, 783

21 December 2026 · [Prior review](../137/README.md) · [Results](../../RESULTS.md)

Five partial results including a limitation on deleting points from optimal additive bases.

| ID | Evidence | Submission decision |
|---|---|---|
| [779](779.md) | Endpoint-spacing obstruction when the longest exterior path has k vertices. | Remaining attachment patterns and longer paths. · [Related PR #9535](https://github.com/google-deepmind/formal-conjectures/pull/9535) |
| [780](780.md) | Sharp target under a local codegree bound. | High codegrees remain. · [Related PR #9846](https://github.com/google-deepmind/formal-conjectures/pull/9846) |
| [781](781.md) | Two sizes without removable elements modulo twenty. | No eventual bound. · [Related PR #9848](https://github.com/google-deepmind/formal-conjectures/pull/9848) |
| [782](782.md) | A bounded gap deficit would give an infinite bounded basis. | Conditional obstruction only. · [Related PR #9848](https://github.com/google-deepmind/formal-conjectures/pull/9848) |
| [783](783.md) | Parity-refined energy bounds. | Uniform decay unresolved. · [Related PR #9848](https://github.com/google-deepmind/formal-conjectures/pull/9848) |

[Shared enumeration](basis.py) uses ordered sums. The three Ruzsa questions are due to Yuchen Ding, Huixi Li, Junfeng Li, Wei Niu and Xiamiao Zhao. These are written arguments and finite checks only. No Lean compilation is claimed for this batch.

**Prior audit.** The updated third-party proposal [#10987](https://github.com/google-deepmind/formal-conjectures/pull/10987) for ID 663 concerns small embedding dimensions and remains open. The [769](../136/769.md) separation proof and [770](../136/770.md) consequence still require independent review of the padding step. The search for 2603.16004 returned the original formulation [#9865](https://github.com/google-deepmind/formal-conjectures/pull/9865). No new human-authored submission materials were established.

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite138.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
