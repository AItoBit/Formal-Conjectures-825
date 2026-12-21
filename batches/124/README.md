# Batch 124 · Local IDs 699, 700, 701, 702, 703

21 December 2026 · [Prior review](../123/README.md) · [Results](../../RESULTS.md)

External negative answer at 700 with a separate interval argument for all sizes from 46. Four partial results.

| ID | Evidence | Submission decision |
|---|---|---|
| [699](699.md) | Mirror masks and the Golay subfamily. | Arbitrary lengths remain. · [Related PR #10326](https://github.com/google-deepmind/formal-conjectures/pull/10326) |
| [700](700.md) | azakhtyamov’s counterexample plus a separate interval certificate and written extension to all n ≥ 46. | Third-party PR already covers the exact negation. · [Related PR #6966](https://github.com/google-deepmind/formal-conjectures/pull/6966) |
| [701](701.md) | No two-dot extension of a prime-31 Welch core. | Other permutations remain. · [Related PR #8144](https://github.com/google-deepmind/formal-conjectures/pull/8144) |
| [702](702.md) | Mesh reduction and exhaustive periodic tests through six. | Arbitrary schedules remain. · [Related PR #10450](https://github.com/google-deepmind/formal-conjectures/pull/10450) |
| [703](703.md) | Cyclic criterion and an exact all-period two-block optimum. | Eleven external mathematical axioms remain unaudited. · [Related PR #10450](https://github.com/google-deepmind/formal-conjectures/pull/10450) |

**Scope.** Run sh replay.sh with assertions enabled in Python 3.11 and g++ with C++17 support. ChatGPT agents atiyah and averages contributed the helix and ergodic checks. The lead added the odd block and the implicit-function extension, which ChatGPT agent tensor checked separately. This written extension has no Lean verification. The local Lean file treats only a length-four witness and the no-equal-sums consequence for Costas arrays. The [first CI](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50719976833) split dotted arXiv identifiers into directory names. The retry uses source paths.

**Submission review.** Searched both upstreams including drafts. Third-party [#6966](https://github.com/google-deepmind/formal-conjectures/pull/6966) already proposes the exact universal negation and links the proof. Its external log lists only standard axioms. The proof was not independently rebuilt here. The stronger written family would need a separate formalization and human review. Neither the finite searches nor the conditional external proof for 702–703 provides a further eligible submission. No correction to OpenAI's mixing result was established. [Previous status review](../122/README.md) includes pre-batch records and the bibliographic #10923, which remains open.

[Finite.lean](Finite.lean) passed [CI 50720018702](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50720018702).

```
2026-12-21T03:22:43.2351772Z 'Batch124.length_four' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T03:22:43.2352967Z 'Batch124.unique_sum' depends on axioms: [propext, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are now tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite124.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. No external dependency graph was independently rebuilt.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
