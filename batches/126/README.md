# Batch 126 · Local IDs 710, 711, 712, 713, 714

21 December 2026 · [Prior review](../125/README.md) · [Results](../../RESULTS.md)

Two external refutations by Tohid Atashbar from one example, plus three partial results.

| ID | Evidence | Submission decision |
|---|---|---|
| [710](710.md) | An alternating-pair obstruction plus an unverified external claim by Heugh. | General proof not independently inspected. · [Related PR #9261](https://github.com/google-deepmind/formal-conjectures/pull/9261) |
| [711](711.md) | A flag bound and optimal residual rank for one or two terms. | Balanced range remains. · [Related PR #8018](https://github.com/google-deepmind/formal-conjectures/pull/8018) |
| [712](712.md) | Atashbar refutes the universal assertion with constant imbalance one. | Already proposed by bocowgill. · [Related PR #8937](https://github.com/google-deepmind/formal-conjectures/pull/8937) |
| [713](713.md) | Atashbar’s one-extra-worker refutation and separate exact moment tests. | Same refutation and upstream PR. · [Related PR #8937](https://github.com/google-deepmind/formal-conjectures/pull/8937) |
| [714](714.md) | Dual restriction and exact facet audit of the 15-vertex witness. | The minimum remains undetermined. · [Related PR #9564](https://github.com/google-deepmind/formal-conjectures/pull/9564) |

**Scope.** ChatGPT agents tuples and poly contributed 710–711 and 714. No builds of the Heugh or Folkerts projects. Both upstream searches included drafts. No OpenAI correction identified. Third-party [#8937](https://github.com/google-deepmind/formal-conjectures/pull/8937) already addresses both negative answers. No duplicate submission.

**Lean audit.** The [unchanged proof](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50726234008) failed against current Mathlib, with errors and sorryAx. Discard that output. [Reproduction](replay-lean.sh) checks SHA-256 9d36229cfcf2d74c9cb1d32e3cef4e56afd16d582f8d2408855697428c840208 before changing eight uses of prod_le_prod and two of prod_le_one to the corresponding subscript-zero lemmas with nonnegative hypotheses. No proof step or target was removed. The appended file checks the universal negation and prints its axioms together with those of the one-extra-worker disproof. The rebuilt file emitted warnings including deprecated names and unused variables. The check accepted warnings, and both axiom reports contain only the standard three. The comparison concerns the exact archived types. This does not certify the stronger asymptotic in the paper.

[Replay.lean](Replay.lean) passed [CI 50726992262](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50726992262).

```
2026-12-21T04:22:20.7009594Z 'Batch126.universal_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T04:22:20.7010125Z 'OMA.disproof' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite126.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
