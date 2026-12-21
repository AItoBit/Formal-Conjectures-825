import FormalConjectures.Wikipedia.WieferichPrime

/-! Transport under powers and the first small exclusions at base 47. -/
namespace Batch122

theorem transport {a p : ℕ} (h : IsWieferichPrimeBase a p) (k : ℕ) :
    IsWieferichPrimeBase (a ^ k) p := by
  by_cases ha : a = 0
  · subst a
    cases k with
    | zero => exact isWieferichPrimeBase_one_iff.mpr h.prime
    | succ k =>
      rw [zero_pow (Nat.succ_ne_zero k)]
      exact isWieferichPrimeBase_zero_iff.mpr h.prime
  apply IsWieferichPrimeBase.of_pow_modEq h.prime
  rw [pow_right_comm a k (p - 1)]
  simpa only [one_pow] using (h.pow_modEq ha).pow k

theorem lift_set {a : ℕ} (h : {p : ℕ | IsWieferichPrimeBase a p}.Infinite) (k : ℕ) :
    {p : ℕ | IsWieferichPrimeBase (a ^ k) p}.Infinite :=
  h.mono (fun _ hp => transport hp k)

theorem bound {p : ℕ} (h : IsWieferichPrimeBase 47 p) : 11 ≤ p := by
  by_contra! hlt
  interval_cases p <;> revert h <;> decide

#print axioms transport
#print axioms lift_set
#print axioms bound
end Batch122
