import FormalConjectures.Arxiv.«2603.16004».PermutationAvoidanceGame

/-! Conditional steps in the reverse-reply argument. -/
namespace Support136
open Arxiv.«2603.16004»

/-- Minimal anchor support. The caller represents the patterns of a padded
configuration S exactly by the images of its subsets. -/
theorem thin {A P : Type} (label : Finset A → P) (p q : P)
    (a : Finset A) (ha : label a = p ∨ label a = q) :
    ∃ s ⊆ a, (label s = p ∨ label s = q) ∧
      ∀ t ⊆ s, (label t = p ∨ label t = q) → label t = label s := by
  classical
  let W := a.powerset.filter fun s => label s = p ∨ label s = q
  have hw : a ∈ W := Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.Subset.refl _), ha⟩
  obtain ⟨s, hs, hmin⟩ := Finset.exists_min_image W Finset.card ⟨a, hw⟩
  obtain ⟨hsa, hs'⟩ := Finset.mem_filter.mp hs
  have sub := Finset.mem_powerset.mp hsa
  refine ⟨s, sub, hs', ?_⟩
  intro t ht h
  have htw : t ∈ W := Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (ht.trans sub), h⟩
  exact congrArg label (Finset.eq_of_subset_of_card_le ht (hmin t htw))

/-- Induction over the exact positions of the source game. -/
theorem play {n k : ℕ} (good : Set (Equiv.Perm (Fin n)) → Prop)
    (reply : ∀ X, good X → ∀ p : Equiv.Perm (Fin k), (∃ σ ∈ X, Contains σ p) →
      ∃ σ ∈ avoiding X p, Contains σ (reversePattern p))
    (closed : ∀ X, good X → ∀ p : Equiv.Perm (Fin k),
      good (avoiding (avoiding X p) (reversePattern p)))
    (X : Set (Equiv.Perm (Fin n))) (hx : good X) : ReverseStrategyWins n k X := by
  classical
  suffices ∀ m : ℕ, ∀ Y : Set (Equiv.Perm (Fin n)), Y.ncard ≤ m → good Y →
      ReverseStrategyWins n k Y from this _ X le_rfl hx
  intro m
  induction m using Nat.strong_induction_on with
  | h m ih =>
    intro Y hY gy
    refine .intro Y (reply Y gy) ?_
    rintro p ⟨σ, hs, hp⟩
    let Z := avoiding (avoiding Y p) (reversePattern p)
    have hzy : Z ⊂ Y := by
      refine ⟨fun _ h => h.1.1, ?_⟩
      intro h
      exact (h hs).1.2 hp
    have lt : Z.ncard < Y.ncard := Set.ncard_lt_ncard hzy (Set.toFinite Y)
    exact ih Z.ncard (lt.trans_le hY) Z le_rfl (closed Y gy p)

#print axioms thin
#print axioms play
end Support136
