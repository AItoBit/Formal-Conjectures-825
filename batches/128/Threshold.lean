import FormalConjectures.Arxiv.«2110.04263».MultiplicativePersistence

/-! Exact stopping test and obstruction in the image of the first step. -/
namespace Batch128
open Arxiv.«2110.04263»

theorem threshold (n b : ℕ) :
    (∃ i ≤ b, digitProduct^[i] n < 10) ↔ digitProduct^[b] n < 10 := by
  constructor
  · rintro ⟨i, hi, h⟩
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hi
    rw [Nat.add_comm i j, Function.iterate_add_apply]
    have he := digit_product_eq_of_lt_ten h
    rw [Function.iterate_fixed he j]
    exact h
  · exact fun h => ⟨b, le_rfl, h⟩

theorem image_test :
    (∀ n : ℕ, ∃ i ≤ 11, digitProduct^[i] n < 10) ↔
      ∀ a ∈ Set.range digitProduct, digitProduct^[10] a < 10 := by
  constructor
  · rintro h _ ⟨n, rfl⟩
    exact (threshold n 11).mp (h n)
  · intro h n
    exact (threshold n 11).mpr (h _ ⟨n, rfl⟩)

#print axioms threshold
#print axioms image_test
end Batch128
