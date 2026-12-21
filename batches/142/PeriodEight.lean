import FormalConjectures.Arxiv.«2610.09474».MonomialCayleyGraphs

/-! Arithmetic and graph steps of the degree-fourteen family. -/
namespace Research825.PeriodEight

def modulus (u : ℤ) := 2*u^2 - 1
def a (u : ℤ) := u^2 - 1
def b (u : ℤ) := u^2 + u

theorem recurrence (u : ℤ) :
    (-2*u-1)*a u - b u = -(u+1)*modulus u ∧
    (-2*u+1)*b u - a u = -(u+1)*modulus u ∧
    (-2*u)^2 - 2 = 2*modulus u ∧ 1 + u*(-2*u) = -modulus u := by
  unfold a b modulus
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem trace_zero {R : Type} [CommRing R] (k t : R)
    (ht : t^2 = 2) (hu : 1 + (174*k)*t = 0) :
    1 + t*(t^2-1)*(t^2-2)*(t^2-4) - 87*k*t*(t^2-1)*(t^2-4) = 0 := by
  rw [ht]
  linear_combination hu

theorem separation (u : ℤ) (h : 4 ≤ u) :
    modulus u < 3*a u ∧ a u ≤ b u ∧ 3*b u < 2*modulus u := by
  have hh : 4*u ≤ u^2 := by nlinarith
  unfold modulus a b
  constructor
  · nlinarith
  constructor <;> nlinarith

theorem color {V : Type} (G : SimpleGraph V) (u : ℤ) (h : 4 ≤ u)
    (r : V → ℤ) (hr : ∀ v, 0 ≤ r v ∧ r v < modulus u)
    (edges : ∀ v w, G.Adj v w →
      |r v - r w| ∈ ({a u, b u, modulus u - a u, modulus u - b u} : Set ℤ)) :
    G.chromaticNumber ≤ 3 := by
  have hc : G.Colorable 3 := by
    refine ⟨SimpleGraph.Coloring.mk (fun v =>
      if 3*r v < modulus u then (0 : Fin 3)
      else if 3*r v < 2*modulus u then 1 else 2) ?_⟩
    intro v w hv e
    have hs := edges v w hv
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hs
    obtain ⟨ha,hab,hb⟩ := separation u h
    have hd : modulus u < 3*|r v - r w| := by omega
    have hv' := hr v
    have hw' := hr w
    clear hs
    rcases le_total (r v - r w) 0 with hneg | hpos
    · rw [abs_of_nonpos hneg] at hd
      split_ifs at e <;> omega
    · rw [abs_of_nonneg hpos] at hd
      split_ifs at e <;> omega
  simpa using hc.chromaticNumber_le

#print axioms recurrence
#print axioms trace_zero
#print axioms separation
#print axioms color
end Research825.PeriodEight
