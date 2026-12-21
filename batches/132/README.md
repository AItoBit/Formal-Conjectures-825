# Batch 132 · Local IDs 741, 742, 743, 744, 745

21 December 2026 · [Prior review](../131/README.md) · [Results](../../RESULTS.md)

Lean verifies Moser's example against the universal weighted assertion. Four further results concern divisor sums, cycle weights, ramification and cuts.

| ID | Evidence | Submission decision |
|---|---|---|
| [741](741.md) | Moser’s construction for coefficients 1 and 2 refutes the weighted statement in Lean. | Human review and issue needed for the citation change. No Palomar proof link. · [Related PR #10030](https://github.com/google-deepmind/formal-conjectures/pull/10030) |
| [742](742.md) | Continuum many targets in each open interval with one-sided error below 1/n. | Exceptional targets uncontrolled. · [Related PR #10026](https://github.com/google-deepmind/formal-conjectures/pull/10026) |
| [743](743.md) | Forcing subdivisions and all orders through seven for modulus three. | No general graph argument. · [Related PR #10020](https://github.com/google-deepmind/formal-conjectures/pull/10020) |
| [744](744.md) | An unramified layer yields a sufficient condition for prescribed automorphism groups. | Such a layer is unavailable in general. · [Related PR #10018](https://github.com/google-deepmind/formal-conjectures/pull/10018) |
| [745](745.md) | A partition criterion settles a class of line graphs. | No reduction for all input graphs. · [Related PR #9973](https://github.com/google-deepmind/formal-conjectures/pull/9973) |

The two 741 files are alternative compilations of the same proof, counted once. The second uses Mathlib alone and has no import of the open conjecture. The proposed status-only patch is separate. Its independent build was requested, with no claim of success in this record. No new proof of the unweighted Erdős–Turán conjecture follows. The remaining four results are written or computational.

[Standalone.lean](Standalone.lean) passed [CI 50740277989](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50740277989).

```
2026-12-21T06:11:34.3098842Z 'Batch132.exactCount' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T06:11:34.3099706Z 'Batch132.refutation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Split.lean](Split.lean) passed [CI 50739578282](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50739578282).

```
2026-12-21T06:05:34.0607823Z 'Batch132.exactCount' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T06:05:34.0609182Z 'Batch132.refutation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite132.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
