import FormalConjectures.Arxiv.«2605.02731».DeanCycles

/-! A scalar bound and the logical reduction for Dean's conjecture. -/

namespace Research825

theorem diameterCertificate (x : ℝ) (hx : x ≤ 3) :
    x * (12 - 2 * x) ^ 2 ≤ 128 := by
  nlinarith [mul_nonneg (show 0 ≤ 8 - x by linarith) (sq_nonneg (x - 2))]

def cycleClaim (k : ℕ) : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj], k ≤ G.minDegree → ∃ m ∈ G.cycleLengths, k ∣ m

theorem deanReduction (h3 : cycleClaim 3) (h4 : cycleClaim 4)
    (h6 : ∀ k, 6 ≤ k → cycleClaim k) :
    (∀ k, 3 ≤ k → cycleClaim k) ↔ cycleClaim 5 := by
  constructor
  · exact fun h => h 5 (by decide)
  · intro h5 k hk
    by_cases h : 6 ≤ k
    · exact h6 k h
    have hc : k = 3 ∨ k = 4 ∨ k = 5 := by omega
    rcases hc with rfl | rfl | rfl
    · exact h3
    · exact h4
    · exact h5

#print axioms diameterCertificate
#print axioms deanReduction

end Research825
