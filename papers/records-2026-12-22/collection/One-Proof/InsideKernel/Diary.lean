import InsideKernel.OneLoop

/-!
# A memory that listens to its own loops

A memory is made of parts. Each part is felt at its two ends, the checks `a e` and `b e`.
In every round some parts flip, and a check says whether an odd number of its parts flipped.
Some parts are hurt (the set `B`): in each round any of them may flip. Nobody says which parts are hurt.

What can an observer inside learn who has nothing but the checks, round after round?

* `closed_iff`: a set of checks adds up to nothing in every round exactly when no hurt part crosses its border.
* `half_of_the_rounds`, `diary_misses`: if a hurt part does cross, the set looks odd in exactly half of the
  possible rounds, so a diary of `K` rounds misses it with chance one in `2 ^ K`.
* `diary_is_regions`: an endless diary tells exactly the regions joined up by hurt parts. No more and no less.
* `left_is_a_loop`: two ways to explain the same checks differ by something that closes at every check, a loop.
* `kept_unless_it_goes_round`: that ignorance does no harm if every repair stays inside the regions and no region goes all the
  way round the memory.

The simulation is `patterns/memory.py`.
-/

namespace InsideKernel.Reconstruction

section Diary

open Finset

variable {V E : Type*} [DecidableEq V]

/-- What check `v` says after the parts in `F` flipped: each flipped part is felt at both of its ends. -/
def pattern (a b : E → V) (F : Finset E) (v : V) : ZMod 2 :=
  ∑ e ∈ F, ((if a e = v then 1 else 0) + (if b e = v then 1 else 0))

/-- A set of checks, added up. -/
def look (a b : E → V) (F : Finset E) (S : Finset V) : ZMod 2 := ∑ v ∈ S, pattern a b F v

/-- Two checks belong to one region when a chain of hurt parts joins them. -/
def Joined (a b : E → V) (B : Finset E) : V → V → Prop :=
  Relation.ReflTransGen fun u v => ∃ e ∈ B, (a e = u ∧ b e = v) ∨ (a e = v ∧ b e = u)

/-- Everything an endless diary could ever contain. -/
def told (a b : E → V) (B : Finset E) : Set (V → ZMod 2) := {x | ∃ F ⊆ B, pattern a b F = x}

/-- Only the parts that cross the border count. -/
theorem look_eq (a b : E → V) (F : Finset E) (S : Finset V) :
    look a b F S = ∑ e ∈ F, if (a e ∈ S ↔ b e ∈ S) then 0 else 1 := by
  unfold look pattern
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq]
  by_cases ha : a e ∈ S <;> by_cases hb : b e ∈ S <;> simp [ha, hb]
  exact CharTwo.add_self_eq_zero (1 : ZMod 2)

private theorem sum_symmDiff_two [DecidableEq E] (f : E → ZMod 2) (F G : Finset E) :
    ∑ e ∈ symmDiff F G, f e = ∑ e ∈ F, f e + ∑ e ∈ G, f e := by
  have h1 := Finset.sum_inter_add_sum_sdiff F G f
  have h2 := Finset.sum_inter_add_sum_sdiff G F f
  have h3 := CharTwo.add_self_eq_zero (∑ e ∈ F ∩ G, f e)
  rw [symmDiff_def, Finset.sum_union disjoint_sdiff_sdiff, ← h1, ← h2, Finset.inter_comm G F]
  linear_combination (-1 : ZMod 2) * h3

/-- Doing one round on top of another adds what the checks say. -/
theorem pattern_symmDiff [DecidableEq E] (a b : E → V) (F G : Finset E) :
    pattern a b (symmDiff F G) = pattern a b F + pattern a b G := by
  funext v
  exact sum_symmDiff_two _ F G

theorem look_symmDiff [DecidableEq E] (a b : E → V) (F G : Finset E) (S : Finset V) :
    look a b (symmDiff F G) S = look a b F S + look a b G S := by
  rw [look_eq, look_eq, look_eq, sum_symmDiff_two]

/-- **A closed region is even in every round, and nothing else is.** -/
theorem closed_iff (a b : E → V) (B : Finset E) (S : Finset V) :
    (∀ F ⊆ B, look a b F S = 0) ↔ ∀ u v, Joined a b B u v → (u ∈ S ↔ v ∈ S) := by
  constructor
  · intro h u v huv
    induction huv with
    | refl => exact Iff.rfl
    | @tail x y _ hxy ih =>
      obtain ⟨e, he, hends⟩ := hxy
      have h1 := h {e} (Finset.singleton_subset_iff.mpr he)
      rw [look_eq, Finset.sum_singleton] at h1
      have h2 : a e ∈ S ↔ b e ∈ S := by
        by_contra hne
        rw [ite_eq_right hne] at h1
        exact one_ne_zero h1
      rcases hends with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · exact ih.trans h2
      · exact ih.trans h2.symm
  · intro h F hF
    rw [look_eq]
    refine Finset.sum_eq_zero fun e he => ite_eq_left ?_
    exact h _ _ (Relation.ReflTransGen.single ⟨e, hF he, Or.inl ⟨rfl, rfl⟩⟩)

