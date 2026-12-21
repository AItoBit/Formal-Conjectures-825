import FormalConjectures.Arxiv.«2603.16004».PermutationAvoidanceGame

/-! The reverse-reply inductive predicate implies a second-player win. -/
namespace Batch136
open Arxiv.«2603.16004»

theorem fromReply {n k : ℕ} {X : Set (Equiv.Perm (Fin n))}
    (h : ReverseStrategyWins n k X) : IsPPosition n k X := by
  induction h with
  | intro X legal _ ih =>
    apply IsPPosition.intro
    rintro Y ⟨p, hp, rfl⟩
    exact IsNPosition.intro _ _ ⟨reversePattern p, legal p hp, rfl⟩ (ih p hp)

theorem eventual {k : ℕ}
    (h : ∃ m, ∀ n ≥ m, ReverseStrategyWins n k Set.univ) :
    ∃ m, ∀ n ≥ m, IsPPosition n k Set.univ := by
  obtain ⟨m, hm⟩ := h
  exact ⟨m, fun n hn => fromReply (hm n hn)⟩

#print axioms fromReply
#print axioms eventual
end Batch136
