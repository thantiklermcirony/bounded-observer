import Mathlib

/-!
R370. A yes or no answer on a fixed-size set is a constraint on a point.
Three locally consistent answers at a time force a single common point
as soon as at least one set receives a yes and 2r ≤ d.
-/

namespace Patterns370
open Finset

variable {α : Type*}

def Answers (b : Finset α → Prop) (r : ℕ) (x : α) : Prop :=
  ∀ A : Finset α, A.card = r → (x ∈ A ↔ b A)

def Pairs (b : Finset α → Prop) (r : ℕ) : Prop :=
  ∀ A B : Finset α, A.card = r → B.card = r →
    ∃ x : α, (x ∈ A ↔ b A) ∧ (x ∈ B ↔ b B)

def Triples (b : Finset α → Prop) (r : ℕ) : Prop :=
  ∀ A B C : Finset α, A.card = r → B.card = r → C.card = r →
    ∃ x : α, (x ∈ A ↔ b A) ∧ (x ∈ B ↔ b B) ∧ (x ∈ C ↔ b C)

variable [Fintype α] [DecidableEq α] {S : Finset α} {b : Finset α → Prop} {r : ℕ}

theorem copy_exists (room : 2*S.card ≤ Fintype.card α) :
    Nonempty (S ↪ ↥(Sᶜ : Finset α)) := by
  apply Function.Embedding.nonempty_of_card_le
  rw [Fintype.card_coe,Fintype.card_coe,card_compl]
  omega

variable (e : S ↪ ↥(Sᶜ : Finset α))

/-- Replace every point omitted from D by its assigned outside copy. -/
def pick (D : Finset S) (i : S) : α := if i ∈ D then i.val else (e i).val

def liftSet (D : Finset S) : Finset α := univ.image (pick e D)

theorem pick_inside (D : Finset S) (i : S) : pick e D i ∈ S ↔ i ∈ D := by
  have ho : (e i).val ∉ S := mem_compl.mp (e i).property
  by_cases h : i ∈ D
  · simp [pick,h,i.property]
  · simp [pick,h,ho]

theorem pick_injective (D : Finset S) : Function.Injective (pick e D) := by
  intro i j hij
  have iffmem : i ∈ D ↔ j ∈ D := by rw [← pick_inside e,← pick_inside e,hij]
  by_cases hi : i ∈ D
  · rw [pick, pick, ite_eq_left hi, ite_eq_left (iffmem.mp hi)] at hij
    exact Subtype.ext hij
  · rw [pick, pick, ite_eq_right hi, ite_eq_right (mt iffmem.mpr hi)] at hij
    exact e.injective (Subtype.ext hij)

theorem lift_size (D : Finset S) : (liftSet e D).card = S.card := by
  rw [liftSet,card_image_of_injective _ (pick_injective e D),card_univ,Fintype.card_coe]

theorem full_lift : liftSet e univ = S := by
  ext x
  constructor
  · intro hx
    obtain ⟨i,_,rfl⟩ := mem_image.mp hx
    exact (pick_inside e univ i).mpr (mem_univ _)
  · intro hx
    exact mem_image.mpr ⟨⟨x,hx⟩,mem_univ _,by simp [pick]⟩

theorem inside_lift {x : α} (hx : x ∈ S) (D : Finset S) :
    x ∈ liftSet e D ↔ (⟨x,hx⟩ : S) ∈ D := by
  constructor
  · intro h
    obtain ⟨i,_,he⟩ := mem_image.mp h
    have hi := (pick_inside e D i).mp (he.symm ▸ hx)
    rw [pick,ite_eq_left hi] at he
    exact (show i = ⟨x,hx⟩ from Subtype.ext he) ▸ hi
  · intro hi
    exact mem_image.mpr ⟨⟨x,hx⟩,mem_univ _,by rw [pick,ite_eq_left hi]⟩

