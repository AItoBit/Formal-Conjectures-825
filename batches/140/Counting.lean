import FormalConjectures.Arxiv.«2607.23662».SelfPrefixPowersOfTwo

/-! A conditional implication between the two distinct self-prefix problems. -/

namespace Research825

open Filter Asymptotics Arxiv.«2607.23662»

theorem infinite_of_count_law
    (h : (fun X : ℕ => ((selfPrefixSet ∩ Set.Icc 1 X).ncard : ℝ)) ~[atTop]
      fun X : ℕ => Real.logb 10 X) : selfPrefixSet.Infinite := by
  intro hf
  have ht : Tendsto (fun X : ℕ => Real.logb 10 X) atTop atTop :=
    (Real.tendsto_logb_atTop (show (1 : ℝ) < 10 by norm_num)).comp
      tendsto_natCast_atTop_atTop
  obtain ⟨X, hX⟩ := ((h.symm.tendsto_atTop ht).eventually
    (eventually_gt_atTop (selfPrefixSet.ncard : ℝ))).exists
  have hm : (selfPrefixSet ∩ Set.Icc 1 X).ncard ≤ selfPrefixSet.ncard :=
    Set.ncard_le_ncard Set.inter_subset_left hf
  exact (not_lt_of_ge (Nat.cast_le.mpr hm : ((selfPrefixSet ∩ Set.Icc 1 X).ncard : ℝ)
    ≤ selfPrefixSet.ncard)) hX

#print axioms infinite_of_count_law

end Research825
