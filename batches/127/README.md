# Batch 127 · Local IDs 715, 716, 717, 718, 719

21 December 2026 · [Prior review](../126/README.md) · [Results](../../RESULTS.md)

Rational witnesses for all 15 single deletions, three other partial results and an external affirmative answer at 719.

| ID | Evidence | Submission decision |
|---|---|---|
| [715](715.md) | Rational lifting when elimination leaves at most six facets. | Larger residues remain. · [Related PR #9564](https://github.com/google-deepmind/formal-conjectures/pull/9564) |
| [716](716.md) | All 15 labelled one-vertex deletions of Folkerts’s example admit rational realizations. | Other 14-vertex types remain. · [Related PR #9564](https://github.com/google-deepmind/formal-conjectures/pull/9564) |
| [717](717.md) | Explicit construction and exhaustive small-word checks. | Necessity remains. · [Related PR #10380](https://github.com/google-deepmind/formal-conjectures/pull/10380) |
| [718](718.md) | Weighted column-pair obstruction and finite spectrum screen through 50. | No all-orders exclusion. · [Related PR #8158](https://github.com/google-deepmind/formal-conjectures/pull/8158) |
| [719](719.md) | Jack Ryan’s external proof and comparison of the exact statement, without local rebuild. | Status citation pending registry and human review. · [Related PR #8164](https://github.com/google-deepmind/formal-conjectures/pull/8164) |

**Scope.** ChatGPT agent poly derived the incidence criterion and 13 rational repairs. The lead supplied the two remaining simultaneous deformations and a separate determinant implementation. Agent crystals125 contributed the Butson and Ryser arguments, and golay125 checked Ryan's bridge and Liu–Zhou arithmetic. The Lean lemma concerns only the necessary block-size restriction in 718. A prior check failed the module documentation linter.

**Submission review.** Searched both upstreams including drafts. For 719 the original formulation issue [#8163](https://github.com/google-deepmind/formal-conjectures/issues/8163) closed with the question. A possible status citation is distinct from a Palomar proof link. The [contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require checking the registry for pending work, issue linkage and a build. The [AI conventions](https://mathlib.org/contribute/index.html) require human-written substantive submissions. No human-reviewed status proposal available here. No OpenAI correction identified. A [candidate status patch](719.patch) passed a [targeted module build](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50727574867), without a full project build or a replay of the external solution. The proof file checked separately below is for 718.

[BlockSizes.lean](BlockSizes.lean) passed [CI 50727103178](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50727103178).

```
2026-12-21T04:22:54.9457304Z 'Batch127.sizes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite127.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
