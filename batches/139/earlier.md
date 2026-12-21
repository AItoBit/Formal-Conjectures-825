# Prior submission checks · 21 December 2026

[Reproduce](patch_review.py) with the checkout root of [280e5a84](https://github.com/google-deepmind/formal-conjectures/tree/280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6) as argument. The [log](patch_review.log) covers 11 historical patches and the new status candidate, each tested separately on its original path. This tests applicability only. No archival patch was modified. Do not stack the two zeta candidates. Historical dates and evidence are retained in the previous register.

| Local IDs | PR history checked | Disposition |
|---|---|---|
| 406 | AItoBit [#10923](https://github.com/google-deepmind/formal-conjectures/pull/10923) open | Bibliography only. Positive reviewer comment on the explicit dependence on the announced result. No request for an edit found. |
| 546 | [#8204](https://github.com/google-deepmind/formal-conjectures/pull/8204) merged the formulation | The old patch has zero context. Checked its removed lines at 164–166 and used the zero-context flag for the dry run only. Regenerate with surrounding context before submission. |
| 566 | [#5404](https://github.com/google-deepmind/formal-conjectures/pull/5404) merged the formulation | The patch for positive characteristic applies. The credit and proof scope still need human review. |
| 567–571 | [#147](https://github.com/google-deepmind/formal-conjectures/pull/147) merged the original questions | Batch 104 includes the targets of the batch 103 patch. Review as one change and recheck external proof-link policy. |
| 575 | [#4434](https://github.com/google-deepmind/formal-conjectures/pull/4434) merged | The square-root bound is distinct from the uniqueness question. The reduction and its external input should be reviewed together. |
| 577 | [#5512](https://github.com/google-deepmind/formal-conjectures/pull/5512) and [#10568](https://github.com/google-deepmind/formal-conjectures/pull/10568) | Both now open and non-draft. Do not duplicate the active corrections. |
| 578 | AItoBit [#10179](https://github.com/google-deepmind/formal-conjectures/pull/10179) merged | Hermite–Lindemann work does not by itself establish the full statement. Separate status candidate awaits human review. |
| 580 | [#10642](https://github.com/google-deepmind/formal-conjectures/pull/10642) open | Special cases only. The general counterexample needs a separate scope and source review. |
| 584 | AItoBit [#10984](https://github.com/google-deepmind/formal-conjectures/pull/10984) open | Reference correction only. Reviewer confirmed the OEIS distinction. No change requested in the retrieved discussion. |
| 719, 735, 741 | [#8164](https://github.com/google-deepmind/formal-conjectures/pull/8164), [#10039](https://github.com/google-deepmind/formal-conjectures/pull/10039), [#10030](https://github.com/google-deepmind/formal-conjectures/pull/10030) merged the formulations | Separate citation candidates. In particular 741 refutes a weighted formulation only. Its intended scope remains an editorial question. |

A clean application is insufficient for submission. For the unsubmitted substantive changes there is no verified human-authored issue and PR description covering the proposed change in the reviewed materials. These checks do not certify publication, registry acceptance, or the absence of all competing work. Earlier primary results and contributors remain credited in the [register](decisions.csv) and linked notes.
