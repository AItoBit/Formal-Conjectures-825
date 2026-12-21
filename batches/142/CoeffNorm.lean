import FormalConjectures.Arxiv.«2611.00397».KrzyzConjecture

/-! Compare the two coefficient conventions. -/
namespace Research825

theorem coeff_norm (f : ℂ → ℂ) (n : ℕ) :
    ‖iteratedDeriv n f 0 / (n.factorial : ℂ)‖ =
      ‖iteratedDeriv n f 0‖ / n.factorial := by
  simp

#print axioms coeff_norm
end Research825
