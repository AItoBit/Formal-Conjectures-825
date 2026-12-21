# Batch 141 · Local IDs 794, 795, 796, 797, 798

21 December 2026 · [Prior review](../140/README.md) · [Results](../../RESULTS.md)

Kintali's external result for 797 and a period-sixteen coloring certificate for a specific decic, with three more partial results.

| ID | Evidence | Submission decision |
|---|---|---|
| [794](794.md) | Restrictions when the odd member has at most two distinct prime factors. | No unbounded family. · [Related PR #9828](https://github.com/google-deepmind/formal-conjectures/pull/9828) |
| [795](795.md) | A sufficient test using the area of the central symmetral. | Restricted case and existing documentation change. · [Related PR #10557](https://github.com/google-deepmind/formal-conjectures/pull/10557) |
| [796](796.md) | The same test suffices with edge directions. | General quadrilaterals remain necessary. · [Related PR #9853](https://github.com/google-deepmind/formal-conjectures/pull/9853) |
| [797](797.md) | Kintali's deterministic theorem with a marginal and encoding audit. | Existing third-party status PR, no Lean solution claimed. · [Related PR #8936](https://github.com/google-deepmind/formal-conjectures/pull/8936) |
| [798](798.md) | Period-sixteen certificate for a leading-two decic. | The general algebraic case remains. · [Related PR #9851](https://github.com/google-deepmind/formal-conjectures/pull/9851) |

[Lean check](PeriodSixteen.lean) · [Actions](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50768644483) · [Workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/48a8f16665f24c410adcad369a75ddc9e6dcae97/.github/workflows/verify-141.yml). Only the listed lemmas were checked, with warnings as errors against the upstream revision below.

```
2026-12-21T09:24:20.2004608Z 'Research825.cyclicCert' depends on axioms: [propext]
2026-12-21T09:24:20.2013491Z 'Research825.color_of_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The two Lean checks concern 798 only. Python uses SymPy 1.14.0 for that entry. Kintali's deterministic theorem and the Petty bound are external inputs. We checked hypotheses and consequences rather than reproducing those proofs.

[AItoBit #10956](https://github.com/google-deepmind/formal-conjectures/pull/10956) already qualifies the Kuperberg bound in the introduction. Its diff and the latest review were checked. No further edit indicated. The closure explanation in #10557 specifically discourages submitting isolated solved bounds. The third-party game status change is distinct from a formal proof. Earlier #10923 remains open without an outstanding change request.

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite141.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
