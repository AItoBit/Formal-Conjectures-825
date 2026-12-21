# Batch 129 · Local IDs 726, 727, 728, 729, 730

21 December 2026 · [Prior review](../128/README.md) · [Results](../../RESULTS.md)

Five partial results including a Gibbs limit calculation and exact symmetry tests.

| ID | Evidence | Submission decision |
|---|---|---|
| [726](726.md) | A common lattice coset suffices by encoding the fiber equations. | The general translation witness may lack this structure. · [Related PR #10035](https://github.com/google-deepmind/formal-conjectures/pull/10035) |
| [727](727.md) | An atomic limit tests a proposed disproof in the two-by-three model. | No invariant atomless counterexample. · [Related PR #3835](https://github.com/google-deepmind/formal-conjectures/pull/3835) |
| [728](728.md) | An invariant kernel obstruction and exact checks at p = 3 and 5. | No general nonsingularity proof. · [Related PR #10382](https://github.com/google-deepmind/formal-conjectures/pull/10382) |
| [729](729.md) | Minimum 31 within a rotated small integer cube plus at most two outside rays. | Arbitrary ray configurations remain. · [Related PR #10386](https://github.com/google-deepmind/formal-conjectures/pull/10386) |
| [730](730.md) | A strict local bound and an exact-support caveat. | Global proof chain not independently established. · [Related PR #4618](https://github.com/google-deepmind/formal-conjectures/pull/4618) |

**Review.** The Lean lemma for 727 propagates one nonzero entry under explicit symbolic inequalities. The identification of the transition rules, estimates and proposed manuscript objection remain written arguments for human review. For 729 the exhaustive calculation uses a restricted family in real dimension three. The external manuscript in 730 needs a separate proof audit. None of the linked third-party formulations warrants a duplicate submission, and the plane question is distinct from OpenAI's three-dimensional result. No new PR identified as eligible under the [submission review](../119/README.md).

[Diagonal.lean](Diagonal.lean) passed [CI 50732716679](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50732716679).

```
2026-12-21T05:12:34.5972100Z 'Batch129.diagonal' depends on axioms: [propext, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite129.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
