# Batch 133 · Local IDs 746, 747, 748, 749, 755

21 December 2026 · [Prior review](../132/README.md) · [Results](../../RESULTS.md)

Five partial results including a two-line obstruction and simultaneous prime divisors on subprogressions.

| ID | Evidence | Submission decision |
|---|---|---|
| [746](746.md) | Two affine lines cannot cover a maximal clique of forbidden size. | Dispersed configurations remain. · [Related PR #10010](https://github.com/google-deepmind/formal-conjectures/pull/10010) |
| [747](747.md) | A root-density test for polynomial expressions with moving exponents. | Rigid towers may fail the test. · [Related PR #10115](https://github.com/google-deepmind/formal-conjectures/pull/10115) |
| [748](748.md) | Arbitrarily many simultaneous prime divisors on subprogressions for a polynomial family. | No general recurrence theorem. · [Related PR #10115](https://github.com/google-deepmind/formal-conjectures/pull/10115) |
| [749](749.md) | Density-one composite values in a family involving arrows and factorials. | Stabilization alone does not force a witness. · [Related PR #10115](https://github.com/google-deepmind/formal-conjectures/pull/10115) |
| [755](755.md) | Lower growth of distinct bounded products for a hypothetical nonclosed bounded orbit. | The linked PR treats a different field. The real case remains. · [Related PR #10896](https://github.com/google-deepmind/formal-conjectures/pull/10896) |

**Follow-up for 741.** The [status and citation patch](../132/741.patch) passed a separate [module build](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50740874010) with cached dependencies. This checks only the proposed metadata and statement with the existing placeholder. [The proof](../132/741.md) passed both independent builds. No upstream submission.

**Scope.** The corrected Shift proof checks substitution, growth and the global implication from 747 to 748, with 747 an explicit hypothesis. Previous builds failed on positive-natural coercions and an implicit exponent argument. Mayeux already established the implication in Proposition 3.1. The source of SPCL was inspected. The exact December revision of the companion paper could not be independently retrieved on recheck. The restricted arguments in the notes are separate written results. The [other supernatural-primes PR #10125](https://github.com/google-deepmind/formal-conjectures/pull/10125) closed without merging. [Open third-party #10896](https://github.com/google-deepmind/formal-conjectures/pull/10896) concerns the Huang–Shi function-field theorem, distinct from the real orbit target. IDs 750–753 already have partial work and 754 an external answer. Pending entries take priority.

**Prior submissions.** AItoBit's [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) is still open for the 406 bibliography. Both the [finite test #11004](https://github.com/google-deepmind/formal-conjectures/pull/11004) and the [status change #11012](https://github.com/google-deepmind/formal-conjectures/pull/11012) remain open for 765. No new submission, draft or edit in this batch.

[Shift.lean](Shift.lean) passed [CI 50741615301](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50741615301).

```
2026-12-21T06:22:22.9483010Z 'Batch133.substitute' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T06:22:22.9483994Z 'Batch133.growth' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T06:22:22.9484679Z 'Batch133.upgrade' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite133.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
