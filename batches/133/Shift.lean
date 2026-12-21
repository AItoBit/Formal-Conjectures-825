import FormalConjectures.Arxiv.«2412.12041».SupernaturalPrimes

/-! Composition and unbounded witnesses for the two natural-function questions. -/
namespace Batch133
open Arxiv.«2412.12041»

lemma substitute {f g : ℕ+ → ℕ+} (hf : IsNatural f) (hg : IsNatural g) :
    IsNatural (fun n => f (g n)) := by
  induction hf with
  | id => exact hg
  | const c => exact .const c
  | add _ _ h k => exact .add h k
  | mul _ _ h k => exact .mul h k
  | pow _ _ h k => exact .pow h k

lemma growth {f : ℕ+ → ℕ+} (hf : IsNatural f) :
    (∃ c, ∀ n, f n = c) ∨ ∀ n, n ≤ f n := by
  induction hf with
  | id => exact Or.inr fun _ => le_rfl
  | const c => exact Or.inl ⟨c, fun _ => rfl⟩
  | @add f g _ _ h k =>
    rcases h with ⟨c,h⟩ | h
    · rcases k with ⟨d,k⟩ | k
      · exact Or.inl ⟨c+d, fun n => congrArg₂ (· + ·) (h n) (k n)⟩
      · right
        intro n
        exact (k n).trans (show (g n : ℕ) ≤ (f n : ℕ) + (g n : ℕ) from Nat.le_add_left _ _)
    · right
      intro n
      exact (h n).trans (show (f n : ℕ) ≤ (f n : ℕ) + (g n : ℕ) from Nat.le_add_right _ _)
  | @mul f g _ _ h k =>
    rcases h with ⟨c,h⟩ | h
    · rcases k with ⟨d,k⟩ | k
      · exact Or.inl ⟨c*d, fun n => congrArg₂ (· * ·) (h n) (k n)⟩
      · right
        intro n
        exact (k n).trans (show (g n : ℕ) ≤ (f n : ℕ) * (g n : ℕ) from
          Nat.le_mul_of_pos_left _ (f n).pos)
    · right
      intro n
      exact (h n).trans (show (f n : ℕ) ≤ (f n : ℕ) * (g n : ℕ) from
        Nat.le_mul_of_pos_right _ (g n).pos)
  | @pow f g _ _ h k =>
    rcases h with ⟨c,h⟩ | h
    · by_cases hc : c = 1
      · left
        exact ⟨1, fun n => by simp [h, hc]⟩
      rcases k with ⟨d,k⟩ | k
      · exact Or.inl ⟨c^(d : ℕ), fun n => by simp only [h, k]⟩
      · right
        intro n
        change (n : ℕ) ≤ ((f n ^ (g n : ℕ) : ℕ+) : ℕ)
        rw [h, PNat.pow_coe]
        have h2 : 2 ≤ (c : ℕ) := by
          have hne : (c : ℕ) ≠ 1 := fun e => hc (Subtype.ext e)
          have hpos : 0 < (c : ℕ) := c.pos
          omega
        exact le_trans (show (n : ℕ) ≤ (g n : ℕ) from k n)
          ((show (g n : ℕ) < 2 ^ (g n : ℕ) from Nat.lt_two_pow_self).le.trans (Nat.pow_le_pow_left h2 _))
    · right
      intro n
      change (n : ℕ) ≤ ((f n ^ (g n : ℕ) : ℕ+) : ℕ)
      rw [PNat.pow_coe]
      exact le_trans (show (n : ℕ) ≤ (f n : ℕ) from h n)
        (by simpa only [pow_one] using Nat.pow_le_pow_right (f n).pos (show 1 ≤ (g n : ℕ) from (g n).pos))

theorem upgrade (H : ∀ f : ℕ+ → ℕ+, IsNatural f → (¬∃ c, ∀ n, f n = c) →
    ∃ n, ¬(f n : ℕ).Prime) (f : ℕ+ → ℕ+) (hf : IsNatural f)
    (hc : ¬∃ c, ∀ n, f n = c) : {n : ℕ+ | ¬(f n : ℕ).Prime}.Infinite := by
  intro fin
  obtain ⟨m, hm⟩ := fin.bddAbove
  have grow := (growth hf).resolve_left hc
  have hn : ¬∃ c, ∀ n : ℕ+, f (n+m) = c := by
    rintro ⟨c, he⟩
    have := grow (c+m)
    rw [he] at this
    change (c : ℕ) + (m : ℕ) ≤ (c : ℕ) at this
    have hmpos : 0 < (m : ℕ) := m.pos
    omega
  obtain ⟨n, h⟩ := H _ (substitute hf (.add .id (.const m))) hn
  have : n + m ≤ m := hm (show n+m ∈ {x : ℕ+ | ¬(f x : ℕ).Prime} from h)
  change (n : ℕ) + (m : ℕ) ≤ (m : ℕ) at this
  have hnpos : 0 < (n : ℕ) := n.pos
  omega

#print axioms substitute
#print axioms growth
#print axioms upgrade
end Batch133
