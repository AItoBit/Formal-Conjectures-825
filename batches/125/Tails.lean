import FormalConjectures.Arxiv.«1104.1579».CunninghamChain

/-! Exact lengths descend by deleting the first term. -/
namespace Batch125

open CunninghamChain

theorem shift₁ (p i : ℕ) : firstKindTerm (2*p+1) i = firstKindTerm p (i+1) := by
  induction i with
  | zero => rfl
  | succ i ih => exact congrArg (fun x : ℕ => 2*x+1) ih

theorem shift₂ (p i : ℕ) : secondKindTerm (2*p-1) i = secondKindTerm p (i+1) := by
  induction i with
  | zero => rfl
  | succ i ih => exact congrArg (fun x : ℕ => 2*x-1) ih

theorem tail₁ {k : ℕ} (hk : 0 < k)
    (h : Set.Infinite {p : ℕ | IsFirstKindChainOfLength p (k+1)}) :
    Set.Infinite {p : ℕ | IsFirstKindChainOfLength p k} := by
  have hi : Function.Injective (fun p : ℕ => 2*p+1) := by
    intro a b hab
    dsimp at hab
    omega
  apply (h.image hi.injOn).mono
  rintro _ ⟨p, hp, rfl⟩
  refine ⟨hk, ?_, ?_⟩
  · intro i hlt
    rw [shift₁]
    exact hp.2.1 (i+1) (by omega)
  · rw [shift₁]
    exact hp.2.2

theorem tail₂ {k : ℕ} (hk : 0 < k)
    (h : Set.Infinite {p : ℕ | IsSecondKindChainOfLength p (k+1)}) :
    Set.Infinite {p : ℕ | IsSecondKindChainOfLength p k} := by
  have hi : Function.Injective (fun p : ℕ => 2*p-1) := by
    intro a b hab
    dsimp at hab
    omega
  apply (h.image hi.injOn).mono
  rintro _ ⟨p, hp, rfl⟩
  refine ⟨hk, ?_, ?_⟩
  · intro i hlt
    rw [shift₂]
    exact hp.2.1 (i+1) (by omega)
  · rw [shift₂]
    exact hp.2.2

#print axioms shift₁
#print axioms shift₂
#print axioms tail₁
#print axioms tail₂
end Batch125
