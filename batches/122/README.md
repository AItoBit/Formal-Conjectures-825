# Batch 122 · Local IDs 661, 662, 663, 664, 665

21 December 2026 · [Prior review](../121/README.md) · [Results](../../RESULTS.md)

Power transport, a failed overlap criterion and a joint Wilson–Wolstenholme lift.

| ID | Evidence | Submission decision |
|---|---|---|
| [661](661.md) | Exponent sieve and transport in Lean. | The exponent varies. · [Related PR #5311](https://github.com/google-deepmind/formal-conjectures/pull/5311) |
| [662](662.md) | Five-million cutoff and near-hit audit. | No witness or exhaustive exclusion. · [Related PR #5311](https://github.com/google-deepmind/formal-conjectures/pull/5311) |
| [663](663.md) | Two-tree test and counterexample to its sufficiency as a uniform method. | The general overlap estimate is missing. · [Related PR #10987](https://github.com/google-deepmind/formal-conjectures/pull/10987) |
| [664](664.md) | Unique local scales and translation law. | No unbounded family at scale one. · [Related PR #4789](https://github.com/google-deepmind/formal-conjectures/pull/4789) |
| [665](665.md) | Valuation at every positive shift of both known examples. | Variable shifts do not force new primes. · [Related PR #8200](https://github.com/google-deepmind/formal-conjectures/pull/8200) |

**Scope.** Run sh replay.sh with assertions enabled in Python 3.11. The Lean results concern forward power transport, its infinite-set consequence and a small exclusion at base 47. The remaining arguments are written or computational. ChatGPT agents wilf122 and wilson122 contributed the semigroup and factorial reports.

**Submission review.** Searched both upstreams including drafts. Third-party #5311 introduced the base questions. The Wilf and Wolstenholme links concern special cases or equivalences. No full solution or verified OpenAI correction here. Rechecked AItoBit citations [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) (406) and #10984 (584), both open, and merged #10579 (209). Tests or bounds #10998 (646), #10951 (707) and #11004 (765) are open and non-draft. The last has moved out of draft. Third-party #9398 (006), #10394 (621) and #10492 (775) remain open. No duplicate or edit warranted. Earlier evidence including pre-batch records was checked against the prior register and RESULTS. [Submission constraints](../119/README.md) and [unresolved checks](../115/submission-review.md) still apply. No external build inferred from the three additional Lean files on main.

[Powers.lean](Powers.lean) passed [CI 50718955386](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50718955386).

```
2026-12-21T03:13:31.9190581Z 'Batch122.transport' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T03:13:31.9192256Z 'Batch122.lift_set' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T03:13:31.9193062Z 'Batch122.bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are now tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite122.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. No external dependency graph was independently rebuilt.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.

**235.** Third-party [#11020](https://github.com/google-deepmind/formal-conjectures/pull/11020) is an open proof-link proposal conditional on NP = coNP. It does not answer the unconditional question.
