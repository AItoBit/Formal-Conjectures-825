import Fonollosa

/-! Comparison with the public finite-set statement. -/

namespace Audit825

def IsValidMod {N : ℕ} (A : Finset (ZMod N)) : Prop :=
  ∀ m : ZMod N → ℕ, ∑ a ∈ A, m a = A.card → ∑ a ∈ A, (m a : ZMod N) * a = ∑ a ∈ A, a →
    ∀ a ∈ A, m a = 1

def minModulus (n : ℕ) : ℕ := 2 ^ n - 2 ^ (Nat.log 2 n)

theorem checkLowerBound :
    ∀ n N : ℕ, 2 ≤ n → 0 < N → N < minModulus n →
      ∀ A : Finset (ZMod N), A.card = n → ¬ IsValidMod A :=
  Fonollosa.min_modulus

#print axioms Fonollosa.min_modulus
#print axioms checkLowerBound

end Audit825
