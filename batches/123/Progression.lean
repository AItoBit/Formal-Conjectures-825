import FormalConjectures.Wikipedia.WoodalPrimes

/-! A progression of composite Woodall numbers. -/
namespace Batch123

theorem divisor (n : ℕ) : 3 ∣ (6*n+5) * 2^(6*n+5) - 1 := by
  have h : (6*n+5) * 2^(6*n+5) ≡ 1 [MOD 3] := by
    rw [pow_add, pow_mul]
    have a : 6*n+5 ≡ 2 [MOD 3] := by
      change (6*n+5) % 3 = 2 % 3
      omega
    have b : (2:ℕ)^6 ≡ 1 [MOD 3] := by decide
    have t := a.mul ((b.pow n).mul (Nat.ModEq.refl (2^5)))
    rw [one_pow] at t
    exact t.trans (by decide)
  exact h.symm.dvd'

theorem exclusion (n : ℕ) : ¬ Nat.Prime ((6*n+5) * 2^(6*n+5) - 1) := by
  intro hp
  have h := (Nat.dvd_prime hp).mp (divisor n)
  have hpos : 0 < (2:ℕ)^(6*n+5) := by positivity
  have hlo := Nat.mul_le_mul_left (6*n+5) hpos
  omega

#print axioms divisor
#print axioms exclusion
end Batch123
