# Batch 128 · Local IDs 721, 722, 723, 724, 725

21 December 2026 · [Prior review](../127/README.md) · [Results](../../RESULTS.md)

Five partial results, including a suffix count for long trajectories and a separation estimate for Welch permutations.

| ID | Evidence | Submission decision |
|---|---|---|
| [721](721.md) | Image reduction in Lean and an exact check through 160 digits. | Suffix sparsity still allows exceptions. · [Related PR #7200](https://github.com/google-deepmind/formal-conjectures/pull/7200) |
| [722](722.md) | Support measure at least twice the domain measure. | No example or exclusion for all supports. · [Related PR #6482](https://github.com/google-deepmind/formal-conjectures/pull/6482) |
| [723](723.md) | A summability criterion extracts a spectral fiber. | Infinite components can evade it. · [Related PR #6590](https://github.com/google-deepmind/formal-conjectures/pull/6590) |
| [724](724.md) | Hamming separation from each Welch word. | Distant alternatives remain. · [Related PR #10378](https://github.com/google-deepmind/formal-conjectures/pull/10378) |
| [725](725.md) | Rough terms with many distinct prime factors on progressions. | No infinitude of prime terms. · [Related PR #8156](https://github.com/google-deepmind/formal-conjectures/pull/8156) |

**Submission review.** Searched both upstreams including drafts. The links in the table concern third-party statements. None of the five arguments closes its general question. No correction to OpenAI work identified. [Earlier candidates](../115/submission-review.md) and [submission requirements](../119/README.md) remain relevant. No new human-reviewed submission package was identified.

**Prior results rechecked.** AItoBit bibliography for 406 [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) is open and for 209 [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) merged. AItoBit's bound for 707 [#10951](https://github.com/google-deepmind/formal-conjectures/pull/10951) and status change for 765 [#11012](https://github.com/google-deepmind/formal-conjectures/pull/11012) remain open. Third-party Palomar links for 692 [#10749](https://github.com/google-deepmind/formal-conjectures/pull/10749) and 693 [#10748](https://github.com/google-deepmind/formal-conjectures/pull/10748), 775 [#10492](https://github.com/google-deepmind/formal-conjectures/pull/10492) and the Pittel submission related to 712–713 [#8937](https://github.com/google-deepmind/formal-conjectures/pull/8937) are open. All checked PRs were non-draft. These are status checks only. Prior proof certificates were not rerun.

[Threshold.lean](Threshold.lean) passed [CI 50732621241](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50732621241).

```
2026-12-21T05:11:31.8185522Z 'Batch128.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T05:11:31.8186667Z 'Batch128.image_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite128.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
