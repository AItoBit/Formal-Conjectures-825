module

/-!
# Equation 677 does not imply Equation 255 in finite magmas

The numerical construction is due to lukasimons, Equational Theories issue 1538.
The operation in this theorem is arbitrary apart from the two displayed requirements.
No algebraic laws are built into the carrier.
-/

/-- A finite counterexample to Equational Theories problem 8.1.
There is an operation on 377 elements satisfying Equation 677 but violating Equation 255. -/
public theorem E677.finite_countermodel :
    ∃ f : Fin 377 → Fin 377 → Fin 377,
      (∀ x y, x = f y (f x (f (f y x) y))) ∧
      ¬ (∀ x, x = f (f (f x x) x) x) := by
  sorry
