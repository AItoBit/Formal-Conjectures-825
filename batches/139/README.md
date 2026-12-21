# Batch 139 · Local IDs 784, 785, 786, 787, 788

21 December 2026 · [Prior review](../138/README.md) · [Results](../../RESULTS.md)

External affirmative results for the minimum modulus and prescribed differences, plus new checks on integer values, cycle covers and decimal spacing.

| ID | Evidence | Submission decision |
|---|---|---|
| [784](784.md) | Periodic exclusions and a necessary ratio expansion. | Isolated hits remain possible. · [Related PR #8617](https://github.com/google-deepmind/formal-conjectures/pull/8617) |
| [785](785.md) | Two even subgraphs suffice, Petersen requires the full budget. | The method misses general bridgeless graphs. · [Related PR #4850](https://github.com/google-deepmind/formal-conjectures/pull/4850) |
| [786](786.md) | Renneson's general lower bound and finite replication through six labels. | Status patch prepared for human review. The linked PR addressed variants. · [Related PR #8416](https://github.com/google-deepmind/formal-conjectures/pull/8416) |
| [787](787.md) | External proof rebuilt at wiseguy325's PR revision. | An open PR already supplies the theorem. · [Related PR #8758](https://github.com/google-deepmind/formal-conjectures/pull/8758) |
| [788](788.md) | Lean spacing inequality and certified prefixes through one million. | No infinitude proof. · [Related PR #9837](https://github.com/google-deepmind/formal-conjectures/pull/9837) |

[Reproduction instructions](reproduction.md) separate the external developments from the upstream modules. The mathematical answers for 786 and 787 are credited to external work. A successful dependency print does not assert independent kernel replay. The remaining three entries are partial.

**Prior submissions.** [Targeted review](earlier.md) covers the earlier patch files, including the two overlapping zeta proposals and the current non-draft status of both uniqueness fixes. AItoBit's reference-only #10923 for 406 remains open. See [137](../137/README.md) for pre-batch decisions. No issue and human-authored substantive description specific to the Renneson status change were established. Public searches did not establish the absence of pending registry submissions. The [citation patch](786-status.patch) passed a [module build](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50758727000), separate from the proof. [AItoBit #7056](https://github.com/google-deepmind/formal-conjectures/pull/7056) and [AItoBit #7057](https://github.com/google-deepmind/formal-conjectures/pull/7057) were merged API contributions, not solutions.

### 786 · External lower bound

[CheckMinimum.lean](CheckMinimum.lean) · [CI 50758571789](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50758571789)

```
2026-12-21T08:39:26.6145560Z info: Fonollosa.lean:77:0: 'Fonollosa.min_modulus' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T08:39:30.4295840Z 'Fonollosa.min_modulus' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T08:39:30.4298574Z 'Audit825.checkLowerBound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### 787 · Third-party formal proof

[CheckBGS.lean](CheckBGS.lean) · [CI 50757409920](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50757409920)

```
2026-12-21T08:14:36.0846822Z 'Arxiv.«2607.08630».balister_gyori_schelp_conjecture' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T08:14:36.0850419Z 'Audit825.verifyBGS' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### 788 · Spacing only

[PrefixSpacing.lean](PrefixSpacing.lean) · [CI 50758488268](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50758488268)

```
2026-12-21T08:22:27.9547537Z 'Research825.prefixSpacing' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite139.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
