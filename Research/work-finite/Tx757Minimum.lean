import Tx757
namespace Tx757
set_option maxHeartbeats 0
theorem bits :
    (vs.all fun i => has full i && ((row i).length == 4) &&
      vs.all fun j => ((full - mask j) &&& 2^i) ==
        (if (row i).contains j then 0 else 2^i)) = true := by
  decide +kernel

theorem shrink (u i j : Nat) (hi : i ∈ vs) (hj : j ∈ vs) :
    has (u &&& (full - mask j)) i = true ↔ has u i = true ∧ j ∉ row i := by
  have a := List.all_eq_true.mp bits i hi
  simp only [Bool.and_eq_true] at a
  have b := List.all_eq_true.mp a.2 j hj
  rw [beq_iff_eq] at b
  unfold has
  rw [Nat.and_assoc, b]
  by_cases h : j ∈ row i <;> simp [h]

theorem count (a b : List Nat) (n : a.Nodup) (s : a ⊆ b) : a.length ≤ b.length := by
  induction a generalizing b with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx,hn⟩ := List.nodup_cons.mp n
    have xb : x ∈ b := s (by simp)
    have h := ih (b.erase x) hn (by
      intro y hy
      have ne : y ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne ne).mpr (s (by simp [hy])))
    rw [List.length_erase_of_mem xb] at h
    have nz : b ≠ [] := by intro e; simp [e] at xb
    simp only [List.length_cons]
    have := List.length_pos_iff.mpr nz
    omega

def independent (s : List Nat) := ∀ i ∈ s, ∀ j ∈ s, j ∈ row i → j = i
def possible (k u : Nat) := ∃ s : List Nat, s.Nodup ∧ s.length ≤ k ∧ s ⊆ vs ∧
  independent s ∧ (∀ i ∈ s, has u i = true) ∧
  ∀ i ∈ vs, has u i = true → ∃ j ∈ s, j ∈ row i

theorem capacity (k u : Nat) (h : possible k u) :
    (vs.filter (has u)).length ≤ 4*k := by
  obtain ⟨s,_,hk,sv,_,_,dom⟩ := h
  have size : ∀ t : List Nat, t ⊆ vs → (t.flatMap row).length = 4*t.length := by
    intro t ht
    induction t with
    | nil => simp
    | cons x xs ih =>
      have hx := List.all_eq_true.mp bits x (ht (by simp))
      simp only [Bool.and_eq_true, beq_iff_eq] at hx
      rw [List.flatMap_cons, List.length_append, hx.1.2, ih (by intro i hi; exact ht (by simp [hi])), List.length_cons]
      omega
  apply Nat.le_trans _ (Nat.mul_le_mul_left 4 hk)
  rw [← size s sv]
  apply count _ _ (List.Nodup.sublist List.filter_sublist List.nodup_range)
  intro i hi
  obtain ⟨iv,hu⟩ := List.mem_filter.mp hi
  obtain ⟨j,js,ji⟩ := dom i iv hu
  have reg := List.all_eq_true.mp graph_certificate.1 i iv
  simp only [Bool.and_eq_true] at reg
  have sym := List.all_eq_true.mp reg.2 j ji
  simp only [Bool.and_eq_true] at sym
  exact List.mem_flatMap.mpr ⟨j,js, by simpa using sym.2⟩

theorem branch (k u p : Nat) (h : possible k u) (hp : p < 48) (hu : has u p = true) :
    ∃ j ∈ row p, has u j = true ∧ possible (k-1) (u &&& (full - mask j)) := by
  obtain ⟨s,n,hk,sv,ind,live,dom⟩ := h
  obtain ⟨j,js,jp⟩ := dom p (List.mem_range.mpr hp) hu
  have sub : s.erase j ⊆ s := List.erase_subset
  refine ⟨j,jp,live j js,s.erase j,n.erase j,?_,fun _ hi => sv (sub hi),?_,?_,?_⟩
  · rw [List.length_erase_of_mem js]; omega
  · exact fun i hi l hl => ind i (sub hi) l (sub hl)
  · intro i hi
    apply (shrink u i j (sv (sub hi)) (sv js)).mpr
    refine ⟨live i (sub hi),fun ji => ?_⟩
    have e := ind i (sub hi) j js ji
    exact n.not_mem_erase (e.symm ▸ hi : j ∈ s.erase j)
  · intro i iv hi
    obtain ⟨old,ne⟩ := (shrink u i j iv (sv js)).mp hi
    obtain ⟨l,ls,li⟩ := dom i iv old
    have lj : l ≠ j := by rintro rfl; contradiction
    exact ⟨l,(List.mem_erase_of_ne lj).mpr ls,li⟩

theorem lower_bound (s : List Nat) (nd : s.Nodup) (sv : s ⊆ vs)
    (ind : independent s) (dom : ∀ i ∈ vs, ∃ j ∈ s, j ∈ row i) : 16 ≤ s.length := by
  apply Classical.byContradiction
  intro small
  apply exclude possible capacity branch
  refine ⟨s,nd,by omega,sv,ind,?_,fun i hi _ => dom i hi⟩
  intro i hi
  have a := List.all_eq_true.mp bits i (sv hi)
  simp only [Bool.and_eq_true] at a
  exact a.1.1
#print axioms lower_bound

def admissible (s : List Nat) := s.Nodup ∧ s ⊆ vs ∧ independent s ∧
  ∀ i ∈ vs, ∃ j ∈ s, j ∈ row i

theorem exact_minimum : admissible witness ∧ witness.length = 16 ∧
    ∀ s, admissible s → witness.length ≤ s.length := by
  have h := graph_certificate.2.2
  simp only [upper, Bool.and_eq_true, beq_iff_eq, List.all_eq_true,
    List.any_eq_true, List.contains_iff_mem, Bool.or_eq_true, decide_eq_true_eq
    ] at h
  have len : witness.length = 16 := by decide +kernel
  refine ⟨⟨?_,?_,?_,?_⟩,len,?_⟩
  · unfold witness
    decide +kernel
  · intro i hi
    exact List.mem_range.mpr (h.1.2 i hi).1
  · intro i hi j hj ji
    rcases (h.1.2 i hi).2 j ji with eq | no
    · exact eq
    · simp [hj] at no
  · intro i hi
    obtain ⟨j,ji,js⟩ := h.2 i hi
    exact ⟨j,js,ji⟩
  · rintro s ⟨nd,sv,ind,dom⟩
    rw [len]
    exact lower_bound s nd sv ind dom
#print axioms exact_minimum
end Tx757
