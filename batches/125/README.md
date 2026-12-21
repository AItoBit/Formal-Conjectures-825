# Batch 125 · Local IDs 704, 705, 706, 708, 709

21 December 2026 · [Prior review](../124/README.md) · [Results](../../RESULTS.md)

Five partial results, including a density estimate for subprime descent and exclusions for three periodic Golay seeds.

| ID | Evidence | Submission decision |
|---|---|---|
| [704](704.md) | Exact first-kind tails and reduction to arbitrarily long prefixes. | Existence remains open. · [Related PR #4765](https://github.com/google-deepmind/formal-conjectures/pull/4765) |
| [705](705.md) | Local criterion for prescribed terminal valuations in either chain. | The construction assumes Dickson for general lengths. · [Related PR #4770](https://github.com/google-deepmind/formal-conjectures/pull/4770) |
| [706](706.md) | Quantitative initial descent outside a zero-density set of pairs. | Exceptional trajectories remain. · [Related PR #7204](https://github.com/google-deepmind/formal-conjectures/pull/7204) |
| [708](708.md) | Uniqueness for a prime parameter dividing N+1. | Composite splitting remains. · [Related PR #10585](https://github.com/google-deepmind/formal-conjectures/pull/10585) |
| [709](709.md) | All companions excluded for 17,992 affine choices from three periodic seeds. | Other words remain. · [Related PR #8150](https://github.com/google-deepmind/formal-conjectures/pull/8150) |

**Earlier results, including work before batch 001.** Rechecked AItoBit citations [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) (406, open, no new proof), [#10984](https://github.com/google-deepmind/formal-conjectures/pull/10984) (584, open) and [#10579](https://github.com/google-deepmind/formal-conjectures/pull/10579) (209, merged). Existing AItoBit tests or lemmas [#10998](https://github.com/google-deepmind/formal-conjectures/pull/10998) (646), [#10951](https://github.com/google-deepmind/formal-conjectures/pull/10951) (707) and [#11004](https://github.com/google-deepmind/formal-conjectures/pull/11004) (765) remain open. No new change for these submissions. Open third-party proposals include references [#9398](https://github.com/google-deepmind/formal-conjectures/pull/9398) (006) and [#10394](https://github.com/google-deepmind/formal-conjectures/pull/10394) (621), and results [#10492](https://github.com/google-deepmind/formal-conjectures/pull/10492) (775) and [#6966](https://github.com/google-deepmind/formal-conjectures/pull/6966) (700). For 754, Mira Leung's proof link [#9343](https://github.com/google-deepmind/formal-conjectures/pull/9343) already merged. For 757, danielpuri1901's draft [#7661](https://github.com/google-deepmind/formal-conjectures/pull/7661) and wiseguy325's non-draft [#8632](https://github.com/google-deepmind/formal-conjectures/pull/8632) already address the refutation. Only #7661 was a draft among these. No repeat submissions. The [previous candidates](../115/submission-review.md) still require human review. Prior evidence hashes are retained. This is a selective PR review, not a fresh proof audit of every earlier result.

**Scope.** Searches in both upstreams included drafts. No complete new contribution or correction to OpenAI's work was identified. The [submission rules](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md) and [human authorship conventions](https://mathlib.org/contribute/index.html) apply to potential status updates. ChatGPT agents subprime, crystals125 and golay125 contributed 706, 708 and 709. The written estimates are not formalized. Lema checked the declared dependencies of the chain reduction. It left unbounded prefix existence open. Only the two shifts and the two one-step infinite-set implications are included in the Lean check. Earlier attempts with missing injectivity witnesses or invalid rewrite arguments were discarded.

**Additional checks before publication.** AItoBit's [#11012](https://github.com/google-deepmind/formal-conjectures/pull/11012) separately records the negative status for 765. YahyaBJ's proof links [#10749](https://github.com/google-deepmind/formal-conjectures/pull/10749) and [#10748](https://github.com/google-deepmind/formal-conjectures/pull/10748) cover 692 and 693. Mira Leung's [#11027](https://github.com/google-deepmind/formal-conjectures/pull/11027) covers degree_two_ge, not the degree_two_isLeast target in 217. SohaibAli9's [#10598](https://github.com/google-deepmind/formal-conjectures/pull/10598) is a disproof proposal for 145. All five are existing open non-drafts. No mathematical reclassification from PR metadata alone.

[Tails.lean](Tails.lean) passed [CI 50727027571](https://github.com/AItoBit/Formal-Conjectures-825/actions/runs/50727027571).

```
2026-12-21T04:23:21.5325841Z 'Batch125.shift₁' does not depend on any axioms
2026-12-21T04:23:21.5326670Z 'Batch125.shift₂' does not depend on any axioms
2026-12-21T04:23:21.5327455Z 'Batch125.tail₁' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-21T04:23:21.5328155Z 'Batch125.tail₂' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Mirror.** AItoBit opened [#11001](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [#11016](https://github.com/google-deepmind/formal-conjectures/pull/11016) separately from this run. Both source branches in the Formal Conjectures fork are tied to upstream PRs. The former contains batch 120, the latter 121. Preserve both sets of intervening edits. Pending mirror changes start with 121 on research-825. Recheck both PRs before syncing. The main repository and math mirror hold the research record.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite125.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6. Upstream module checks use cached dependencies. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
