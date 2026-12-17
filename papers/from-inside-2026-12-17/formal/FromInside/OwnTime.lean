import FromInside.NoTick

/-!
# How far and how long

There is no place here and no shared tick, only who meets whom and what came before what. Each record counts its own meetings. That is all that is needed to say how far, and it decides what own time can be.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise

namespace InsideKernel.OwnTime

open MyLine Almost Meetings Larger OneMore NoTick

/-! ## Moments -/

section Moments

variable {J L : Type*}

open Classical in
/-- How many of these meetings are my own. -/
noncomputable def own (who : L → Two J) (a : J) (o : List L) : ℕ := o.countP fun l => decide (Met {a} (who l))

theorem own_append (who : L → Two J) (a : J) (o o' : List L) : own who a (o ++ o') = own who a o + own who a o' := List.countP_append

theorem own_nil (who : L → Two J) (a : J) : own who a [] = 0 := rfl

open Classical in
theorem own_cons (who : L → Two J) (a : J) (l : L) (o : List L) : own who a (l :: o) = own who a o + if Met {a} (who l) then 1 else 0 := by
  rw [own, List.countP_cons]; congr 1; simp

/-- Whoever meets nobody stays by themselves. -/
theorem alone_so_far {who : L → Two J} {a : J} {o : List L} (h : own who a o = 0) : after who {a} o = {a} := by
  refine aside_stays fun l hl => ?_
  have := List.countP_eq_zero.mp h l hl
  simp only [decide_eq_true_eq] at this
  exact ⟨fun e => this (Or.inl e), fun e => this (Or.inr e)⟩

/-- Whoever has heard of somebody else has met somebody. -/
theorem heard_by_meeting {who : L → Two J} {a b : J} {o : List L} (h : b ∈ after who {a} o) (ab : a ≠ b) : 1 ≤ own who a o ∧ 1 ≤ own who b o := by
  constructor
  · by_contra n
    rw [alone_so_far (by omega)] at h
    exact ab h.symm
  · by_contra n
    have z : own who b o = 0 := by omega
    have : b ∈ ({a} : Set J) := aside_out (fun l hl => by
      have := List.countP_eq_zero.mp z l hl
      simp only [decide_eq_true_eq] at this
      exact ⟨fun e => this (Or.inl e), fun e => this (Or.inr e)⟩) h
    exact ab this.symm

/-- **Something leads from my moment to yours.** I have had `i` meetings, then comes a stretch of the web in which something leads from me to you, and by the end of it you have had `j`. -/
def Leads (who : L → Two J) (o : List L) (a : J) (i : ℕ) (b : J) (j : ℕ) : Prop := ∃ p m q, o = p ++ (m ++ q) ∧ own who a p = i ∧ own who b (p ++ m) = j ∧ b ∈ after who {a} m

