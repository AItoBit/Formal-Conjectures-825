# Batch 131 · Local IDs 736, 737, 738, 739, 740

21 December 2026 · [Prior review](../130/README.md) · [Results](../../RESULTS.md)

A simple-group reduction and four partial bounds or reductions for Fiori's conjectures.

| ID | Evidence | Submission decision |
|---|---|---|
| [736](736.md) | Reduction to a sharp inequality for single simple factors. Checked 58 subgroup classes. | Unrestricted simple groups remain. · [Related PR #10037](https://github.com/google-deepmind/formal-conjectures/pull/10037) |
| [737](737.md) | Single exceptional class at odd doubling and rational bounds through 4096. | No uniform upper bound. · [Related PR #10032](https://github.com/google-deepmind/formal-conjectures/pull/10032) |
| [738](738.md) | A collision criterion and a strict boundary check at 570. | Missing residue not forced for every modulus. · [Related PR #10032](https://github.com/google-deepmind/formal-conjectures/pull/10032) |
| [739](739.md) | Even upper-tail reduction and arbitrarily long initial delays. | Delays fall short of the desired scale. · [Related PR #10032](https://github.com/google-deepmind/formal-conjectures/pull/10032) |
| [740](740.md) | Lower limit reduction discards moduli twice an odd number. | Full lower envelope unproved. · [Related PR #10032](https://github.com/google-deepmind/formal-conjectures/pull/10032) |

The two Lean lemmas concern certificates and initial composite runs only. The finite interval calculations reproduce a small range of a much larger computation in the literature. Neither a finite prefix nor a conditional tail estimate resolves a limit question.

**Prior review.** Revisited [results](../../RESULTS.md), [earlier candidates](../115/submission-review.md) and recent changes. AItoBit bibliography [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) for 406 remains open and [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) for 209 merged. AItoBit's [#10951](https://github.com/google-deepmind/formal-conjectures/pull/10951) and [#11012](https://github.com/google-deepmind/formal-conjectures/pull/11012) remain open for 707 and 765. Open third-party submissions [#10749](https://github.com/google-deepmind/formal-conjectures/pull/10749), [#10748](https://github.com/google-deepmind/formal-conjectures/pull/10748), [#8937](https://github.com/google-deepmind/formal-conjectures/pull/8937), [#10492](https://github.com/google-deepmind/formal-conjectures/pull/10492) cover related work for 692, 693, 712–713 and 775 respectively. For pre-batch 757, main acquired Tx757Matching.lean separately. Its final claim uses a local model. The same problem already has third-party draft [#7661](https://github.com/google-deepmind/formal-conjectures/pull/7661) and open [#8632](https://github.com/google-deepmind/formal-conjectures/pull/8632). No duplicate. These are targeted status checks, not fresh verification of all prior proofs.

[Lift.lean](Lift.lean) passed [CI 50739749677](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50739749677).

```
2026-12-21T06:06:54.2073273Z 'Batch131.certificate' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T06:06:54.2074169Z 'Batch131.initialGap' depends on axioms: [propext, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite131.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
