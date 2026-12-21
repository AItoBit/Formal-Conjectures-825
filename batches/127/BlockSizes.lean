import FormalConjectures.Arxiv.«1907.12482».RyserDesign

/-! A necessary block size constraint for a Type-1 Ryser design. -/
namespace Batch127
open Arxiv.«1907.12482»
open scoped symmDiff

theorem sizes {v lam : ℕ} {D : Finset (Finset (Fin v))}
    (h : IsRyserDesign lam D) (ht : IsTypeOne D) :
    ∃ A ∈ D, A.card ≠ 2 * lam ∧ ∀ B ∈ D, B ≠ A → B.card = 2 * lam := by
  obtain ⟨A, ha, k, l, hs⟩ := ht
  have ha' : A.card = k := hs.2.2.2.1 A (Finset.mem_image.mpr ⟨A, ha, by simp⟩)
  have aux : ∀ B ∈ D, B ≠ A → B.card = 2 * lam := by
    intro B hb hne
    have hh : (A ∆ B).card = k :=
      hs.2.2.2.1 _ (Finset.mem_image.mpr ⟨B, hb, by simp [hne]⟩)
    have he : A ∆ B = (A ∪ B) \ (A ∩ B) := by
      ext x
      simp only [Finset.mem_symmDiff, Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter]
      tauto
    have sub : A ∩ B ⊆ A ∪ B := by
      intro x hx
      exact Finset.mem_union_left _ (Finset.mem_inter.mp hx).1
    rw [he, Finset.card_sdiff_of_subset sub] at hh
    have hsub := Finset.card_le_card sub
    have hi := h.2.2.2.1 A ha B hb (Ne.symm hne)
    have hu := Finset.card_union_add_card_inter A B
    omega
  refine ⟨A, ha, ?_, aux⟩
  intro heq
  have allB : ∀ B ∈ D, B.card = 2 * lam := by
    intro B hb
    by_cases hba : B = A
    · rw [hba, heq]
    · exact aux B hb hba
  obtain ⟨B, hb, C, hc, hbc⟩ := h.2.2.2.2
  exact hbc ((allB B hb).trans (allB C hc).symm)

#print axioms sizes
end Batch127
