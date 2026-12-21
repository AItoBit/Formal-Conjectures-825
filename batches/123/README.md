# Batch 123 · Local IDs 666, 695, 696, 697, 698

21 December 2026 · [Prior review](../122/README.md) · [Results](../../RESULTS.md)

A sieve on dyadic progressions, an eight-product tensor, a radius cutoff and a symbolic seed check.

| ID | Evidence | Submission decision |
|---|---|---|
| [666](666.md) | Uniform dyadic sieve and one composite progression. | Sieve survivors need not be prime. · [Related PR #1786](https://github.com/google-deepmind/formal-conjectures/pull/1786) |
| [695](695.md) | Three full differential ranks at third dimensions 21–23. | No proof for every format. · [Related PR #7046](https://github.com/google-deepmind/formal-conjectures/pull/7046) |
| [696](696.md) | Explicit complex 4 × 4 × 4 tensor of exact rank eight. | The maximum still needs determination. · [Related PR #7047](https://github.com/google-deepmind/formal-conjectures/pull/7047) |
| [697](697.md) | Weighted argument excludes radii above 41. | Small-radius classification remains incomplete. · [Related PR #10376](https://github.com/google-deepmind/formal-conjectures/pull/10376) |
| [698](698.md) | All integer seeds of lengths 1–10 terminate. | No argument for arbitrary lengths. · [Related PR #7049](https://github.com/google-deepmind/formal-conjectures/pull/7049) |

**Scope.** Run sh replay.sh with assertions enabled in Python 3.11. Only the two results for Woodall indices congruent to five modulo six were checked in Lean. The finite reductions and algebraic arguments are separate. ChatGPT agents tensor and arrays contributed their reports and experiments. The lead also checked the radical-basis argument, the weighted row inequality and the Cauchy cutoff.

**Submission review.** Searched both upstreams and included drafts. AItoBit's #7046, #7047 and #7049 were merged. Third-party [#11015](https://github.com/google-deepmind/formal-conjectures/pull/11015) targets three slices and [#10139](https://github.com/google-deepmind/formal-conjectures/pull/10139) concerns matrices. Neither answers the cube maximum problem. No complete result for any of the five targets or verified correction to OpenAI's work. See the [previous audit](../122/README.md).

[Progression.lean](Progression.lean) passed [CI 50719440275](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50719440275).

```
2026-12-21T03:16:45.1192329Z 'Batch123.divisor' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T03:16:45.1193054Z 'Batch123.exclusion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are now tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite123.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. No external dependency graph was independently rebuilt.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
