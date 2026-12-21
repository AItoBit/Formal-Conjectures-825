import FormalConjectures.Arxiv.«2607.08630».BalisterGyoriSchelp

/-! Independent type and dependency check of wiseguy325's PR 8758. -/

namespace Audit825

theorem verifyBGS (s : ℕ) (hs : 2 ≤ s)
    (v : Fin (2 ^ (s - 1)) → 𝔽₂ s)
    (hv_nonzero : ∀ i, v i ≠ 0)
    (hv_sum : ∑ i, v i = 0) :
    ∃ e : Fin (2 ^ (s - 1)) × Fin 2 ≃ 𝔽₂ s,
      ∀ i, e (i, 0) + e (i, 1) = v i :=
  Arxiv.«2607.08630».balister_gyori_schelp_conjecture s hs v hv_nonzero hv_sum

#print axioms Arxiv.«2607.08630».balister_gyori_schelp_conjecture
#print axioms verifyBGS

end Audit825