/-- The lift of an insertion lies in the union of the two smaller lifts.
This avoids having to assign values to arbitrary small sets. -/
theorem lift_cover (i : S) (D : Finset S) :
    liftSet e (insert i D) ⊆ liftSet e {i} ∪ liftSet e D := by
  intro x hx
  obtain ⟨j,_,rfl⟩ := mem_image.mp hx
  by_cases h : j = i
  · subst j
    exact mem_union.mpr (Or.inl (mem_image.mpr ⟨i,mem_univ _,by simp [pick]⟩))
  · exact mem_union.mpr (Or.inr (mem_image.mpr ⟨j,mem_univ _,by simp [pick,h]⟩))

/-- Three-set consistency is used only at the cover step and to pin
arbitrary queries to the final singleton intersection. -/
theorem find_singleton (hS : S.card = r) (yes : b S) (tr : Triples b r) :
    ∃ i : S, b (liftSet e {i}) := by
  have size (D : Finset S) : (liftSet e D).card = r := (lift_size e D).trans hS
  suffices sub : ∀ D : Finset S, b (liftSet e D) → ∃ i : S, b (liftSet e {i}) by
    apply sub univ
    rwa [full_lift]
  intro D
  induction D using Finset.induction_on with
  | empty =>
    intro h
    obtain ⟨x,hx,he,_⟩ := tr S (liftSet e ∅) S hS (size _) hS
    have hn := (inside_lift e (hx.mpr yes) ∅).mp (he.mpr h)
    exact False.elim (notMem_empty _ hn)
  | @insert i D _ ih =>
    intro h
    obtain ⟨x,hx,ha,hb⟩ := tr _ _ _ (size (insert i D)) (size {i}) (size D)
    rcases mem_union.mp (lift_cover e i D (hx.mpr h)) with hi | hd
    · exact ⟨i,ha.mp hi⟩
    · exact ih (hb.mp hd)

