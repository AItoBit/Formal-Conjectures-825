import Tx757Minimum

/- Matching side of the order-48 counterexample, using the same closed
   neighborhoods as Tx757Minimum. An edge can be added to a matching
   exactly when neither endpoint occurs in the matching. -/
namespace Tx757

abbrev Edges := List (Nat × Nat)
def endpoints (m : Edges) := m.flatMap fun e => [e.1, e.2]
def edge (i j : Nat) := i ∈ vs ∧ j ∈ vs ∧ i ≠ j ∧ j ∈ row i
def isMatching (m : Edges) :=
  (endpoints m).Nodup ∧ ∀ e ∈ m, edge e.1 e.2
def isMaximal (m : Edges) :=
  isMatching m ∧ ∀ i j, edge i j → i ∈ endpoints m ∨ j ∈ endpoints m

def pairs : Edges := (List.range 15).map fun i => (2*i, 2*i+1)

theorem pairs_matching : isMatching pairs := by
  constructor
  · unfold endpoints pairs
    decide +kernel
  · intro e he
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp he
    have h := graph_certificate.2.1
    unfold maximal at h
    rw [Bool.and_eq_true] at h
    have a := List.all_eq_true.mp h.1 i hi
    have b := List.mem_range.mp hi
    change edge (2*i) (2*i+1)
    exact ⟨List.mem_range.mpr (by omega), List.mem_range.mpr (by omega),
      by omega, List.contains_iff_mem.mp a⟩

theorem pairs_maximal : isMaximal pairs := by
  refine ⟨pairs_matching, ?_⟩
  have ep : endpoints pairs = List.range 30 := by decide +kernel
  intro i j h
  obtain ⟨iv,_,ne,ji⟩ := h
  rw [ep, List.mem_range, List.mem_range]
  have hm := graph_certificate.2.1
  unfold maximal at hm
  rw [Bool.and_eq_true] at hm
  have a := List.all_eq_true.mp hm.2 i iv
  rw [Bool.or_eq_true] at a
  rcases a with lt | rest
  · exact Or.inl (of_decide_eq_true lt)
  have b := List.all_eq_true.mp rest j ji
  simp only [Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at b
  exact Or.inr (b.resolve_left (Ne.symm ne))

theorem counterexample :
    regular = true ∧ ∃ m : Edges, isMaximal m ∧ m.length = 15 ∧
      (∃ s, admissible s ∧ s.length = 16) ∧
      ∀ s, admissible s → m.length < s.length := by
  refine ⟨graph_certificate.1,pairs,pairs_maximal,by decide +kernel,
    ⟨witness,exact_minimum.1,exact_minimum.2.1⟩,?_⟩
  intro s hs
  have h := exact_minimum.2.2 s hs
  rw [exact_minimum.2.1] at h
  exact Nat.lt_of_lt_of_le (by decide +kernel : pairs.length < 16) h

#print axioms counterexample
end Tx757
