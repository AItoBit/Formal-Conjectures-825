# Batch 142 · Local IDs 799, 800, 801, 802, 803

21 December 2026 · [Prior review](../141/README.md) · [Results](../../RESULTS.md)

The Kalai–Meagher and Krzyż bounds have external proofs. Three further entries remain partial.

| ID | Evidence | Submission decision |
|---|---|---|
| [799](799.md) | Exactly three colors on an infinite degree-fourteen family with positive parameter. | No uniform coloring theorem. · [Related PR #9851](https://github.com/google-deepmind/formal-conjectures/pull/9851) |
| [800](800.md) | Coverage from 402 through 15000 with a small-factor obstruction. | No eventual theorem. · [Related PR #9824](https://github.com/google-deepmind/formal-conjectures/pull/9824) |
| [801](801.md) | Kalai–Meagher bound via external triangulation proof and a separately checked Lean implication. | Existing third-party status and proof-link PR. · [Related PR #10879](https://github.com/google-deepmind/formal-conjectures/pull/10879) |
| [802](802.md) | Affine actions and finite p-group torsors give special cases. | No cover for arbitrary curves. · [Related PR #9826](https://github.com/google-deepmind/formal-conjectures/pull/9826) |
| [803](803.md) | Ian Chan's proof rebuilt with the exact coefficient statement in Lean. | Prior PR was a weaker bound. Status candidate awaits human review. · [Related PR #10556](https://github.com/google-deepmind/formal-conjectures/pull/10556) |

[Earlier review](earlier.md) covers the 24 Research/ answers, 406 and a revised [546 patch](546-context.patch). [803 status candidate](803-status.patch) is for human review only. No human-authored issue and substantive PR description for these changes were confirmed. The registry status of potential competing submissions is not certified. The module checks keep upstream placeholders separate from proof checks.

[Project source manifest](external-modules.csv) and [audit](audit_sources.py) for IDs 801 and 803. Use the two pinned proof checkouts as positional arguments in that order. This checks direct project imports and lexical exclusions in those sources. Mathlib and toolchain dependencies were not re-audited. Each proof build uses its original environment and excludes the Challenge target. No independent Comparator run.

The [801 proof](CheckKalai.lean) and [transport](Transport.lean) were checked in separate jobs. The [803 adapter](ChanBound.lean) imports the original proof. The external builds emitted warnings. See the individual entries for precise scopes.

[PeriodEight](PeriodEight.lean) · [Actions 50774496924](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50774496924) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/8ca342541c7a0a13bf4ae65f922e965248847866/.github/workflows/verify-142e.yml) · passed. Degree-fourteen arithmetic and conditional three-coloring. First attempt 50773617769 lacked a sign split in the absolute value step.

```
2026-12-21T09:59:06.2265289Z 'Research825.PeriodEight.recurrence' depends on axioms: [propext, Quot.sound]
2026-12-21T09:59:06.2265960Z 'Research825.PeriodEight.trace_zero' depends on axioms: [propext, Quot.sound]
2026-12-21T09:59:06.2266628Z 'Research825.PeriodEight.separation' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T09:59:06.2267252Z 'Research825.PeriodEight.color' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[CheckKalai](CheckKalai.lean) · [Actions 50769696839](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50769696839) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/fcc62ae359e0cbc3d2080b0ff399fa729aea238f/.github/workflows/verify-142.yml) · passed. External proof target in Lean 4.35.0.

```
2026-12-21T09:52:14.4564654Z 'KalaiMeagher.intersecting_card_le' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T09:52:14.4565669Z 'KalaiMeagher.intersecting_card_eq_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Transport](Transport.lean) · [Actions 50773178883](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50773178883) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/6f1fec12604567a95a9266b5b092c2c1f85b16e0/.github/workflows/verify-142d.yml) · passed. Conditional implication from the external bound to the catalog predicates in the same version. This separate check imports only the definitions.

```
2026-12-21T09:46:59.0328084Z 'Research825.transport' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[ChanBound](ChanBound.lean) · [Actions 50770881527](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50770881527) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/9c1a880f254c65ce9a05db3d65b6ebb4952de9c9/.github/workflows/verify-142b.yml) · passed. Ian Chan's solution and exact signature adapter in Lean 4.35.0-rc2. External library emitted linter warnings.

```
2026-12-21T09:37:10.4570104Z 'Krzyz.coefficient_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T09:37:10.4571082Z 'Research825.krzyz_conjecture' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[CoeffNorm](CoeffNorm.lean) · [Actions 50771141982](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50771141982) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/4f842597bb5aba8d31d8f002f75b701f75982a40/.github/workflows/verify-142a.yml) · passed. Status patch and normalization only in the upstream project. The unused simp argument in initial run 50770040450 was removed.

```
2026-12-21T09:39:53.1645125Z 'Research825.coeff_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Actions 50771061983](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50771061983) · [workflow](https://github.com/AItoBit/Formal-Conjectures-825/blob/841aa19ae579d79ff1817d2121545ed3939fd215/.github/workflows/verify-142c.yml) · passed. Prior 546 citation and polarity patch only. The dependency on sorryAx is expected for an upstream statement placeholder and is not proof evidence.

```
2026-12-21T09:39:34.6155571Z 'PostCorrespondenceProblem.pcp_four_decidable' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3, NumPy 2.3.5, SymPy 1.14.0, g++ (C++17) and assertions enabled produced [identical output twice](../../checks/finite142.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