/-- Any other point would disagree on S or the selected singleton lift. -/
theorem determination (room : 2*r ≤ Fintype.card α)
    (one : ∃ S : Finset α, S.card = r ∧ b S) (tr : Triples b r) :
    ∃! x : α, Answers b r x := by
  obtain ⟨T,hT,yes⟩ := one
  obtain ⟨e'⟩ := copy_exists (S := T) (by rwa [hT])
  obtain ⟨i,hi⟩ := find_singleton e' hT yes tr
  have size := (lift_size e' {i}).trans hT
  have pin : ∀ x : α, x ∈ T → x ∈ liftSet e' {i} → x = i.val := by
    intro x hx h
    have he := mem_singleton.mp ((inside_lift e' hx {i}).mp h)
    exact congrArg Subtype.val he
  refine ⟨i.val,?_,?_⟩
  · intro A hA
    obtain ⟨x,hx,he,ha⟩ := tr T _ A hT size hA
    rwa [pin x (hx.mpr yes) (he.mpr hi)] at ha
  · intro x hx
    exact pin x ((hx T hT).mpr yes) ((hx _ size).mpr hi)

omit [Fintype α] [DecidableEq α] in
/-- The boundary case r = 1 needs only pairs. -/
theorem singleton_pairs (one : ∃ S : Finset α, S.card = 1 ∧ b S) (pa : Pairs b 1) :
    ∃! x : α, Answers b 1 x := by
  obtain ⟨T,hT,yes⟩ := one
  obtain ⟨i,rfl⟩ := card_eq_one.mp hT
  refine ⟨i,?_,?_⟩
  · intro A hA
    obtain ⟨x,hx,ha⟩ := pa {i} A hT hA
    rwa [mem_singleton.mp (hx.mpr yes)] at ha
  · intro x hx
    exact mem_singleton.mp ((hx _ hT).mpr yes)

def majority (x y z : α) (A : Finset α) : Prop :=
  (x ∈ A ∧ y ∈ A) ∨ (x ∈ A ∧ z ∈ A) ∨ (y ∈ A ∧ z ∈ A)

omit [Fintype α] [DecidableEq α] in
theorem majority_pairs (x y z : α) (n : ℕ) : Pairs (majority x y z) n := by
  intro A B _ _
  let agrees := fun t : α => (t ∈ A ↔ majority x y z A) ∧ (t ∈ B ↔ majority x y z B)
  have h : agrees x ∨ agrees y ∨ agrees z := by
    unfold agrees majority
    grind
  rcases h with h | h | h
  · exact ⟨x,h⟩
  · exact ⟨y,h⟩
  · exact ⟨z,h⟩

/-- For every r at least two in the stated range there is an assignment
with a yes and consistent pairs, yet no common point. -/
theorem pairs_insufficient (hr : 2 ≤ r) (room : 2*r ≤ Fintype.card α) :
    ∃ v : Finset α → Prop, (∃ T : Finset α, T.card = r ∧ v T) ∧
      Pairs v r ∧ ¬ ∃ x : α, Answers v r x := by
  obtain ⟨T,_,hT⟩ := exists_subset_card_eq (s := (univ : Finset α)) (n := r)
    (by rw [card_univ]; omega)
  obtain ⟨i,j,hij⟩ : ∃ i j : T, i ≠ j := Fintype.one_lt_card_iff.mp
    (by rw [Fintype.card_coe,hT]; omega)
  obtain ⟨e₁⟩ := copy_exists (S := T) (by rwa [hT])
  let e₂ := (Equiv.swap i j).toEmbedding.trans e₁
  let k := (e₁ j).val
  let v := majority i.val j.val k
  have yes : v T := Or.inl ⟨i.property,j.property⟩
  refine ⟨v,⟨T,hT,yes⟩,majority_pairs _ _ _ _,?_⟩
  have ha : v (liftSet e₁ {i}) := by
    refine Or.inr (Or.inl ⟨(inside_lift e₁ i.property {i}).mpr (mem_singleton_self i),?_⟩)
    exact mem_image.mpr ⟨j,mem_univ _,by simp [pick,hij.symm,k]⟩
  have hb : v (liftSet e₂ {j}) := by
    refine Or.inr (Or.inr ⟨(inside_lift e₂ j.property {j}).mpr (mem_singleton_self j),?_⟩)
    exact mem_image.mpr ⟨i,mem_univ _,by simp [pick,hij,k,e₂]⟩
  rintro ⟨x,hx⟩
  have ht := (hx T hT).mpr yes
  have hi := mem_singleton.mp ((inside_lift e₁ ht {i}).mp
    ((hx _ ((lift_size e₁ {i}).trans hT)).mpr ha))
  have hj := mem_singleton.mp ((inside_lift e₂ ht {j}).mp
    ((hx _ ((lift_size e₂ {j}).trans hT)).mpr hb))
  exact hij (hi.symm.trans hj)

omit [DecidableEq α] in
/-- Two different singletons can each receive yes in isolation. -/
theorem single_insufficient (room : 2 ≤ Fintype.card α) :
    ∃ v : Finset α → Prop, (∃ T : Finset α, T.card = 1 ∧ v T) ∧
      (∀ A : Finset α, A.card = 1 → ∃ x : α, x ∈ A ↔ v A) ∧
      ¬ ∃ x : α, Answers v 1 x := by
  obtain ⟨i,j,hij⟩ := Fintype.one_lt_card_iff.mp (show 1 < Fintype.card α by omega)
  refine ⟨fun _ => True,⟨{i},card_singleton _,trivial⟩,?_,?_⟩
  · intro A hA
    obtain ⟨t,rfl⟩ := card_eq_one.mp hA
    exact ⟨t,iff_true_intro (mem_singleton_self t)⟩
  · rintro ⟨x,hx⟩
    have hi := mem_singleton.mp ((hx {i} (card_singleton _)).mpr trivial)
    have hj := mem_singleton.mp ((hx {j} (card_singleton _)).mpr trivial)
    exact hij (hi.symm.trans hj)

#print axioms single_insufficient
#print axioms singleton_pairs
#print axioms majority_pairs
#print axioms pairs_insufficient
#print axioms copy_exists
#print axioms pick_inside
#print axioms pick_injective
#print axioms lift_size
#print axioms full_lift
#print axioms inside_lift
#print axioms lift_cover
#print axioms find_singleton
#print axioms determination

end Patterns370
