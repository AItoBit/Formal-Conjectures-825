/- Robert Smith's counterexample to the uniqueness question in arXiv:2602.02349.
   Standalone three-dimensional certificate. Run lean -s 65536 Smith765.lean with Lean 4.34.1.
   Source: https://certxiv.org/abs/certxiv:2612.00057
-/
set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
private theorem scan765 :
    ((List.range 2600).all fun a =>
      if 480 ≤ a ∧ 3232819590 % a = 0 then
        (List.range 2600).all fun b =>
          if a ≤ b ∧ (3232819590 / a) % b = 0 then
            decide (6644911 ≤ a*b + a*((3232819590 / a) / b) + 3232819590 / a)
          else true
      else true) = true := by
  decide +kernel

theorem lower765 (a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c)
    (vol : a * (b * c) = 3232819590) :
    6644911 ≤ a*b + a*c + b*c := by
  apply Classical.byContradiction
  intro h
  have bb := Nat.mul_le_mul_left b hbc
  have hb : b < 2600 := by
    apply Classical.byContradiction
    intro hn
    have hh := Nat.mul_le_mul (show 2600 ≤ b by omega) (show 2600 ≤ b by omega)
    omega
  have ha : 480 ≤ a := by
    apply Classical.byContradiction
    intro hn
    have hh := Nat.mul_le_mul (show a ≤ 480 by omega) (show b*c ≤ 6644911 by omega)
    omega
  have da : 3232819590 % a = 0 := Nat.mod_eq_zero_of_dvd ⟨b*c, vol.symm⟩
  have qa : 3232819590 / a = b*c := by
    rw [← vol, Nat.mul_div_cancel_left _ (by omega : 0 < a)]
  have db : (b*c) % b = 0 := Nat.mod_eq_zero_of_dvd ⟨c, rfl⟩
  have s := List.all_eq_true.mp scan765 a (List.mem_range.mpr (by omega))
  rw [ite_eq_left ⟨ha, da⟩] at s
  have t := List.all_eq_true.mp s b (List.mem_range.mpr hb)
  rw [qa, ite_eq_left ⟨hab, db⟩, Nat.mul_div_cancel_left _ (by omega : 0 < b)] at t
  exact h (of_decide_eq_true t)

abbrev Triple765 := Nat × Nat × Nat

def valid765 (d : Triple765) : Prop :=
  0 < d.1 ∧ d.1 ≤ d.2.1 ∧ d.2.1 ≤ d.2.2 ∧ d.1 * (d.2.1 * d.2.2) = 3232819590

def area765 (d : Triple765) : Nat :=
  d.1*d.2.1 + d.1*d.2.2 + d.2.1*d.2.2

def optimal765 (d : Triple765) : Prop :=
  valid765 d ∧ ∀ e, valid765 e → area765 d ≤ area765 e

theorem smith765 : ∃ a b, optimal765 a ∧ optimal765 b ∧ a ≠ b := by
  have bound : ∀ e, valid765 e → 6644911 ≤ area765 e := by
    intro e he
    exact lower765 _ _ _ he.2.1 he.2.2.1 he.2.2.2
  refine ⟨(1183,1617,1690), (1274,1365,1859), ⟨?_, bound⟩, ⟨?_, bound⟩, ?_⟩
  · unfold valid765
    decide +kernel
  · unfold valid765
    decide +kernel
  · decide +kernel

#print axioms smith765
