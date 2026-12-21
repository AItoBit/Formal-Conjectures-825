import FormalConjectures.Arxiv.«2303.01089».FurstenbergTimesPTimesQ

/-! A local symbolic implication for the two-by-three model. -/
namespace Batch129

theorem diagonal (X : ℕ → ℕ → ℕ)
    (bound : ∀ i j, X i j < 6)
    (east : ∀ i j, 2 * (X i j % 3) ≤ X (i+1) j)
    (north : ∀ i j, 3 * (X i j % 2) ≤ X i (j+1))
    (i j : ℕ) (h : X i j ≠ 0) (n : ℕ) :
    ∃ a b : ℕ, a + b = n ∧ X (i+a) (j+b) ≠ 0 := by
  induction n with
  | zero => exact ⟨0, 0, rfl, h⟩
  | succ n ih =>
    obtain ⟨a, b, hab, hn⟩ := ih
    have hu := bound (i+a) (j+b)
    have he := east (i+a) (j+b)
    have hv := north (i+a) (j+b)
    by_cases hz : X (i+a+1) (j+b) = 0
    · refine ⟨a, b+1, by omega, ?_⟩
      rw [← Nat.add_assoc]
      omega
    · exact ⟨a+1, b, by omega, by rw [← Nat.add_assoc]; exact hz⟩

#print axioms diagonal
end Batch129
