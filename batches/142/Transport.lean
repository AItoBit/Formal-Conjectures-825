import EarIntersectingTriangulations.ChallengeDefs

/-! Transport to raw chord pairs. The three predicate bodies come from
FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean,
Copyright 2026 The Formal Conjectures Authors, Apache-2.0. -/
namespace Research825
open EarIntersectingTriangulations Finset

def IsChord (n : ℕ) (c : ℕ × ℕ) : Prop :=
  c.1 + 2 ≤ c.2 ∧ c.2 < n ∧ ¬ (c.1 = 0 ∧ c.2 = n - 1)
def Crosses (c d : ℕ × ℕ) : Prop :=
  (c.1 < d.1 ∧ d.1 < c.2 ∧ c.2 < d.2) ∨ (d.1 < c.1 ∧ c.1 < d.2 ∧ d.2 < c.2)
def IsTriangulation (n : ℕ) (T : Finset (ℕ × ℕ)) : Prop :=
  (∀ c ∈ T, IsChord n c) ∧ (∀ c ∈ T, ∀ d ∈ T, ¬ Crosses c d) ∧ T.card = n - 3

variable {n : ℕ}

def raw (c : Chord n) : ℕ × ℕ := (c.lo.val, c.hi.val)

theorem raw_inj : Function.Injective (raw (n := n)) := by
  rintro ⟨a,b,h,k⟩ ⟨c,d,u,v⟩ e
  have h₁ : a = c := Fin.ext (congrArg Prod.fst e)
  have h₂ : b = d := Fin.ext (congrArg Prod.snd e)
  subst c
  subst d
  rfl

theorem lift_set (S : Finset (ℕ × ℕ)) (hs : IsTriangulation n S) :
    ∃ T : Triangulation n, T.val.image raw = S := by
  classical
  let f : {c // c ∈ S} → Chord n := fun c =>
    have h := hs.1 c.val c.property
    ⟨⟨c.val.1, by unfold IsChord at h; omega⟩, ⟨c.val.2,h.2.1⟩, h.1,
      by change c.val.2 + 1 < c.val.1 + n; unfold IsChord at h; omega⟩
  let U := S.attach.image f
  have hu : U.image raw = S := by
    ext x
    rw [mem_image]
    constructor
    · rintro ⟨c,hc,rfl⟩
      obtain ⟨z,_,rfl⟩ := mem_image.mp hc
      exact z.property
    · intro hx
      exact ⟨f ⟨x,hx⟩, mem_image_of_mem f (mem_attach S ⟨x,hx⟩), rfl⟩
  have hm : ∀ c ∈ U, raw c ∈ S := fun c hc => hu ▸ mem_image_of_mem raw hc
  refine ⟨⟨U, ?_, ?_⟩, hu⟩
  · rw [← card_image_of_injective U raw_inj, hu, hs.2.2]
  · intro c hc d hd
    exact hs.2.1 _ (hm c hc) _ (hm d hd)

theorem transport (n : ℕ) (hn : 4 ≤ n)
    (bound : 4 ≤ n → ∀ {F : Finset (Triangulation n)},
      KalaiMeagher.Intersecting F → F.card ≤ catalan (n - 3))
    (𝒯 : Finset (Finset (ℕ × ℕ)))
    (h𝒯 : ∀ T ∈ 𝒯, IsTriangulation n T) (hint : ∀ T ∈ 𝒯, ∀ S ∈ 𝒯, (T ∩ S).Nonempty) :
    𝒯.card ≤ catalan (n - 3) := by
  classical
  let f : {S // S ∈ 𝒯} → Triangulation n :=
    fun s => (lift_set s.val (h𝒯 _ s.property)).choose
  have hf : ∀ s, (f s).val.image raw = s.val :=
    fun s => (lift_set s.val (h𝒯 _ s.property)).choose_spec
  have hi : Function.Injective f := by
    intro s t e
    apply Subtype.ext
    rw [← hf s, ← hf t, e]
  have h : KalaiMeagher.Intersecting (𝒯.attach.image f) := by
    intro A ha B hb _
    obtain ⟨s,_,rfl⟩ := mem_image.mp ha
    obtain ⟨t,_,rfl⟩ := mem_image.mp hb
    obtain ⟨c,hc⟩ := hint _ s.property _ t.property
    rw [mem_inter, ← hf s, ← hf t] at hc
    obtain ⟨a,ha,ea⟩ := mem_image.mp hc.1
    obtain ⟨b,hb,eb⟩ := mem_image.mp hc.2
    exact ⟨a,ha,(raw_inj (ea.trans eb.symm)).symm ▸ hb⟩
  simpa only [card_image_of_injective _ hi, card_attach] using bound hn h

#print axioms transport
end Research825
