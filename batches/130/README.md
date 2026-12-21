# Batch 130 · Local IDs 731, 732, 733, 734, 735

21 December 2026 · [Prior review](../129/README.md) · [Results](../../RESULTS.md)

A proposed written proof of unboundedly many loops, an external counterexample by Du and Zhan, and three partial results.

| ID | Evidence | Submission decision |
|---|---|---|
| [731](731.md) | Proposed unboundedness proof by counting equal products of shifted primes. | Independent human review needed. The analytic input and loop count are outside the Lean lemma. · [Related PR #10045](https://github.com/google-deepmind/formal-conjectures/pull/10045) |
| [732](732.md) | One-composite classification and 507 exact periods including 2 through 449. | No universal construction. · [Related PR #10045](https://github.com/google-deepmind/formal-conjectures/pull/10045) |
| [733](733.md) | A chordless longest cycle would leave at least seven components. | Larger configurations remain. · [Related PR #10039](https://github.com/google-deepmind/formal-conjectures/pull/10039) |
| [734](734.md) | A forbidden directed rectangle gives an upper bound on a hypothetical chordless circumference. | Sparse transitions remain. · [Related PR #10039](https://github.com/google-deepmind/formal-conjectures/pull/10039) |
| [735](735.md) | Du and Zhan’s 62-vertex counterexample reproduced by exact path enumeration. | Status patch only. Human review, issue and substantive PR text outstanding. · [Related PR #10039](https://github.com/google-deepmind/formal-conjectures/pull/10039) |

**Scope of review.** For 731 a shifted-prime construction yields distinct period-four orbits. Independent AI review and dependency tracing do not replace expert review. [Collision.lean](Collision.lean) checks full orbit membership given the compositeness and largest-factor certificates. Its [corrected CI run](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50733982095) supersedes an unsuccessful run with deprecated names and a failed rewrite. Only the corrected proof is retained.

```
2026-12-21T05:21:11.1190047Z 'Batch130.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
```

For 732 the Lean lemma below establishes divisibility only. For 735 the [status patch](735.patch) passed a [module build](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50733494137). This check covers the updated statement and citation with the original placeholder. No proof of the graph result is claimed in Lean. Searches by paper, module and theorem in both upstreams included drafts. No matching OpenAI correction found. No dedicated status issue found under the new paper identifier. [Formal Conjectures contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib conventions](https://mathlib.org/contribute/index.html) requiring substantive human input and authorship. No formal-proof link or Palomar registration was attempted.

[Return.lean](Return.lean) passed [CI 50732718174](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50732718174).

```
2026-12-21T05:11:39.2566350Z 'Batch130.oneDrop' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record. The [staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) now carries batches 121–130 on top of research-825 at 05eba2eb542b1d3a90da0b331661ea2c17e2ef54. It is separate from the two open submissions. Compare the current branch tips and preserve subsequent changes before merging any research files.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite130.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