/-- **If a hurt part crosses the border, the set looks odd in exactly half of the possible rounds.** -/
theorem half_of_the_rounds [DecidableEq E] (a b : E → V) {B : Finset E} {S : Finset V} {e : E} (he : e ∈ B)
    (cross : ¬ (a e ∈ S ↔ b e ∈ S)) :
    2 * (B.powerset.filter fun F => look a b F S = 0).card = 2 ^ B.card := by
  have turn : ∀ F, look a b (symmDiff F {e}) S = look a b F S + 1 := by
    intro F
    rw [look_symmDiff, look_eq a b {e}, Finset.sum_singleton, ite_eq_right cross]
  have stay : ∀ F ⊆ B, symmDiff F {e} ⊆ B := fun F hF =>
    (symmDiff_le_sup : symmDiff F {e} ≤ F ⊔ {e}).trans (Finset.union_subset hF (Finset.singleton_subset_iff.mpr he))
  have two : ∀ x : ZMod 2, x = 1 ↔ ¬ x = 0 := by decide
  have same : (B.powerset.filter fun F => look a b F S = 0).card =
      (B.powerset.filter fun F => ¬ look a b F S = 0).card := by
    refine Finset.card_bij' (fun F _ => symmDiff F {e}) (fun F _ => symmDiff F {e}) ?_ ?_ ?_ ?_
    · intro F hF
      rw [Finset.mem_filter, Finset.mem_powerset] at *
      exact ⟨stay F hF.1, by rw [turn, hF.2, zero_add]; exact one_ne_zero⟩
    · intro F hF
      rw [Finset.mem_filter, Finset.mem_powerset] at *
      refine ⟨stay F hF.1, ?_⟩
      rw [turn, (two _).mpr hF.2]
      exact CharTwo.add_self_eq_zero (1 : ZMod 2)
    · intro F _
      exact symmDiff_symmDiff_cancel_right _ _
    · intro F _
      exact symmDiff_symmDiff_cancel_right _ _
  have all := Finset.card_filter_add_card_filter_not (s := B.powerset) (fun F => look a b F S = 0)
  rw [Finset.card_powerset] at all
  omega

/-- **How long a diary is needed.** Of all diaries of `K` rounds, one in `2 ^ K` misses the hurt part. -/
theorem diary_misses [DecidableEq E] (a b : E → V) {B : Finset E} {S : Finset V} {e : E} (he : e ∈ B)
    (cross : ¬ (a e ∈ S ↔ b e ∈ S)) (K : ℕ) :
    2 ^ K * (Fintype.piFinset fun _ : Fin K => B.powerset.filter fun F => look a b F S = 0).card =
      (Fintype.piFinset fun _ : Fin K => B.powerset).card := by
  rw [Fintype.card_piFinset, Fintype.card_piFinset, Finset.prod_const, Finset.prod_const, Finset.card_univ,
    Fintype.card_fin, ← mul_pow, half_of_the_rounds a b he cross, Finset.card_powerset]

omit [DecidableEq V] in
/-- A chain of hurt parts can be walked both ways. -/
theorem joined_symm (a b : E → V) {B : Finset E} {u v : V} (h : Joined a b B u v) : Joined a b B v u := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hxy ih =>
    obtain ⟨e, he, hends⟩ := hxy
    exact Relation.ReflTransGen.head ⟨e, he, hends.symm⟩ ih

/-- Along a chain of hurt parts the two end checks can be made to speak alone. -/
theorem ends_can_speak [DecidableEq E] (a b : E → V) {B : Finset E} {u v : V} (h : Joined a b B u v) :
    ∃ F ⊆ B, pattern a b F = fun w => (if u = w then 1 else 0) + (if v = w then 1 else 0) := by
  induction h with
  | refl =>
    refine ⟨∅, Finset.empty_subset _, ?_⟩
    funext w
    rw [CharTwo.add_self_eq_zero]
    rfl
  | @tail x y _ hxy ih =>
    obtain ⟨F, hF, hp⟩ := ih
    obtain ⟨e, he, hends⟩ := hxy
    refine ⟨symmDiff F {e}, (symmDiff_le_sup : symmDiff F {e} ≤ F ⊔ {e}).trans
      (Finset.union_subset hF (Finset.singleton_subset_iff.mpr he)), ?_⟩
    rw [pattern_symmDiff, hp]
    funext w
    have one : pattern a b {e} w = (if x = w then 1 else 0) + (if y = w then 1 else 0) := by
      rw [pattern, Finset.sum_singleton]
      rcases hends with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · rfl
      · exact add_comm _ _
    rw [Pi.add_apply, one]
    have h3 := CharTwo.add_self_eq_zero (if x = w then (1 : ZMod 2) else 0)
    linear_combination h3

