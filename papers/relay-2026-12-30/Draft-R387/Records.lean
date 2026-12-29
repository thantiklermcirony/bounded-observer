import Mathlib

namespace Records387
variable {α : Type*} [PartialOrder α]

def Allowed (s : Set α) (b : α) : Prop := ∀ x, x < b → x ∈ s

def Withheld (a : α) (s : Set α) : Set α := {x | x ∈ s ∧ ¬ a ≤ x}

theorem prefix_step {a b : α} {s : Set α} (ready : Allowed s b) :
    b ≠ a ∧ Allowed (Withheld a s) b ↔ ¬ a ≤ b := by
  constructor
  · rintro ⟨hne,h⟩ hab
    have ha := h a (lt_of_le_of_ne hab (Ne.symm hne))
    exact ha.2 le_rfl
  · intro hn
    refine ⟨fun he => hn (le_of_eq he.symm), fun x hx => ⟨ready x hx, ?_⟩⟩
    intro hax
    exact hn (hax.trans hx.le)

noncomputable def advance (s : Set α) (a b : α) : Set α := by
  classical
  exact if b ≠ a ∧ Allowed s b then insert b s else s

theorem one_more {a b : α} {s : Set α} (ready : Allowed s b) :
    advance (Withheld a s) a b = Withheld a (insert b s) := by
  classical
  unfold advance
  split
  · next h =>
      have hn := (prefix_step (a := a) ready).mp h
      ext x
      simp only [Set.mem_insert_iff,Withheld,Set.mem_ofPred_eq]
      by_cases hx : x = b
      · simp [hx,hn]
      · simp [hx]
  · next h =>
      have ha := not_not.mp (mt (prefix_step (a := a) ready).mpr h)
      ext x
      simp only [Withheld,Set.mem_ofPred_eq,Set.mem_insert_iff]
      by_cases hx : x = b
      · simp [hx,ha]
      · simp [hx]

def InOrder (s : Set α) : List α → Prop
  | [] => True
  | b :: l => Allowed s b ∧ InOrder (insert b s) l

theorem scan {a : α} (l : List α) (s : Set α) (hl : InOrder s l) :
    l.foldl (fun r b => advance r a b) (Withheld a s) =
      Withheld a (l.foldl (fun r b => insert b r) s) := by
  induction l generalizing s with
  | nil => rfl
  | cons b l ih =>
    rw [InOrder] at hl
    simp only [List.foldl_cons,one_more hl.1]
    exact ih (insert b s) hl.2

theorem learn {a b : α} (l : List α) (hl : InOrder ∅ l)
    (all : l.foldl (fun r b => insert b r) (∅ : Set α) = Set.univ) :
    b ∉ l.foldl (fun r v => advance r a v) ∅ ↔ a ≤ b := by
  have h := scan (a := a) l ∅ hl
  have he : Withheld a ∅ = ∅ := by ext; simp [Withheld]
  rw [he,all] at h
  rw [h]
  simp [Withheld]

theorem blank {V : Type*} (u : Equiv.Perm V) (e : V) (t : V → V) :
    u.symm (t (u e)) = e ↔ t (u e) = u e := by
  exact u.symm_apply_eq

/-- Every downset of the implication relation is present. -/
theorem recover_family {ι : Type*} [Finite ι] (F : Set (Set ι))
    (bottom : ∅ ∈ F) (top : Set.univ ∈ F)
    (un : ∀ s ∈ F, ∀ t ∈ F, s ∪ t ∈ F)
    (inter : ∀ s ∈ F, ∀ t ∈ F, s ∩ t ∈ F)
    (r : Set ι) :
    r ∈ F ↔ ∀ y ∈ r, ∀ x, (∀ s ∈ F, y ∈ s → x ∈ s) → x ∈ r := by
  classical
  constructor
  · exact fun h y hy x hx => hx r h hy
  intro down
  have principal (y : ι) : {x | ∀ s ∈ F, y ∈ s → x ∈ s} ∈ F := by
    suffices hp : ∀ T : Set (Set ι), T ⊆ F → {x | ∀ s ∈ T, y ∈ s → x ∈ s} ∈ F from
      hp F (Set.Subset.refl F)
    intro T
    induction T, Set.toFinite T using Set.Finite.induction_on with
    | empty => intro; simpa using top
    | @insert s T _ _ ih =>
      intro sub
      have ht := ih (Set.Subset.trans (Set.subset_insert s T) sub)
      by_cases hy : y ∈ s
      · have hs := sub (Set.mem_insert s T)
        convert inter s hs _ ht using 1
        ext; simp [hy]
      · simpa [hy] using ht
  let p := fun y : ι => {x | ∀ s ∈ F, y ∈ s → x ∈ s}
  have formed (T : Set ι) : {x | ∃ y ∈ T, x ∈ p y} ∈ F := by
    induction T, Set.toFinite T using Set.Finite.induction_on with
    | empty => simpa using bottom
    | @insert y T _ _ ih =>
      convert un _ (principal y) _ ih using 1
      ext; simp [p]
  have hr : {x | ∃ y ∈ r, x ∈ p y} = r := by
    ext x
    constructor
    · rintro ⟨y,hy,hx⟩
      exact down y hy x hx
    · exact fun hx => ⟨x,hx,fun _ _ h => h⟩
  rw [← hr]; exact formed r

end Records387
#print axioms Records387.prefix_step
#print axioms Records387.one_more
#print axioms Records387.scan
#print axioms Records387.learn
#print axioms Records387.blank
#print axioms Records387.recover_family
