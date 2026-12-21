import FormalConjectures.Arxiv.«2404.02329».LeastPrimeInAP

/-! A least-prime certificate and a simultaneous initial gap in the odd lift of 2. -/
namespace Batch131
open Arxiv.«2404.02329»

theorem certificate {n a p : ℕ} (hp : p.Prime) (ha : p ≡ a [MOD n])
    (h : ∀ q : ℕ, q.Prime → q ≡ a [MOD n] → p ≤ q) :
    leastPrimeIn n a = p := by
  let S : Set ℕ := {q | q.Prime ∧ q ≡ a [MOD n]}
  have hm : p ∈ S := ⟨hp, ha⟩
  have hs : sInf S ∈ S := Nat.sInf_mem ⟨p, hm⟩
  exact le_antisymm (Nat.sInf_le hm) (h _ hs.1 hs.2)

theorem initialGap (n B : ℕ) (hn : 1 < n)
    (hall : ∀ j : ℕ, 1 ≤ j → j ≤ B → j + 2 ∣ n - 1)
    (j : ℕ) (hj : 1 ≤ j) (hb : j ≤ B) : ¬ (j*n+2).Prime := by
  have hd : j + 2 ∣ j*n+2 := by
    have e : j*n+2 = j*(n-1)+(j+2) := by
      rw [Nat.mul_sub, Nat.mul_one]
      have h := Nat.mul_le_mul_left j (show 1 ≤ n by omega)
      omega
    rw [e]
    exact dvd_add (dvd_mul_of_dvd_right (hall j hj hb) j) (dvd_refl _)
  intro hp
  have hlt : j < j*n := by
    simpa using Nat.mul_lt_mul_of_pos_left hn (show 0 < j by omega)
  rcases (Nat.dvd_prime hp).mp hd with h | h <;> omega

#print axioms certificate
#print axioms initialGap
end Batch131
