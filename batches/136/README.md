# Batch 136 · Local IDs 768, 769, 770, 771, 772

21 December 2026 · [Prior review](../135/README.md) · [Results](../../RESULTS.md)

Two proposed written answers via one separation lemma and three partial results.

| ID | Evidence | Submission decision |
|---|---|---|
| [768](768.md) | Alternating parts suffice for complete multipartite graphs. | Missing edges disrupt cancellation. · [Related PR #9877](https://github.com/google-deepmind/formal-conjectures/pull/9877) |
| [769](769.md) | Proposed separation proof for reverse replies above an explicit threshold. | Needs independent review and formal construction of the padded permutation. · [Related PR #9865](https://github.com/google-deepmind/formal-conjectures/pull/9865) |
| [770](770.md) | The same threshold gives a second-player win via a Lean-checked implication. | Depends on the written proof of 769. · [Related PR #9865](https://github.com/google-deepmind/formal-conjectures/pull/9865) |
| [771](771.md) | Two disjointness tests for recurrence ranges. | Other levels remain. · [Related PR #9879](https://github.com/google-deepmind/formal-conjectures/pull/9879) |
| [772](772.md) | Diameter tour for four points and monotone subdivisions. | Not all sets have this structure. · [Related PR #9871](https://github.com/google-deepmind/formal-conjectures/pull/9871) |

**Two related answers, one argument.** [769](769.md) proposes an explicit quartic threshold for Ulfarsson's Conjecture 2.9. [770](770.md) derives the stated consequence. This is AI-generated mathematical work for independent review. The [original issue](https://github.com/google-deepmind/formal-conjectures/issues/9864) concerned the formulation, and closed. The issue and PR searches did not locate an existing resolution. No independent publication of the proposed proof or accepted Palomar entry is claimed. A combined status proposal would need human review and a human-written issue and description. No OpenAI solution file was implicated.

[Support.lean](Support.lean) checks minimal support for abstract subset labels and the induction for a family of positions given legality and closure. The representation by labels and the verification of legality for avoidance classes are written only.

[CI 50749409833](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50749409833)

```
2026-12-21T07:19:23.9902694Z 'Support136.thin' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T07:19:23.9903747Z 'Support136.play' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Reply.lean](Reply.lean) proves the implication on the exact imported predicates. Its first run failed on a missing module docstring, corrected before this rerun.

[CI 50748867597](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50748867597)

```
2026-12-21T07:14:57.1230021Z 'Batch136.fromReply' depends on axioms: [propext, Quot.sound]
2026-12-21T07:14:57.1230687Z 'Batch136.eventual' depends on axioms: [propext, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite136.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
