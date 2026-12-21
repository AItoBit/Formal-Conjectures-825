/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
module

public import Mathlib

/-!
# Representation functions with prescribed rates of growth

Fix $h \ge 2$ and positive integers $b_1, \dots, b_h$ with $\gcd(b_1, \dots, b_h) = 1$. For
$A \subseteq \mathbb{Z}_{\ge 0}$ let $r_{A,h}(n)$ be the number of solutions
$(k_1, \dots, k_h) \in A^h$ of $b_1 k_1 + \dots + b_h k_h = n$. A probabilistic heuristic (a random
set with expected representation count $(1 - \varepsilon) \log n$ has $r(n) = 0$ infinitely often
almost surely) suggests that if $r_{A,h}(n) > 0$ for all large $n$, then
$\limsup_{n \to \infty} r_{A,h}(n) / \log n \ge 1$. This would strengthen the Erdős–Turán
conjecture that $r_{A,h}$ is unbounded for every additive basis $A$ of order $h$.

*Reference:*
[Representation functions with prescribed rates of growth](https://arxiv.org/abs/2405.01530)

**Representation functions with prescribed rates of growth**
by *Christian Táfula*
-/

@[expose] public section

open Filter

namespace Arxiv.«2405.01530»

/-- `repCount b A n` is the number of solutions `(k₁, …, k_h) ∈ Aʰ` of
`b₁ k₁ + ⋯ + b_h k_h = n`. -/
noncomputable def repCount {h : ℕ} (b : Fin h → ℕ) (A : Set ℕ) (n : ℕ) : ℕ :=
  {k : Fin h → ℕ | (∀ i, k i ∈ A) ∧ ∑ i, b i * k i = n}.ncard

end Arxiv.«2405.01530»

/-! Digit splitting refutes the unrestricted weighted statement. -/
namespace Batch132
open Filter Arxiv.«2405.01530»

inductive Good : ℕ → Prop
  | zero : Good 0
  | step {n r : ℕ} : Good n → r < 2 → Good (4*n+r)

lemma peel {x : ℕ} (h : Good x) : Good (x / 4) ∧ x % 4 < 2 := by
  cases h with
  | zero => exact ⟨Good.zero, by decide⟩
  | @step n r hn hr =>
    have e : (4*n+r)/4 = n := by omega
    exact ⟨by rw [e]; exact hn, by omega⟩

lemma splitDigits (n : ℕ) :
    ∃ x y : ℕ, Good x ∧ Good y ∧ x+2*y=n ∧
      ∀ a b : ℕ, Good a → Good b → a+2*b=n → a=x ∧ b=y := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hz : n = 0
    · exact ⟨0, 0, Good.zero, Good.zero, by omega, by intros; omega⟩
    obtain ⟨x, y, hx, hy, he, hu⟩ := ih (n/4) (by omega)
    refine ⟨4*x+n%2, 4*y+n%4/2, Good.step hx (by omega), Good.step hy (by omega),
      by omega, ?_⟩
    intro a b ha hb hab
    obtain ⟨ha', ra⟩ := peel ha
    obtain ⟨hb', rb⟩ := peel hb
    obtain ⟨ax, by'⟩ := hu (a/4) (b/4) ha' hb' (by omega)
    omega

def coeff : Fin 2 → ℕ := ![1, 2]

theorem exactCount (n : ℕ) : repCount coeff {x | Good x} n = 1 := by
  obtain ⟨x, y, hx, hy, he, hu⟩ := splitDigits n
  let v : Fin 2 → ℕ := ![x, y]
  have hv : ∀ i, Good (v i) := by
    intro i
    fin_cases i
    · exact hx
    · exact hy
  have formula (k : Fin 2 → ℕ) : ∑ i, coeff i * k i = k 0 + 2*k 1 := by
    rw [Fin.sum_univ_two]
    change 1*k 0 + 2*k 1 = _
    rw [one_mul]
  unfold repCount
  suffices eq : {k : Fin 2 → ℕ | (∀ i, k i ∈ {x | Good x}) ∧ ∑ i, coeff i * k i = n} =
      {v} by rw [eq, Set.ncard_singleton]
  ext k
  change ((∀ i, Good (k i)) ∧ ∑ i, coeff i * k i = n) ↔ k = v
  rw [formula]
  constructor
  · rintro ⟨hk, h⟩
    obtain ⟨h0,h1⟩ := hu (k 0) (k 1) (hk 0) (hk 1) h
    funext i
    fin_cases i
    · exact h0
    · exact h1
  · rintro rfl
    exact ⟨hv, he⟩

theorem refutation : ¬ ∀ (h : ℕ), 2 ≤ h → ∀ (b : Fin h → ℕ), (∀ i, 0 < b i) →
    Finset.univ.gcd b = 1 → ∀ (A : Set ℕ), (∀ᶠ n in atTop, 0 < repCount b A n) →
    ∀ c : ℝ, c < 1 → ∃ᶠ n : ℕ in atTop, c * Real.log n < (repCount b A n : ℝ) := by
  intro H
  have hg : Finset.univ.gcd coeff = 1 := by
    apply Nat.eq_one_of_dvd_one
    exact Finset.gcd_dvd (Finset.mem_univ (0 : Fin 2)) (f := coeff)
  have hp : ∀ᶠ n in atTop, 0 < repCount coeff {x | Good x} n :=
    Eventually.of_forall fun n => by rw [exactCount]; decide
  have hf := H 2 le_rfl coeff (by intro i; fin_cases i <;> decide) hg _ hp (1/2) (by norm_num)
  have ht : Tendsto (fun n : ℕ => Real.log n) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  obtain ⟨n, hn, hl⟩ := (hf.and_eventually (ht.eventually (eventually_ge_atTop 2))).exists
  rw [exactCount, Nat.cast_one] at hn
  change 2 ≤ Real.log n at hl
  linarith

#print axioms exactCount
#print axioms refutation
end Batch132
