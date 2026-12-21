# Batch 137 · Local IDs 773, 774, 776, 777, 778

21 December 2026 · [Prior review](../136/README.md) · [Results](../../RESULTS.md)

Five partial results including a three-level rotation search and exact rulers for all sizes through 1541.

| ID | Evidence | Submission decision |
|---|---|---|
| [773](773.md) | Sharp cubic tour bound on four points and corner checks. | No general tour. · [Related PR #9871](https://github.com/google-deepmind/formal-conjectures/pull/9871) |
| [774](774.md) | Finite witnesses can be avoided under two exclusions. | Infinite witnesses unresolved. · [Related PR #9859](https://github.com/google-deepmind/formal-conjectures/pull/9859) |
| [776](776.md) | Conditional Lean reduction and a longest-path constraint. | The cited proof link concerns four. · [Related PR #9506](https://github.com/google-deepmind/formal-conjectures/pull/9506) |
| [777](777.md) | Excluded longest paths through 20 vertices by rotations. | No uniform bound. · [Related PR #4878](https://github.com/google-deepmind/formal-conjectures/pull/4878) |
| [778](778.md) | Exact optimal rulers for n from 1 to 1541. | Finite range only. · [Related PR #8140](https://github.com/google-deepmind/formal-conjectures/pull/8140) |

**Prior filings.** AItoBit bibliography [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) for 406 remains open, [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) for 209 merged. No change to either. For 757, third-party draft [#7661](https://github.com/google-deepmind/formal-conjectures/pull/7661) and [#8632](https://github.com/google-deepmind/formal-conjectures/pull/8632) overlap. Also open are mimaowang's disproof status [#10902](https://github.com/google-deepmind/formal-conjectures/pull/10902) for 766 and raidwaleed's proof work [#10492](https://github.com/google-deepmind/formal-conjectures/pull/10492) for 775. Prior evidence hashes including pre-batch records were rechecked. This was a targeted eligibility review.

**Lean scope.** The checked file covers the polynomial inequality for 773 and the conditional equivalence for 776–777. No general theorem in this batch was established. The dependency review for 774 leaves the infinite-cover case open.

[DiameterDean.lean](DiameterDean.lean) · [CI 50756196718](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50756196718)

```
2026-12-21T08:07:12.5944351Z 'Research825.diameterCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T08:07:12.5945837Z 'Research825.deanReduction' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite137.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
