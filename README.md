# A finite model separating Equations 677 and 255

[Challenge](Challenge.lean) · [Proof](Solution.lean) · [Attribution](formalization.yaml)

**The example belongs to [lukasimons](https://github.com/teorth/equational_theories/issues/1538).** This branch provides a self-contained Lean verification of the order-377 example, prepared with Codex for AItoBit. [Another formalization](https://github.com/teorth/equational_theories/pull/1544) uses a smaller carrier. We claim neither priority nor minimality.

The question in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/91804c04e56b45f7b1a8c398737b9df77a3118d8/FormalConjectures/Other/EquationalTheories_677_255.lean) asks whether every finite magma satisfying Equation 677 also satisfies Equation 255. The answer is negative. The compared theorem exhibits a binary operation on exactly 377 elements. Its first conjunct says that $y⋄(x⋄((y⋄x)⋄y))=x$ for every ordered pair. Its second says that $((x⋄x)⋄x)⋄x=x$ fails for at least one input. These formulas require no associativity, cancellation or identity.

## How to audit

Read the 17-line challenge first. The proof module defines a total operation from packed integers and proves a generic lemma extending checks over consecutive intervals. The kernel checks 47 blocks of eight rows and a final row. Coverage of the full rectangle follows by induction. Input zero produces the successive left-associated products 27, 11 and 50, so it violates the second law.

```sh
lake build
python3 recheck.py
printf 'import Solution\n#print axioms E677.finite_countermodel\n' | lake env lean --stdin
```

The challenge contains the single deliberate placeholder used for statement comparison. The proof imports no challenge code and has no proof gaps. The separate Python replay reconstructs all rows, checks the table digest, verifies all 142,129 pairs and finds 275 failures of Equation 255. It is not a trusted part of the proof. The public preflight workflow is distinct from registration in Palomar.
