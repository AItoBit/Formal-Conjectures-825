import FormalConjectures.Arxiv.«2610.09474».MonomialCayleyGraphs

/-! A cyclic certificate and a sufficient condition for three colors. -/
namespace Research825

def step16 (i : ℕ) : ℕ :=
  [209,164,164,209,221,269,180,228,240,285,285,240,228,180,269,221][i % 16]?.getD 0

set_option maxRecDepth 8000 in
set_option maxHeartbeats 1500000 in
theorem cyclicCert : ∀ i : Fin 16,
    164 ≤ step16 i.val ∧ step16 i.val ≤ 285 ∧
    (2 * step16 (i.val + 10) + step16 (i.val + 5) + 2 * step16 i.val) % 449 =
      (2 * step16 (i.val + 8) + 2 * step16 (i.val + 2)) % 449 := by
  decide +kernel

theorem color_of_steps {V : Type} (G : SimpleGraph V) (r : V → Fin 449)
    (h : ∀ v w, G.Adj v w → ∃ i : Fin 16,
      ((r w).val + 449 - (r v).val) % 449 = step16 i.val) :
    G.chromaticNumber ≤ 3 := by
  have hc : G.Colorable 3 := by
    refine ⟨SimpleGraph.Coloring.mk (fun v => ⟨(r v).val / 150, by omega⟩) ?_⟩
    intro v w hv e
    obtain ⟨i, hi⟩ := h v w hv
    have he : (r v).val / 150 = (r w).val / 150 := congrArg Fin.val e
    obtain ⟨hl, hu, _⟩ := cyclicCert i
    omega
  simpa using hc.chromaticNumber_le

#print axioms cyclicCert
#print axioms color_of_steps
end Research825
