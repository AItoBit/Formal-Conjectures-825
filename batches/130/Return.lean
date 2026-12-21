import FormalConjectures.Arxiv.«2312.06629».IteratedPrimeMaps

/-! A divisibility constraint on periodic points. -/
namespace Batch130
open Arxiv.«2312.06629»

theorem oneDrop (k p a d : ℕ) (hp : p.Prime) (hkpos : 0 < k)
    (h : p + d * k = a * p) (h1 : (p+k).Prime) : p ∣ d := by
  have hdiv : p ∣ d * k := by
    have hh : p ∣ p + d*k := by rw [h]; exact dvd_mul_left p a
    exact (Nat.dvd_add_right (dvd_refl p)).mp hh
  rcases hp.dvd_mul.mp hdiv with hpd | hpk
  · exact hpd
  have he := (Nat.prime_dvd_prime_iff_eq hp h1).mp (dvd_add (dvd_refl p) hpk)
  have hk : k = 0 := by omega
  omega

#print axioms oneDrop
end Batch130
