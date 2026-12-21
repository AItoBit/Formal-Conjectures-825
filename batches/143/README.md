# Batch 143 · Local IDs 804, 805, 806, 807, 808

21 December 2026 · [Prior review](../142/README.md) · [Results](../../RESULTS.md)

Five partial results, including an exact orbit obstruction for the binary plane.

| ID | Evidence | Submission decision |
|---|---|---|
| [804](804.md) | A paired degree argument proves the target in a sparse range. | The denser K₄-free case remains open here. · [Related PR #10961](https://github.com/google-deepmind/formal-conjectures/pull/10961) |
| [805](805.md) | A degree criterion and a sharp family for every uniformity. | The criterion excludes dense overlapping families. · [Related PR #9813](https://github.com/google-deepmind/formal-conjectures/pull/9813) |
| [806](806.md) | Floor rounding works under a strict fractional spread bound. | Arbitrary fractional parts remain untreated. · [Related PR #10396](https://github.com/google-deepmind/formal-conjectures/pull/10396) |
| [807](807.md) | The least index is verified on paper for n = 1 and 2. | No general upper bound at the requested value. · [Related PR #9940](https://github.com/google-deepmind/formal-conjectures/pull/9940) |
| [808](808.md) | No invariant design under a specified order-127 map. | The search does not exhaust unrestricted designs. · [Related PR #10336](https://github.com/google-deepmind/formal-conjectures/pull/10336) |

The orbit test is limited to invariance under the specified linear map. No claim of novelty is made. The recent draft for 804 has a weaker constant.

Earlier proposals are tracked by the [review of pre-batch work](../142/earlier.md) and the evidence register. Rechecked the indexed answer set and the hashes of all prior evidence. [AItoBit #10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) is still open for bibliography only. No change in earlier submission readiness was established. Searches for the source identifiers and theorem names included drafts on Formal Conjectures and openai/math. No matching openai/math contribution surfaced. The [research branch](https://github.com/google-deepmind/formal-conjectures/pull/11001) and [earlier staging branch](https://github.com/google-deepmind/formal-conjectures/pull/11016) have open PRs, so the fork destination remains staging-825-batch-130.

The full local check_index.py still requires missing named reports starting with batches/105/Six.lean. Its [batch record](../105/README.md) links a prior CI run. No local Lean executable was available to regenerate the reports. The finite replays, index, queue, evidence hashes and source matches are separate checks.

[Exact replay](replay.sh) with Python 3 and assertions enabled produced [identical output twice](../../checks/finite143.log). [Header audit](headers.log) uses [source_check.py](source_check.py) on upstream 91804c04e56b45f7b1a8c398737b9df77a3118d8 and 0dbb250724a991143dc49864d8b88a216251a463. See the individual entries for external proof scope.

Prepared with OpenAI ChatGPT. No upstream submission or edit. [Register](decisions.csv) retains earlier review dates and evidence hashes unless explicitly revisited. Coverage is selective.