/-- Two such stretches can be told one after the other. -/
theorem one_after_the_other {who : L → Two J} {o : List L} {a b c : J} {i j k : ℕ} (h : Leads who o a i b j) (h' : Leads who o b j c k) :
    ∃ p m m' q, o = p ++ (m ++ (m' ++ q)) ∧ own who a p = i ∧ own who b (p ++ m) = j ∧ own who c (p ++ (m ++ m')) = k ∧ b ∈ after who {a} m ∧ c ∈ after who {b} m' := by
  obtain ⟨p, m, q, e, hi, hj, hb⟩ := h
  obtain ⟨p', m', q', e', hj', hk, hc⟩ := h'
  have e2 : (p ++ m) ++ q = p' ++ (m' ++ q') := by rw [List.append_assoc, ← e, e']
  rcases List.append_eq_append_iff.mp e2 with ⟨r, h1, h2⟩ | ⟨r, h1, h2⟩
  · have r0 : own who b r = 0 := by rw [h1, own_append] at hj'; omega
    refine ⟨p, m ++ r, m', q', by rw [e, h2]; simp only [List.append_assoc], hi, ?_, ?_, ?_, hc⟩
    · rw [← List.append_assoc, ← h1]; exact hj'
    · rw [← hk, h1]; simp only [List.append_assoc]
    · rw [after_append]; exact sub_after who _ r hb
  · have r0 : own who b r = 0 := by rw [h1, own_append] at hj; omega
    rcases List.append_eq_append_iff.mp h2 with ⟨r2, h3, h4⟩ | ⟨r2, h3, h4⟩
    · have m0 : own who b m' = 0 := by rw [h3, own_append] at r0; omega
      have cb : c = b := by rw [alone_so_far m0] at hc; exact hc
      subst cb
      refine ⟨p, m, [], q, by rw [e, List.nil_append], hi, hj, ?_, hb, rfl⟩
      rw [List.append_nil, hj, ← hk, own_append, hj', m0, add_zero]
    · refine ⟨p, m, r2, q', by rw [e, h4], hi, hj, ?_, hb, ?_⟩
      · rw [← hk, h3, ← List.append_assoc, h1]; simp only [List.append_assoc]
      · rw [h3, after_append, alone_so_far r0] at hc; exact hc

/-- What leads to you, and from you to them, leads to them. -/
theorem leads_on_to {who : L → Two J} {o : List L} {a b c : J} {i j k : ℕ} (h : Leads who o a i b j) (h' : Leads who o b j c k) : Leads who o a i c k := by
  obtain ⟨p, m, m', q, e, hi, -, hk, hb, hc⟩ := one_after_the_other h h'
  exact ⟨p, m ++ m', q, by rw [e]; simp only [List.append_assoc], hi, hk, by rw [after_append]; exact after_mono who (Set.singleton_subset_iff.mpr hb) m' hc⟩

/-- There is a place in the list for each of my moments. -/
theorem my_moment (who : L → Two J) (a : J) (o : List L) {i : ℕ} (h : i ≤ own who a o) : ∃ p q, o = p ++ q ∧ own who a p = i := by
  classical
  induction o generalizing i with
  | nil => exact ⟨[], [], rfl, (Nat.le_zero.mp h).symm⟩
  | cons l o ih =>
    cases i with
    | zero => exact ⟨[], l :: o, rfl, rfl⟩
    | succ i =>
      rw [own_cons] at h
      by_cases m : Met {a} (who l)
      · obtain ⟨p, q, e, hp⟩ := ih (i := i) (by rw [ite_eq_left m] at h; omega)
        exact ⟨l :: p, q, by rw [e]; rfl, by rw [own_cons, ite_eq_left m, hp]⟩
      · obtain ⟨p, q, e, hp⟩ := ih (i := i + 1) (by rw [ite_eq_right m] at h; omega)
        exact ⟨l :: p, q, by rw [e]; rfl, by rw [own_cons, ite_eq_right m, hp]⟩

/-- **On my own line, before and after is my own count.** -/
theorem on_my_line {who : L → Two J} {o : List L} {a : J} {i j : ℕ} : Leads who o a i a j ↔ i ≤ j ∧ j ≤ own who a o := by
  constructor
  · rintro ⟨p, m, q, e, hi, hj, -⟩
    rw [own_append] at hj
    rw [e, own_append, own_append]
    omega
  · rintro ⟨ij, hj⟩
    obtain ⟨r, q, e, hr⟩ := my_moment who a o hj
    obtain ⟨p, m, e', hp⟩ := my_moment who a r (ij.trans hr.ge)
    exact ⟨p, m, q, by rw [e, e', List.append_assoc], hp, by rw [← e', hr], sub_after who _ m rfl⟩

theorem not_past_the_end {who : L → Two J} {o : List L} {a b : J} {i j : ℕ} (h : Leads who o a i b j) : i ≤ own who a o ∧ j ≤ own who b o := by
  obtain ⟨p, m, q, e, hi, hj, -⟩ := h
  constructor
  · rw [e, own_append]; omega
  · rw [e, ← List.append_assoc, own_append]; omega

/-- **Before and after never go round.** If something leads from me to you and back, I have not become younger, and if you are not me, I have met others at least twice. -/
theorem an_echo_takes_time {who : L → Two J} {o : List L} {a b : J} {i j k : ℕ} (h : Leads who o a i b j) (h' : Leads who o b j a k) : i ≤ k ∧ (a ≠ b → i + 2 ≤ k) := by
  obtain ⟨p, m, m', q, -, hi, -, hk, hb, hc⟩ := one_after_the_other h h'
  rw [own_append, own_append] at hk
  refine ⟨by omega, fun ab => ?_⟩
  have h1 := (heard_by_meeting hb ab).1
  have h2 := (heard_by_meeting hc ab.symm).2
  omega

/-! ## How far -/

/-- The last moment of mine that your moment can have heard of. -/
noncomputable def sent (who : L → Two J) (o : List L) (a b : J) (j : ℕ) : ℕ := sSup {i | Leads who o a i b j}

/-- The first moment of mine that can have heard of your moment. -/
noncomputable def heard (who : L → Two J) (o : List L) (a b : J) (j : ℕ) : ℕ := sInf {k | Leads who o b j a k}

/-- **How far your moment is from me:** how many meetings I have between the last look that can reach you and the first that can tell me of you. -/
noncomputable def echo (who : L → Two J) (o : List L) (a b : J) (j : ℕ) : ℕ := heard who o a b j - sent who o a b j

theorem last_sent {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ i, Leads who o a i b j) : Leads who o a (sent who o a b j) b j :=
  Nat.sSup_mem (s := {i | Leads who o a i b j}) h ⟨own who a o, fun _ hi => (not_past_the_end hi).1⟩

theorem first_heard {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ k, Leads who o b j a k) : Leads who o b j a (heard who o a b j) :=
  Nat.sInf_mem (s := {k | Leads who o b j a k}) h

theorem sent_is {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ i, Leads who o a i b j) (i : ℕ) : Leads who o a i b j ↔ i ≤ sent who o a b j := by
  have bd : BddAbove {i | Leads who o a i b j} := ⟨own who a o, fun i hi => (not_past_the_end hi).1⟩
  have top := last_sent h
  exact ⟨fun hi => le_csSup bd hi, fun hi => leads_on_to (on_my_line.mpr ⟨hi, (not_past_the_end top).1⟩) top⟩

theorem heard_is {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ k, Leads who o b j a k) {k : ℕ} (hk : k ≤ own who a o) : Leads who o b j a k ↔ heard who o a b j ≤ k :=
  ⟨fun hi => Nat.sInf_le hi, fun hi => leads_on_to (first_heard h) (on_my_line.mpr ⟨hi, hk⟩)⟩

/-- **Two numbers tell me where you are.** Your moment lies between two looks of mine exactly if I looked first no later than I could still reach it, and last no sooner than I could hear of it. -/
theorem two_numbers {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ i, Leads who o a i b j) (h' : ∃ k, Leads who o b j a k) {i k : ℕ} (hk : k ≤ own who a o) :
    (Leads who o a i b j ∧ Leads who o b j a k) ↔ i ≤ sent who o a b j ∧ heard who o a b j ≤ k := and_congr (sent_is h i) (heard_is h' hk)

/-- **I am where the echo takes no time.** Everybody else is at least two meetings away, there and back. -/
theorem here_is_where_no_echo_is {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (h : ∃ i, Leads who o a i b j) (h' : ∃ k, Leads who o b j a k) : echo who o a b j = 0 ↔ a = b := by
  have e := an_echo_takes_time ((sent_is h _).mpr le_rfl) (first_heard h')
  constructor
  · intro z
    by_contra ab
    have := e.2 ab
    unfold echo at z; omega
  · rintro rfl
    have hj : j ≤ own who a o := (not_past_the_end h.choose_spec).2
    have me : Leads who o a j a j := on_my_line.mpr ⟨le_rfl, hj⟩
    have h1 := (sent_is h j).mp me
    have h2 := (heard_is h' hj).mp me
    unfold echo; omega

/-- **A way round is never quicker.** Whatever goes to you by way of somebody else does not reach you before the first news does. -/
theorem a_way_round_is_never_quicker {who : L → Two J} {o : List L} {a b c : J} {i : ℕ} (h : ∃ j, Leads who o a i b j) (h' : ∃ k, Leads who o b (heard who o b a i) c k) : heard who o c a i ≤ heard who o c b (heard who o b a i) :=
  Nat.sInf_le (leads_on_to (first_heard h) (first_heard h'))

end Moments

/-! ## All of it can be read from inside -/

section Read

variable {J L κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

/-- After this stretch of the web, what was asked at `a` before it disturbs what is asked at `b` now. -/
def Disturbed (who : L → Two J) (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) (m : List L) (a b : J) : Prop :=
  ∃ x y : Matrix κ κ ℂ, run who m u (site a x) * site b y ≠ site b y * run who m u (site a x)

/-- My moment disturbs yours. -/
def Felt (who : L → Two J) (o : List L) (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) (a : J) (i : ℕ) (b : J) (j : ℕ) : Prop :=
  ∃ p m q, o = p ++ (m ++ q) ∧ own who a p = i ∧ own who b (p ++ m) = j ∧ Disturbed who u m a b

theorem all_at_once {X ι : Type*} [TopologicalSpace X] (F : Finset ι) {P : ι → Set X} (h : ∀ i ∈ F, IsOpen (P i) ∧ Dense (P i)) : IsOpen (⋂ i ∈ F, P i) ∧ Dense (⋂ i ∈ F, P i) := by
  classical
  induction F using Finset.induction_on with
  | empty => simp
  | insert a F _ ih =>
    have h1 := h a (Finset.mem_insert_self a F)
    have h2 := ih fun i hi => h i (Finset.mem_insert_of_mem hi)
    rw [Finset.set_biInter_insert]
    exact ⟨h1.1.inter h2.1, h1.2.inter_of_isOpen_left h2.2 h1.1⟩

/-- **Everybody can find it all out.** For almost everything that may happen at the meetings, my moment disturbs yours exactly if something leads from mine to yours, and that for all moments of everybody at once. So how far you are, and what came before what, can be read from inside, with nothing but questions and one's own count. -/
theorem all_of_it_is_felt [Fintype L] [DecidableEq L] [Nontrivial κ] (who : L → Two J) {o : List L} (once : o.Nodup) :
    ∃ U : Set (L → unitary (Matrix (κ × κ) (κ × κ) ℂ)), IsOpen U ∧ Dense U ∧ ∀ u ∈ U, ∀ a i b j, Felt who o u a i b j ↔ Leads who o a i b j := by
  let P : List L × J × J → Set (L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) := fun c => {u | c.2.2 ∈ after who {c.2.1} c.1 → Disturbed who u c.1 c.2.1 c.2.2}
  have h : ∀ c ∈ o.sublists.toFinset ×ˢ (Finset.univ : Finset (J × J)), IsOpen (P c) ∧ Dense (P c) := fun c hc => by
    have sub : c.1.Sublist o := List.mem_sublists.mp (List.mem_toFinset.mp (Finset.mem_product.mp hc).1)
    by_cases hb : c.2.2 ∈ after who {c.2.1} c.1
    · have := (before_is_felt (κ := κ) who (once.sublist sub) c.2.1 c.2.2).2 hb
      have e : P c = {u | ∃ m m' : Matrix κ κ ℂ, run who c.1 u (site c.2.1 m) * site c.2.2 m' ≠ site c.2.2 m' * run who c.1 u (site c.2.1 m)} := Set.ext fun u => ⟨fun h => h hb, fun h _ => h⟩
      rw [e]; exact this
    · have e : P c = Set.univ := Set.eq_univ_of_forall fun u h => absurd h hb
      rw [e]; exact ⟨isOpen_univ, dense_univ⟩
  obtain ⟨op, de⟩ := all_at_once _ h
  refine ⟨_, op, de, fun u hu a i b j => ⟨?_, ?_⟩⟩
  · rintro ⟨p, m, q, e, hi, hj, x, y, hxy⟩
    refine ⟨p, m, q, e, hi, hj, ?_⟩
    by_contra n
    have sub : m.Sublist o := by rw [e]; exact (List.sublist_append_left m q).trans (List.sublist_append_right p _)
    exact hxy ((before_is_felt (κ := κ) who (once.sublist sub) a b).1 n u x y)
  · rintro ⟨p, m, q, e, hi, hj, hb⟩
    have sub : m.Sublist o := by rw [e]; exact (List.sublist_append_left m q).trans (List.sublist_append_right p _)
    exact ⟨p, m, q, e, hi, hj, Set.mem_iInter₂.mp hu (m, a, b) (Finset.mem_product.mpr ⟨List.mem_toFinset.mpr (List.mem_sublists.mpr sub), Finset.mem_univ _⟩) hb⟩

/-- A question about one record more is a little table of questions about the others. -/
theorem one_record_more [Nonempty κ] {P : Set J} {b : J} (hb : b ∉ P) : Module.finrank ℂ (On (κ := κ) (insert b P)) = Fintype.card κ ^ 2 * Module.finrank ℂ (On (κ := κ) P) := by
  let f : On (κ := κ) (insert b P) →ₗ[ℂ] (κ × κ → On (κ := κ) P) :=
    { toFun := fun x c => ⟨OneMore.seen b c.1 c.2 x.1, seen_on (S := insert b P) (T := P) (fun j hj jb => hj.resolve_left jb) c.1 c.2 x.2⟩
      map_add' := fun x y => funext fun c => Subtype.ext (map_add (OneMore.seen b c.1 c.2) x.1 y.1)
      map_smul' := fun r x => funext fun c => Subtype.ext (map_smul (OneMore.seen b c.1 c.2) r x.1) }
  have inj : Function.Injective f := fun x y h => Subtype.ext (by
    rw [put_together b x.1, put_together b y.1]
    exact Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => by rw [show OneMore.seen b p q x.1 = OneMore.seen b p q y.1 from congrArg Subtype.val (congrFun h (p, q))])
  have sur : Function.Surjective f := fun y => by
    let z : Matrix (J → κ) (J → κ) ℂ := ∑ p, ∑ q, (y (p, q)).1 * site b (single p q 1)
    have hz : z ∈ On (κ := κ) (insert b P) := sum_mem fun p _ => sum_mem fun q _ => mul_mem (on_mono (Set.subset_insert b P) (y (p, q)).2) (site_on (Set.mem_insert b P) _)
    refine ⟨⟨z, hz⟩, funext fun c => Subtype.ext ?_⟩
    change OneMore.seen b c.1 c.2 z = (y c).1
    have one : ∀ p q, OneMore.seen b c.1 c.2 ((y (p, q)).1 * site b (single p q 1)) = if p = c.1 ∧ q = c.2 then (y (p, q)).1 else 0 := fun p q => by
      rw [seen_is]
      have e : ∀ d, site b (single d c.1 1) * ((y (p, q)).1 * site b (single p q 1)) * site b (single c.2 d 1) = (y (p, q)).1 * if p = c.1 ∧ q = c.2 then site b (single d d 1) else 0 := fun d => by
        rw [← mul_assoc, ← on_apart hb (y (p, q)).2, mul_assoc _ (site b _) (site b _), site_single, mul_assoc]
        by_cases h1 : p = c.1
        · by_cases h2 : q = c.2 <;> simp [h1, h2, site_single]
        · have h1' : c.1 ≠ p := fun e => h1 e.symm
          by_cases h2 : q = c.2 <;> simp [h1, h1', h2, site_single]
      rw [Finset.sum_congr rfl fun d _ => e d, ← Finset.mul_sum]
      split_ifs
      · rw [← site_sum, all_single, site_one, mul_one]
      · simp
    change OneMore.seen b c.1 c.2 (∑ p, ∑ q, (y (p, q)).1 * site b (single p q 1)) = _
    simp only [map_sum, one]
    rw [Finset.sum_eq_single c.1 (fun p _ hp => by simp [hp]) (by simp), Finset.sum_eq_single c.2 (fun q _ hq => by simp [hq]) (by simp)]
    simp
  have : Module.Finite ℂ (On (κ := κ) P) := Module.Finite.of_injective (On (κ := κ) P).subtype.toAlgHom.toLinearMap Subtype.val_injective
  rw [(LinearEquiv.ofBijective f ⟨inj, sur⟩).finrank_eq, Module.finrank_pi_fintype, Finset.sum_const, Finset.card_univ, Fintype.card_prod, smul_eq_mul, sq]

/-- **How much there is to ask tells how many there are.** Each record more makes it as many times larger. -/
theorem how_many_there_are [Nonempty κ] (P : Finset J) : Module.finrank ℂ (On (κ := κ) (P : Set J)) = Fintype.card κ ^ (2 * P.card) := by
  induction P using Finset.induction_on with
  | empty =>
    rw [Finset.card_empty, mul_zero, pow_zero]
    refine finrank_eq_one (⟨1, one_mem _⟩ : On (κ := κ) ((∅ : Finset J) : Set J)) (fun h => one_ne_zero (congrArg Subtype.val h)) fun w => ?_
    obtain ⟨c, hc⟩ := plain_of_nobody Finset.coe_empty w.2
    exact ⟨c, Subtype.ext hc.symm⟩
  | insert b P hb ih =>
    rw [Finset.coe_insert, one_record_more (fun h => hb (Finset.mem_coe.mp h)), ih, Finset.card_insert_of_notMem hb, ← pow_add]
    congr 1; ring

/-- **My two looks count them.** For almost everything that may happen at the meetings, the size of what my two looks can be made into tells how many records meet between them. Whoever waits longer can so find out how fast that number grows, and that is how many ways across there are. -/
theorem two_looks_count_them [Fintype L] [DecidableEq L] [Nonempty κ] (who : L → Two J) {o : List L} (once : o.Nodup) {s t : J} (ht : t ∈ after who {s} o) :
    ∃ U : Set (L → unitary (Matrix (κ × κ) (κ × κ) ℂ)), IsOpen U ∧ Dense U ∧ ∀ u ∈ U, Module.finrank ℂ (Asked (Looks who o s t u)) = Fintype.card κ ^ (2 * (after who {s} (lying who {t} {s} o)).ncard) := by
  have main := (what_lies_between (κ := κ) who once ht).2
  refine ⟨_, main.1, main.2, fun u hu => ?_⟩
  have fin := Set.toFinite (after who {s} (lying who {t} {s} o))
  let S := On (κ := κ) (after who {s} (lying who {t} {s} o))
  let f := run (κ := κ) who (late who {t} {s} o) u
  let g : S →ₗ[ℂ] S.map f := { toFun := fun x => ⟨f x.1, x.1, x.2, rfl⟩, map_add' := fun x y => Subtype.ext (map_add f x.1 y.1), map_smul' := fun c x => Subtype.ext (map_smul f c x.1) }
  have inj : Function.Injective g := fun x y h => Subtype.ext (by
    have h' : f x.1 = f y.1 := congrArg Subtype.val h
    rw [← run_back (who := who) (u := u) (o := late who {t} {s} o) x.1, ← run_back (who := who) (u := u) (o := late who {t} {s} o) y.1]
    exact congrArg _ h')
  have sur : Function.Surjective g := fun ⟨_, x, hx, e⟩ => ⟨⟨x, hx⟩, Subtype.ext e⟩
  have e1 : Module.finrank ℂ (Asked (Looks who o s t u)) = Module.finrank ℂ (S.map f) := by rw [show Asked (Looks who o s t u) = S.map f from hu]
  have e2 := how_many_there_are (κ := κ) fin.toFinset
  rw [fin.coe_toFinset] at e2
  rw [e1, ← (LinearEquiv.ofBijective g ⟨inj, sur⟩).finrank_eq, Set.ncard_eq_toFinset_card _ fin]
  exact e2

end Read

/-! ## A shared tick leaves no twins -/

section Twins

variable {J L : Type*}

/-- A tick that all share: each meeting has a number, and it goes up by one from each meeting of mine to my next, and the same for everybody. -/
def Tick (who : L → Two J) (o : List L) (T : L → ℤ) : Prop :=
  ∀ a p l m l' q, o = p ++ l :: (m ++ l' :: q) → Met {a} (who l) → Met {a} (who l') → own who a m = 0 → T l' = T l + 1

theorem first_meeting {who : L → Two J} {a : J} {m : List L} (h : own who a m ≠ 0) : ∃ m1 k m2, m = m1 ++ k :: m2 ∧ own who a m1 = 0 ∧ Met {a} (who k) := by
  induction m with
  | nil => exact absurd rfl h
  | cons l m ih =>
    by_cases hl : Met {a} (who l)
    · exact ⟨[], l, m, rfl, rfl, hl⟩
    · rw [own_cons, ite_eq_right hl, add_zero] at h
      obtain ⟨m1, k, m2, e, h1, h2⟩ := ih h
      exact ⟨l :: m1, k, m2, by rw [e]; rfl, by rw [own_cons, ite_eq_right hl, h1], h2⟩

/-- With a shared tick, what I count is what the wall clock shows. -/
theorem i_count_what_the_wall_shows {who : L → Two J} {o : List L} {T : L → ℤ} (h : Tick who o T) {a : J} (n : ℕ) : ∀ p l m l' q, own who a m = n → o = p ++ l :: (m ++ l' :: q) → Met {a} (who l) → Met {a} (who l') → T l' = T l + n + 1 := by
  induction n with
  | zero => intro p l m l' q hm e hl hl'; rw [h a p l m l' q e hl hl' hm]; simp
  | succ n ih =>
    intro p l m l' q hm e hl hl'
    obtain ⟨m1, k, m2, e1, h1, hk⟩ := first_meeting (who := who) (a := a) (m := m) (by omega)
    have h2 : own who a m2 = n := by rw [e1, own_append, own_cons, ite_eq_left hk] at hm; omega
    have s1 := h a p l m1 k (m2 ++ l' :: q) (by rw [e, e1]; simp) hl hk h1
    have s2 := ih (p ++ l :: m1) k m2 l' q h2 (by rw [e, e1]; simp) hk hl'
    rw [s2, s1]; push_cast; ring

/-- **With a tick that all share, nobody comes home younger.** Two who part and meet again have counted the same. -/
theorem a_tick_leaves_no_twins {who : L → Two J} {o : List L} {T : L → ℤ} (h : Tick who o T) {a b : J} {p m q : List L} {l l' : L} (e : o = p ++ l :: (m ++ l' :: q)) (al : Met {a} (who l)) (bl : Met {b} (who l)) (al' : Met {a} (who l')) (bl' : Met {b} (who l')) : own who a m = own who b m := by
  have h1 := i_count_what_the_wall_shows h _ p l m l' q rfl e al al'
  have h2 := i_count_what_the_wall_shows h _ p l m l' q rfl e bl bl'
  omega

/-- **So if one of them has counted more, there is no tick that all share.** -/
theorem twins_tell_there_is_no_tick {who : L → Two J} {o : List L} {a b : J} {p m q : List L} {l l' : L} (e : o = p ++ l :: (m ++ l' :: q)) (al : Met {a} (who l)) (bl : Met {b} (who l)) (al' : Met {a} (who l')) (bl' : Met {b} (who l')) (differ : own who a m ≠ own who b m) : ¬ ∃ T, Tick who o T :=
  fun ⟨_, h⟩ => differ (a_tick_leaves_no_twins h e al bl al' bl')

/-- A web with three records and as many meetings as you like between the parting and the coming home. The one who went has met `n` times, and the one who stayed never. -/
def goingAway (n : ℕ) : Fin (n + 2) → Two (Fin 3) := fun l => if l = 0 ∨ l = Fin.last (n + 1) then ⟨(0, 1), by decide⟩ else ⟨(0, 2), by decide⟩

theorem one_may_come_home_younger (n : ℕ) (hn : n ≠ 0) : ¬ ∃ T, Tick (goingAway n) (List.ofFn id) T := by
  let m : List (Fin (n + 2)) := List.ofFn fun i : Fin n => i.castSucc.succ
  have first : goingAway n 0 = ⟨(0, 1), by decide⟩ := by simp [goingAway]
  have last : goingAway n (Fin.last (n + 1)) = ⟨(0, 1), by decide⟩ := by simp [goingAway]
  have mid : ∀ l ∈ m, goingAway n l = ⟨(0, 2), by decide⟩ := fun l hl => by
    obtain ⟨i, rfl⟩ := (List.mem_ofFn' _ _).mp hl
    have h1 : i.castSucc.succ ≠ 0 := Fin.succ_ne_zero _
    have h2 : i.castSucc.succ ≠ Fin.last (n + 1) := fun h => by
      have := congrArg Fin.val h
      simp at this
      omega
    simp only [goingAway, h1, h2, or_self, ite_false]
  have e : (List.ofFn id : List (Fin (n + 2))) = [] ++ 0 :: (m ++ Fin.last (n + 1) :: []) := by
    rw [List.ofFn_succ, List.ofFn_succ_last, List.nil_append]; rfl
  refine twins_tell_there_is_no_tick (a := 0) (b := 1) e (by rw [first]; exact Or.inl rfl) (by rw [first]; exact Or.inr rfl) (by rw [last]; exact Or.inl rfl) (by rw [last]; exact Or.inr rfl) ?_
  have h0 : own (goingAway n) 0 m = n := by
    rw [own, List.countP_eq_length.mpr fun l hl => by rw [mid l hl]; simp [Met], List.length_ofFn]
  have h1 : own (goingAway n) 1 m = 0 := by
    rw [own, List.countP_eq_zero]
    intro l hl
    rw [mid l hl]
    simp [Met]
  rw [h0, h1]; exact hn

end Twins

/-! ## What own time must be -/

section Root

/-- **You see me as I see you.** You and I part and go steadily. What I send when I count `s` reaches you when you count `f s`, and what you send when you count `s` reaches me when I count `f s`. It is one rule for both. And nothing in our parting sets a scale. -/
structure Alike (f : ℝ → ℝ) : Prop where
  pos : ∀ s, 0 < s → 0 < f s
  scale : ∀ c s, 0 < c → 0 < s → f (c * s) = c * f s

theorem Alike.one_factor {f : ℝ → ℝ} (h : Alike f) {s : ℝ} (hs : 0 < s) : f s = s * f 1 := by simpa using h.scale s 1 hs one_pos

/-- **Own time is the root of the two looks.** I send at `s` by my count, and hear back at `r`. Then you counted the root of `s` times `r` when my look reached you. -/
theorem Alike.own_time_is_the_root {f : ℝ → ℝ} (h : Alike f) {s : ℝ} (hs : 0 < s) : f s = √(s * f (f s)) := by
  have e : s * f (f s) = f s ^ 2 := by rw [h.one_factor (h.pos s hs), h.one_factor hs]; ring
  rw [e, Real.sqrt_sq (h.pos s hs).le]

/-- **Only one count is fair to both.** Let you count `c` times as fast. Then my looks reach you at `c * f s`, and yours reach me at `f (s / c)`. That is one rule for both only if `c` is one. -/
theorem Alike.only_one_count_is_fair {f : ℝ → ℝ} (h : Alike f) {c : ℝ} (hc : 0 < c) : (∀ s, 0 < s → c * f s = f (s / c)) ↔ c = 1 := by
  constructor
  · intro e
    have e1 := e 1 one_pos
    rw [h.one_factor (div_pos one_pos hc)] at e1
    have k := h.pos 1 one_pos
    have : (c * c) * f 1 = 1 * f 1 := by
      calc (c * c) * f 1 = c * (c * f 1) := by ring
        _ = 1 * f 1 := by rw [e1]; field_simp
    have := mul_right_cancel₀ k.ne' this
    nlinarith
  · rintro rfl s _; rw [one_mul, div_one]

/-- **Everybody finds the same.** Somebody between us passes on my looks and yours. What I sent at `s` they have at `f s`, and what they hear at `x` I hear at `f x`. Their two looks at you are other numbers than mine, and the product is the same. -/
theorem Alike.everybody_finds_the_same {f : ℝ → ℝ} (h : Alike f) {s x : ℝ} (hs : 0 < s) (hx : 0 < x) : f s * x = s * f x := by rw [h.one_factor hs, h.one_factor hx]; ring

/-- **Whoever went and came back is younger.** Go away steadily until my look from `s` reaches you, and come back the same way. You come home when I count `s` and `f (f s)` together, and you have counted twice `f s`. That is never more, and the same only if you never left. -/
theorem Alike.whoever_went_is_younger {f : ℝ → ℝ} (h : Alike f) {s : ℝ} (hs : 0 < s) (later : s ≤ f (f s)) : 2 * f s ≤ s + f (f s) ∧ (2 * f s = s + f (f s) ↔ s = f (f s)) := by
  have w := moving_clocks_go_slow (t := (s + f (f s)) / 2) (r := (f (f s) - s) / 2) (by rw [abs_of_nonneg (by linarith)]; linarith)
  rw [show (s + f (f s)) / 2 + (f (f s) - s) / 2 = f (f s) by ring, show (s + f (f s)) / 2 - (f (f s) - s) / 2 = s by ring, mul_comm (f (f s)) s, ← h.own_time_is_the_root hs] at w
  exact ⟨by linarith [w.1], ⟨fun e => by have := w.2.mp (by linarith); linarith, fun e => by have := w.2.mpr (by linarith); linarith⟩⟩

/-- **In a web.** Let two numbers of mine say where your moment is: the last look that it can have heard of, and the first that can tell me of it. If we see each other alike, then your own count at that moment is the root of their product. -/
theorem Alike.in_a_web {J L : Type*} {f : ℝ → ℝ} (h : Alike f) {who : L → Two J} {o : List L} {a b : J} {j : ℕ} (s0 : 0 < sent who o a b j) (out : f (sent who o a b j) = j) (back : f j = heard who o a b j) : (j : ℝ) = √(sent who o a b j * heard who o a b j) := by
  rw [← back, ← out]; exact h.own_time_is_the_root (Nat.cast_pos.mpr s0)

/-- **The root of the two looks is what is shared with the rest.** A step takes `t` and goes as far as `r`. So its moment is sent at `t - r` and heard at `t + r`. Let a whole of two smallest records, `ψ`, be such that the one side can tell this step of it. Then the count that is fair to both is the size of what the two sides share. -/
theorem Alike.own_time_is_what_is_shared {f : ℝ → ℝ} (h : Alike f) {t x y z r : ℝ} (hr : r ^ 2 = x ^ 2 + y ^ 2 + z ^ 2) (slow : r < t) (back : f (f (t - r)) = t + r) {ψ : Matrix (Fin 2) (Fin 2) ℂ} (hψ : ψ * ψᴴ = event t x y z) : f (t - r) = ‖ψ.det‖ := by
  have e : (t - r) * (t + r) = ‖ψ.det‖ ^ 2 := by rw [(own_time_is_shared hψ).1]; linear_combination -hr
  rw [h.own_time_is_the_root (sub_pos.mpr slow), back, e, Real.sqrt_sq (norm_nonneg _)]

end Root

end InsideKernel.OwnTime