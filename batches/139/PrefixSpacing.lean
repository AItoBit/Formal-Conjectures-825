import FormalConjectures.Arxiv.«2607.23662».SelfPrefixPowersOfTwo

/-! Two genuine prefix hits force a gap growing with the smaller exponent. -/

namespace Research825

open Arxiv.«2607.23662»

theorem prefixSpacing {m d : ℕ} (hd : 0 < d) (hm : m ∈ selfPrefixSet)
    (hn : m + d ∈ selfPrefixSet) : m < (d + 1) * 2 ^ d := by
  obtain ⟨_, k, hlo, hhi⟩ := hm
  obtain ⟨_, l, hlow, hhigh⟩ := hn
  rw [pow_add] at hlow hhigh
  have ha : m * (2 ^ d * 10 ^ k) < (m + d + 1) * 10 ^ l := by
    calc
      _ = m * 10 ^ k * 2 ^ d := by ring
      _ ≤ 2 ^ m * 2 ^ d := Nat.mul_le_mul_right _ hlo
      _ < _ := hhigh
  have hb : 10 ^ l < 2 ^ d * 10 ^ k := by
    suffices (m + 1) * 10 ^ l < (m + 1) * (2 ^ d * 10 ^ k) from Nat.lt_of_mul_lt_mul_left this
    calc
      _ ≤ (m + d) * 10 ^ l := Nat.mul_le_mul_right _ (by omega)
      _ ≤ 2 ^ m * 2 ^ d := hlow
      _ < (m + 1) * 10 ^ k * 2 ^ d := Nat.mul_lt_mul_of_pos_right hhi (by positivity)
      _ = _ := by ring
  by_cases h : k ≤ l
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [pow_add 10, mul_comm (10 ^ k) (10 ^ j)] at ha hb
    have hu : 10 ^ j < 2 ^ d := Nat.lt_of_mul_lt_mul_right hb
    have hv : m * 2 ^ d < (m + d + 1) * 10 ^ j := by
      suffices m * 2 ^ d * 10 ^ k < (m + d + 1) * 10 ^ j * 10 ^ k from Nat.lt_of_mul_lt_mul_right this
      simpa only [mul_assoc] using ha
    nlinarith [Nat.mul_le_mul_left m (show 10 ^ j + 1 ≤ 2 ^ d by omega),
      Nat.mul_le_mul_left (d + 1) hu.le]
  · have hl : 10 ^ l ≤ 10 ^ k := Nat.pow_le_pow_right (by decide) (by omega)
    have hv : m * 2 ^ d < m + d + 1 := by
      have hw := ha.trans_le (Nat.mul_le_mul_left (m+d+1) hl)
      rw [← mul_assoc] at hw
      exact Nat.lt_of_mul_lt_mul_right hw
    have hp : 2 ≤ 2 ^ d := by
      calc
        2 = 2 ^ (1 : ℕ) := by norm_num
        _ ≤ 2 ^ d := Nat.pow_le_pow_right (by decide) hd
    nlinarith [Nat.mul_le_mul_left m hp, Nat.mul_le_mul_left (d + 1) hp]

#print axioms prefixSpacing

end Research825