/-- What the hurt parts of `B` can make the checks say, the hurt parts of `C` can as well, if every region of `B`
lies inside a region of `C`. -/
theorem told_mono [DecidableEq E] (a b : E → V) {B C : Finset E} (h : ∀ u v, Joined a b B u v → Joined a b C u v) :
    told a b B ⊆ told a b C := by
  rintro _ ⟨F, hF, rfl⟩
  induction F using Finset.induction_on with
  | empty => exact ⟨∅, Finset.empty_subset _, rfl⟩
  | @insert e F heF ih =>
    obtain ⟨G, hG, hp⟩ := ih fun x hx => hF (Finset.mem_insert_of_mem hx)
    obtain ⟨H, hH, hq⟩ := ends_can_speak a b
      (h _ _ (Relation.ReflTransGen.single ⟨e, hF (Finset.mem_insert_self _ _), Or.inl ⟨rfl, rfl⟩⟩))
    refine ⟨symmDiff G H, (symmDiff_le_sup : symmDiff G H ≤ G ⊔ H).trans (Finset.union_subset hG hH), ?_⟩
    rw [pattern_symmDiff, hp, hq]
    funext w
    rw [Pi.add_apply, pattern, pattern, Finset.sum_insert heF, add_comm]

/-- **An endless diary tells exactly the regions: no more and no less.** Two ways of being hurt can make the checks
say the same things if and only if they join up the same checks. -/
theorem diary_is_regions [Fintype V] [DecidableEq E] (a b : E → V) (B C : Finset E) :
    told a b B = told a b C ↔ ∀ u v, Joined a b B u v ↔ Joined a b C u v := by
  classical
  have key : ∀ B C : Finset E, told a b B = told a b C → ∀ u v, Joined a b B u v → Joined a b C u v := by
    intro B C h u v huv
    obtain ⟨F, hF, hp⟩ := ends_can_speak a b huv
    have hmem : pattern a b F ∈ told a b C := h ▸ ⟨F, hF, rfl⟩
    obtain ⟨G, hG, hq⟩ := hmem
    have quiet := (closed_iff a b C (Finset.univ.filter fun w => Joined a b C u w)).mpr (by
      intro x y hxy
      rw [Finset.mem_filter, Finset.mem_filter]
      exact ⟨fun hx => ⟨Finset.mem_univ _, hx.2.trans hxy⟩, fun hy => ⟨Finset.mem_univ _, hy.2.trans (joined_symm a b hxy)⟩⟩) G hG
    have hu : u ∈ Finset.univ.filter fun w => Joined a b C u w :=
      Finset.mem_filter.mpr ⟨Finset.mem_univ _, Relation.ReflTransGen.refl⟩
    by_contra hne
    have hv : v ∉ Finset.univ.filter fun w => Joined a b C u w := fun hv => hne (Finset.mem_filter.mp hv).2
    unfold look at quiet
    rw [hq, hp, Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq, ite_eq_left hu, ite_eq_right hv, add_zero] at quiet
    exact one_ne_zero quiet
  refine ⟨fun h u v => ⟨key B C h u v, key C B h.symm u v⟩, fun h => ?_⟩
  exact Set.Subset.antisymm (told_mono a b fun u v => (h u v).mp) (told_mono a b fun u v => (h u v).mpr)

/-- **What is left is a loop.** Two explanations of the same checks differ by something that closes at every check. -/
theorem left_is_a_loop [DecidableEq E] (a b : E → V) {F G : Finset E} (same : pattern a b F = pattern a b G) (v : V) :
    pattern a b (symmDiff F G) v = 0 := by
  rw [pattern_symmDiff, same, Pi.add_apply]
  exact CharTwo.add_self_eq_zero _

/-- **The ignorance that is left does no harm unless a region goes all the way round.** `w e` says whether part `e`
crosses a line drawn once round the memory. If the line can be labelled away inside the regions (`side`), that is, if no
region goes all the way round, then every repair made inside the regions crosses the line as often, odd or even, as the
harm did, so nothing is lost. -/
theorem kept_unless_it_goes_round [Fintype V] (a b : E → V) (w : E → ZMod 2) (side : V → ZMod 2) {inside : Finset E}
    (no_round : ∀ e ∈ inside, w e = side (a e) + side (b e)) {harm repair : Finset E} (hh : harm ⊆ inside)
    (hr : repair ⊆ inside) (same : pattern a b harm = pattern a b repair) :
    ∑ e ∈ harm, w e = ∑ e ∈ repair, w e := by
  have count : ∀ F ⊆ inside, ∑ e ∈ F, w e = ∑ v, side v * pattern a b F v := by
    intro F hF
    unfold pattern
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e he => ?_
    simp_rw [mul_add]
    rw [Finset.sum_add_distrib, no_round e (hF he)]
    simp
  rw [count harm hh, count repair hr, same]

end Diary

end InsideKernel.Reconstruction
