import FormalConjectures.Arxiv.«2312.06629».IteratedPrimeMaps

/-! Orbit certificate for product collisions of shifted primes. -/
namespace Batch130
open Arxiv.«2312.06629»

theorem collision {s d e k p q : ℕ} (hk : k + 1 = s*s*d*e)
    (hp : p = s*d+1) (hq : q = s*e+1) (pp : p.Prime) (pq : q.Prime)
    (hd : ¬ (s*d*q).Prime) (he : ¬ (s*e*p).Prime)
    (hmaxd : (s*d*q).primeFactors.sup id = q)
    (hmaxe : (s*e*p).primeFactors.sup id = p) :
    {p, s*d*q, q, s*e*p} ∈ loops k := by
  have ha : p + k = s*d*q := by
    rw [hp, hq]
    calc
      _ = s*d + (k+1) := by omega
      _ = _ := by rw [hk]; ring
  have hb : q + k = s*e*p := by
    rw [hp, hq]
    calc
      _ = s*e + (k+1) := by omega
      _ = _ := by rw [hk]; ring
  have h₀ : phi k p = s*d*q := by rw [phi, ite_eq_left pp, ha]
  have h₁ : phi k (s*d*q) = q := by rw [phi, ite_eq_right hd, hmaxd]
  have h₂ : phi k q = s*e*p := by rw [phi, ite_eq_left pq, hb]
  have h₃ : phi k (s*e*p) = p := by rw [phi, ite_eq_right he, hmaxe]
  refine ⟨p, pp.two_le, ⟨4, by decide, ?_⟩, ?_⟩
  · change phi k (phi k (phi k (phi k p))) = p
    rw [h₀, h₁, h₂, h₃]
  · apply Set.Subset.antisymm
    · intro x hx
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with hx | hx | hx | hx <;> subst x
      · exact ⟨0, rfl⟩
      · exact ⟨1, h₀⟩
      · refine ⟨2, ?_⟩
        change phi k (phi k p) = _
        rw [h₀, h₁]
      · refine ⟨3, ?_⟩
        change phi k (phi k (phi k p)) = _
        rw [h₀, h₁, h₂]
    · rintro _ ⟨n, rfl⟩
      change (phi k)^[n] p ∈ ({p, s*d*q, q, s*e*p} : Set ℕ)
      induction n with
      | zero => exact Set.mem_insert _ _
      | succ n ih =>
        rw [Function.iterate_succ_apply']
        simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ih ⊢
        rcases ih with h | h | h | h <;> rw [h]
        · exact Or.inr (Or.inl (h₀))
        · exact Or.inr (Or.inr (Or.inl (h₁)))
        · exact Or.inr (Or.inr (Or.inr (h₂)))
        · exact Or.inl (h₃)

#print axioms collision
end Batch130
