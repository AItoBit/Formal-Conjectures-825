# Batch 134 · Local IDs 756, 758, 759, 760, 761

21 December 2026 · [Prior review](../133/README.md) · [Results](../../RESULTS.md)

External Frame–Stewart answer and four partial reviews.

| ID | Evidence | Submission decision |
|---|---|---|
| [756](756.md) | External general proof by agolkjaoi with AI assistance. Endpoint inspected and small distances replayed. | Existing status PR. · [Related PR #10827](https://github.com/google-deepmind/formal-conjectures/pull/10827) |
| [758](758.md) | Equality quotient and exact ladder tests. | 4-core obstruction unresolved. · [Related PR #9434](https://github.com/google-deepmind/formal-conjectures/pull/9434) |
| [759](759.md) | Three colors suffice for cubic graphs with triangle factors. | No bound on all exceptions. · [Related PR #9434](https://github.com/google-deepmind/formal-conjectures/pull/9434) |
| [760](760.md) | Queue characterization and lower bound replay. | Minimum unknown in general. · [Related PR #9433](https://github.com/google-deepmind/formal-conjectures/pull/9433) |
| [761](761.md) | Exact two-color search through n=4. | No uniform upper bound. · [Related PR #9433](https://github.com/google-deepmind/formal-conjectures/pull/9433) |

**Prior submissions.** Checked the [earlier candidates](../115/submission-review.md), [results](../../RESULTS.md) and [previous follow-up](../133/README.md). AItoBit bibliography [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) for 406 and [#11012](https://github.com/google-deepmind/formal-conjectures/pull/11012) for 765 remain open. [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) for 209 merged. For pre-batch 757, third-party draft [#7661](https://github.com/google-deepmind/formal-conjectures/pull/7661) and open [#8632](https://github.com/google-deepmind/formal-conjectures/pull/8632) remain. For 741 only the original formulation surfaced under the paper ID, and the human issue and description are still outstanding. No new Lean file in this batch.

**Submission and mirror.** All-state PR searches in both upstreams included drafts by paper and module. Table links indicate third-party work unless stated otherwise. [Contribution rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) require issue linkage and adopt [Mathlib AI conventions](https://mathlib.org/contribute/index.html) including human-authored substantive issue and PR text. No Palomar submission or applicable OpenAI correction. AItoBit's [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) are open. Keep research changes out of those PRs. Use [the existing staging branch](https://github.com/AItoBit/formal-conjectures/tree/staging-825-batch-130/Research825) until research-825 is free. The [math mirror](https://github.com/AItoBit/math/tree/research-825/Research825) uses research-825.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite134.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
