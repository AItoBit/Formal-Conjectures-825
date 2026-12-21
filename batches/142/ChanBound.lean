import Solution

/-! Transport Ian Chan's bound to the exact signature of local ID 803. -/
namespace Research825

theorem krzyz_conjecture {f : ℂ → ℂ} (hf : DifferentiableOn ℂ f (Metric.ball 0 1))
    (hbound : ∀ z ∈ Metric.ball (0 : ℂ) 1, ‖f z‖ ≤ 1)
    (hne : ∀ z ∈ Metric.ball (0 : ℂ) 1, f z ≠ 0) {n : ℕ} (hn : 1 ≤ n) :
    ‖iteratedDeriv n f 0‖ / n.factorial ≤ 2 / Real.exp 1 := by
  simpa [norm_div] using
    Krzyz.coefficient_bound f hf (fun z hz => ⟨hne z hz, hbound z hz⟩) n hn

#print axioms Krzyz.coefficient_bound
#print axioms krzyz_conjecture
end Research825
