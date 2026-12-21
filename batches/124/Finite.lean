import FormalConjectures.Arxiv.«1003.1454».BaseSequences
import FormalConjectures.Arxiv.«1102.5727».CostasArray32

/-! A base sequence witness and a restriction on equal sums of dots. -/
namespace Batch124

theorem length_four : Arxiv.«1003.1454».IsBaseSequence 4
    [1,1,1,-1,1] [1,1,1,-1,-1] [1,1,-1,1] [1,1,-1,1] := by
  decide

open Arxiv.«1102.5727»

theorem unique_sum {n : ℕ} {f : Equiv.Perm (Fin n)} (hf : IsCostas f)
    {i j k l : Fin n} (hij : i ≤ j) (hkl : k ≤ l)
    (hx : i.val + j.val = k.val + l.val)
    (hy : (f i).val + (f j).val = (f k).val + (f l).val) :
    i = k ∧ j = l := by
  rcases lt_trichotomy i k with h | h | h
  · have eq : displacement f i k = displacement f l j := by
      apply Prod.ext <;> dsimp [displacement] <;> omega
    obtain ⟨e, _⟩ := hf i k l j h (by omega) eq
    omega
  · exact ⟨h, by omega⟩
  · have eq : displacement f k i = displacement f j l := by
      apply Prod.ext <;> dsimp [displacement] <;> omega
    obtain ⟨e, _⟩ := hf k i j l h (by omega) eq
    omega

#print axioms length_four
#print axioms unique_sum
end Batch124
