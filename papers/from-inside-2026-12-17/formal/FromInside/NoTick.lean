import FromInside.OneMore

/-!
# No tick and no shape

Nothing is left here but meetings: who meets whom, and for each record what came before what.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise

namespace InsideKernel.NoTick

open MyLine Almost Meetings Larger OneMore

/-! ## Before and after -/

section Order

variable {J L : Type*}

/-- Two different records. -/
abbrev Two (J : Type*) := {p : J × J // p.1 ≠ p.2}

/-- One of the two is in `S`. -/
def Met (S : Set J) (p : Two J) : Prop := p.1.1 ∈ S ∨ p.1.2 ∈ S

/-- If one of the two is in `S`, then both are from now on. -/
def meet (S : Set J) (p : Two J) : Set J := {j | j ∈ S ∨ (Met S p ∧ (j = p.1.1 ∨ j = p.1.2))}

/-- What has come after `S` when the meetings of the list are over. -/
def after (who : L → Two J) (S : Set J) (o : List L) : Set J := o.foldl (fun S l => meet S (who l)) S

/-- What comes before `S`, if the meetings of the list are still to come. -/
def before (who : L → Two J) (o : List L) (S : Set J) : Set J := o.foldr (fun l S => meet S (who l)) S

theorem after_cons (who : L → Two J) (S : Set J) (l : L) (o : List L) : after who S (l :: o) = after who (meet S (who l)) o := rfl
theorem before_cons (who : L → Two J) (S : Set J) (l : L) (o : List L) : before who (l :: o) S = meet (before who o S) (who l) := rfl
theorem after_append (who : L → Two J) (S : Set J) (o o' : List L) : after who S (o ++ o') = after who (after who S o) o' := List.foldl_append
theorem before_append (who : L → Two J) (S : Set J) (o o' : List L) : before who (o ++ o') S = before who o (before who o' S) := List.foldr_append
theorem before_is (who : L → Two J) (S : Set J) (o : List L) : before who o S = after who S o.reverse := by rw [after, before, List.foldl_reverse]

theorem sub_meet (S : Set J) (p : Two J) : S ⊆ meet S p := fun _ h => Or.inl h

theorem met_mono {S T : Set J} (h : S ⊆ T) {p : Two J} (m : Met S p) : Met T p := m.imp (@h _) (@h _)

theorem meet_mono {S T : Set J} (h : S ⊆ T) (p : Two J) : meet S p ⊆ meet T p := fun _ hj => hj.imp (@h _) fun ⟨m, e⟩ => ⟨met_mono h m, e⟩

theorem after_mono (who : L → Two J) {S T : Set J} (h : S ⊆ T) (o : List L) : after who S o ⊆ after who T o := by
  induction o generalizing S T with
  | nil => exact h
  | cons l o ih => exact ih (meet_mono h _)

theorem sub_after (who : L → Two J) (S : Set J) (o : List L) : S ⊆ after who S o := by
  induction o generalizing S with
  | nil => exact subset_rfl
  | cons l o ih => exact (sub_meet S _).trans (ih _)

theorem before_mono (who : L → Two J) {S T : Set J} (h : S ⊆ T) (o : List L) : before who o S ⊆ before who o T := by rw [before_is, before_is]; exact after_mono who h _
theorem sub_before (who : L → Two J) (S : Set J) (o : List L) : S ⊆ before who o S := by rw [before_is]; exact sub_after who S _

/-- Who meets nobody in this list stays out of it. -/
def Aside (who : L → Two J) (o : List L) (U : Set J) : Prop := ∀ l ∈ o, (who l).1.1 ∉ U ∧ (who l).1.2 ∉ U

theorem aside_after {who : L → Two J} {o : List L} {U : Set J} (h : Aside who o U) (S : Set J) : after who (S ∪ U) o ⊆ after who S o ∪ U := by
  induction o generalizing S with
  | nil => exact subset_rfl
  | cons l o ih =>
    refine (after_mono who ?_ o).trans (ih (fun k hk => h k (List.mem_cons_of_mem l hk)) (meet S (who l)))
    have hl := h l List.mem_cons_self
    rintro j ((hj | hj) | ⟨m, e⟩)
    · exact Or.inl (Or.inl hj)
    · exact Or.inr hj
    · exact Or.inl (Or.inr ⟨m.imp (fun x => x.resolve_right hl.1) (fun x => x.resolve_right hl.2), e⟩)

theorem nobody (who : L → Two J) (o : List L) : after who ∅ o = ∅ := by
  induction o with
  | nil => rfl
  | cons l o ih => rw [after_cons, show meet (∅ : Set J) (who l) = ∅ from Set.eq_empty_of_forall_notMem fun j h => h.elim id fun h => h.1.elim id id, ih]

theorem aside_stays {who : L → Two J} {o : List L} {U : Set J} (h : Aside who o U) : after who U o = U := by
  refine Set.Subset.antisymm ?_ (sub_after who U o)
  have := aside_after h ∅
  rwa [Set.empty_union, nobody, Set.empty_union] at this

theorem aside_out {who : L → Two J} {o : List L} {j : J} (h : Aside who o {j}) {S : Set J} (hj : j ∈ after who S o) : j ∈ S := by
  induction o generalizing S with
  | nil => exact hj
  | cons l o ih =>
    have hl := h l List.mem_cons_self
    refine (ih (fun k hk => h k (List.mem_cons_of_mem l hk)) hj).resolve_right fun ⟨_, e⟩ => ?_
    exact e.elim (fun e => hl.1 e.symm) fun e => hl.2 e.symm

theorem aside_reverse {who : L → Two J} {o : List L} {U : Set J} (h : Aside who o U) : Aside who o.reverse U := fun l hl => h l (List.mem_reverse.mp hl)

/-- Whoever comes after several comes after one of them. -/
theorem after_one {who : L → Two J} {o : List L} {S : Set J} {t : J} (h : t ∈ after who S o) : ∃ j ∈ S, t ∈ after who {j} o := by
  induction o generalizing S with
  | nil => exact ⟨t, h, rfl⟩
  | cons l o ih =>
    obtain ⟨k, hk, ht⟩ := ih h
    have up : ∀ j, k ∈ meet {j} (who l) → t ∈ after who {j} (l :: o) := fun j hj => after_mono who (Set.singleton_subset_iff.mpr hj) o ht
    rcases hk with hk | ⟨m | m, e⟩
    · exact ⟨k, hk, up k (Or.inl rfl)⟩
    · exact ⟨_, m, up _ (Or.inr ⟨Or.inl rfl, e⟩)⟩
    · exact ⟨_, m, up _ (Or.inr ⟨Or.inr rfl, e⟩)⟩

/-- **After me is whoever I am before.** -/
theorem after_iff_before {who : L → Two J} {o : List L} {s t : J} : t ∈ after who {s} o ↔ s ∈ before who o {t} := by
  induction o generalizing s with
  | nil => exact eq_comm
  | cons l o ih =>
    rw [before_cons]
    constructor
    · intro h
      obtain ⟨k, hk, ht⟩ := after_one (S := meet {s} (who l)) h
      have hk' := ih.mp ht
      rcases hk with hk | ⟨m, e⟩
      · exact Or.inl (Set.mem_singleton_iff.mp hk ▸ hk')
      · exact Or.inr ⟨e.imp (fun x => by rw [← x]; exact hk') (fun x => by rw [← x]; exact hk'), m.imp (fun e => e.symm) (fun e => e.symm)⟩
    · rintro (h | ⟨m, e⟩)
      · exact after_mono who (sub_meet _ _) o (ih.mpr h)
      · have ms : Met {s} (who l) := e.imp (fun e => e.symm) (fun e => e.symm)
        rcases m with m | m
        · exact after_mono who (Set.singleton_subset_iff.mpr (Or.inr ⟨ms, Or.inl rfl⟩)) o (ih.mpr m)
        · exact after_mono who (Set.singleton_subset_iff.mpr (Or.inr ⟨ms, Or.inr rfl⟩)) o (ih.mpr m)

/-- Every meeting of the list lies after the first look, at `s`, and before the last look, at `t`. -/
structure Between (who : L → Two J) (s t : J) (o : List L) : Prop where
  fore : ∀ o1 l o2, o = o1 ++ l :: o2 → Met (after who {s} o1) (who l)
  back : ∀ o1 l o2, o = o1 ++ l :: o2 → Met (before who o2 {t}) (who l)

/-- The last meeting at which somebody new comes in. -/
theorem last_new (who : L → Two J) (S : Set J) (o : List L) (h : after who S o ≠ S) : ∃ p1 l p2, o = p1 ++ l :: p2 ∧ after who S p1 ≠ after who S (p1 ++ [l]) ∧ after who S (p1 ++ [l]) = after who S o := by
  induction o using List.reverseRecOn with
  | nil => exact absurd rfl h
  | append_singleton q l ih =>
    by_cases e : after who S q = after who S (q ++ [l])
    · obtain ⟨p1, k, p2, h1, h2, h3⟩ := ih (e ▸ h)
      exact ⟨p1, k, p2 ++ [l], by rw [h1]; simp, h2, h3.trans e⟩
    · exact ⟨q, l, [], rfl, e, rfl⟩

/-- The same meetings with the names of the records changed. -/
def named (σ : Equiv.Perm J) (p : Two J) : Two J := ⟨(σ p.1.1, σ p.1.2), fun h => p.2 (σ.injective h)⟩

theorem after_named {who who' : L → Two J} {σ : Equiv.Perm J} (inv : ∀ j, σ (σ j) = j) {o : List L} (h : ∀ k ∈ o, who' k = named σ (who k)) {S S' : Set J} (hS : ∀ j, j ∈ S' ↔ σ j ∈ S) (j : J) : j ∈ after who' S' o ↔ σ j ∈ after who S o := by
  induction o generalizing S S' with
  | nil => exact hS j
  | cons l o ih =>
    refine ih (fun k hk => h k (List.mem_cons_of_mem l hk)) fun j => ?_
    have e : ∀ i, j = σ i ↔ σ j = i := fun i => ⟨fun h => by rw [h, inv], fun h => by rw [← h, inv]⟩
    change j ∈ meet S' (who' l) ↔ σ j ∈ meet S (who l)
    rw [h l List.mem_cons_self]
    change (j ∈ S' ∨ ((σ (who l).1.1 ∈ S' ∨ σ (who l).1.2 ∈ S') ∧ (j = σ (who l).1.1 ∨ j = σ (who l).1.2))) ↔ (σ j ∈ S ∨ ((_ ∈ S ∨ _ ∈ S) ∧ (σ j = _ ∨ σ j = _)))
    rw [hS, hS, hS, inv, inv, e, e]

theorem after_same {who who' : L → Two J} {o : List L} (h : ∀ k ∈ o, who' k = who k) (S : Set J) : after who' S o = after who S o := by
  induction o generalizing S with
  | nil => rfl
  | cons l o ih => rw [after_cons, after_cons, h l List.mem_cons_self, ih fun k hk => h k (List.mem_cons_of_mem l hk)]

theorem before_named {who who' : L → Two J} {σ : Equiv.Perm J} (inv : ∀ j, σ (σ j) = j) {o : List L} (h : ∀ k ∈ o, who' k = named σ (who k)) {S S' : Set J} (hS : ∀ j, j ∈ S' ↔ σ j ∈ S) (j : J) : j ∈ before who' o S' ↔ σ j ∈ before who o S := by
  rw [before_is, before_is]; exact after_named inv (fun k hk => h k (List.mem_reverse.mp hk)) hS j

theorem before_same {who who' : L → Two J} {o : List L} (h : ∀ k ∈ o, who' k = who k) (S : Set J) : before who' o S = before who o S := by
  rw [before_is, before_is]; exact after_same (fun k hk => h k (List.mem_reverse.mp hk)) S

/-- A web in which everything lies between, cut open at the last meeting `l` at which somebody new comes in: there `a`, who was in it, meets the newcomer `b`. -/
structure Last (who : L → Two J) (s t : J) (p1 : List L) (l : L) (p2 : List L) (a b : J) : Prop where
  once : (p1 ++ l :: p2).Nodup
  bt : Between who s t (p1 ++ l :: p2)
  ht : t ∈ after who {s} (p1 ++ l :: p2)
  two : ((who l).1.1 = a ∧ (who l).1.2 = b) ∨ ((who l).1.1 = b ∧ (who l).1.2 = a)
  old : a ∈ after who {s} p1
  new : b ∉ after who {s} p1
  all : ∀ j, j ∈ after who {s} (p1 ++ l :: p2) ↔ j = b ∨ j ∈ after who {s} p1

/-- Every web in which everything lies between can be cut open so. -/
theorem cut_open {who : L → Two J} {s t : J} {o : List L} (once : o.Nodup) (bt : Between who s t o) (ht : t ∈ after who {s} o) (ne : o ≠ []) : ∃ p1 l p2 a b, o = p1 ++ l :: p2 ∧ Last who s t p1 l p2 a b := by
  have grown : after who {s} o ≠ {s} := by
    obtain ⟨l, o', rfl⟩ := List.exists_cons_of_ne_nil ne
    intro e
    have m : Met {s} (who l) := bt.fore [] l o' rfl
    have h1 : (who l).1.1 ∈ after who {s} (l :: o') := sub_after who _ o' (Or.inr ⟨m, Or.inl rfl⟩)
    have h2 : (who l).1.2 ∈ after who {s} (l :: o') := sub_after who _ o' (Or.inr ⟨m, Or.inr rfl⟩)
    rw [e] at h1 h2
    exact (who l).2 (h1.trans h2.symm)
  obtain ⟨p1, l, p2, rfl, h1, h2⟩ := last_new who {s} o grown
  have m := bt.fore p1 l p2 rfl
  have e : after who {s} (p1 ++ [l]) = meet (after who {s} p1) (who l) := by rw [after_append]; rfl
  rw [e] at h1 h2
  have not_both : ¬ ((who l).1.1 ∈ after who {s} p1 ∧ (who l).1.2 ∈ after who {s} p1) := fun ⟨x, y⟩ => h1 (Set.Subset.antisymm (sub_meet _ _) (by
    rintro j (h | ⟨-, e | e⟩)
    · exact h
    · exact e ▸ x
    · exact e ▸ y))
  rcases m with m | m
  · refine ⟨p1, l, p2, _, _, rfl, once, bt, ht, Or.inl ⟨rfl, rfl⟩, m, fun h => not_both ⟨m, h⟩, fun j => ?_⟩
    rw [← h2]
    exact ⟨fun h => h.elim Or.inr fun ⟨_, e⟩ => e.elim (fun e => Or.inr (e ▸ m)) Or.inl, fun h => h.elim (fun e => Or.inr ⟨Or.inl m, Or.inr e⟩) Or.inl⟩
  · refine ⟨p1, l, p2, _, _, rfl, once, bt, ht, Or.inr ⟨rfl, rfl⟩, m, fun h => not_both ⟨h, m⟩, fun j => ?_⟩
    rw [← h2]
    exact ⟨fun h => h.elim Or.inr fun ⟨_, e⟩ => e.elim Or.inl (fun e => Or.inr (e ▸ m)), fun h => h.elim (fun e => Or.inr ⟨Or.inr m, Or.inl e⟩) Or.inl⟩

namespace Last

variable {who : L → Two J} {s t a b : J} {p1 p2 : List L} {l : L}

theorem ab (h : Last who s t p1 l p2 a b) : a ≠ b := fun e => h.new (e ▸ h.old)

theorem met (h : Last who s t p1 l p2 a b) (S : Set J) : Met S (who l) ↔ a ∈ S ∨ b ∈ S := by
  rcases h.two with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [Met, h1, h2]
  exact or_comm

theorem mem_meet (h : Last who s t p1 l p2 a b) (S : Set J) (j : J) : j ∈ meet S (who l) ↔ j ∈ S ∨ ((a ∈ S ∨ b ∈ S) ∧ (j = a ∨ j = b)) := by
  change (j ∈ S ∨ (Met S (who l) ∧ _)) ↔ _
  rw [h.met]
  rcases h.two with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2]
  rw [or_comm (a := j = b)]

theorem not_in (h : Last who s t p1 l p2 a b) : l ∉ p1 ∧ l ∉ p2 ∧ (p1 ++ p2).Nodup ∧ ∀ k ∈ p1, k ∉ p2 := by
  have := h.once
  rw [List.nodup_append] at this
  obtain ⟨n1, n2, n3⟩ := this
  rw [List.nodup_cons] at n2
  refine ⟨fun hl => n3 l hl l List.mem_cons_self rfl, n2.1, List.nodup_append.mpr ⟨n1, n2.2, fun x hx y hy => n3 x hx y (List.mem_cons_of_mem l hy)⟩, fun k hk hk' => n3 k hk k (List.mem_cons_of_mem l hk') rfl⟩

/-- Whoever has been met in the list is in it. -/
theorem in_it (h : Last who s t p1 l p2 a b) {k : L} (hk : k ∈ p1 ++ l :: p2) : (who k).1.1 ∈ after who {s} (p1 ++ l :: p2) ∧ (who k).1.2 ∈ after who {s} (p1 ++ l :: p2) := by
  obtain ⟨q1, q2, e⟩ := List.append_of_mem hk
  have m := h.bt.fore _ _ _ e
  rw [e, after_append, after_cons]
  exact ⟨sub_after who _ q2 (Or.inr ⟨m, Or.inl rfl⟩), sub_after who _ q2 (Or.inr ⟨m, Or.inr rfl⟩)⟩

/-- `b` is new: before, it met nobody. -/
theorem aside1 (h : Last who s t p1 l p2 a b) : Aside who p1 {b} := fun k hk => by
  obtain ⟨q1, q2, e⟩ := List.append_of_mem hk
  have m := h.bt.fore q1 k (q2 ++ l :: p2) (by rw [e]; simp)
  have hb := h.new
  rw [e, after_append, after_cons] at hb
  exact ⟨fun x => hb (sub_after who _ q2 (Or.inr ⟨m, Or.inl (Set.mem_singleton_iff.mp x).symm⟩)), fun x => hb (sub_after who _ q2 (Or.inr ⟨m, Or.inr (Set.mem_singleton_iff.mp x).symm⟩))⟩

/-- If nothing leads from `b` to the last look, then `b` meets nobody any more. -/
theorem aside2 (h : Last who s t p1 l p2 a b) (hb : b ∉ before who p2 {t}) : Aside who p2 {b} := fun k hk => by
  obtain ⟨q1, q2, e⟩ := List.append_of_mem hk
  have m := h.bt.back (p1 ++ l :: q1) k q2 (by rw [e]; simp)
  rw [e, before_append, before_cons] at hb
  exact ⟨fun x => hb (sub_before who _ q1 (Or.inr ⟨m, Or.inl (Set.mem_singleton_iff.mp x).symm⟩)), fun x => hb (sub_before who _ q1 (Or.inr ⟨m, Or.inr (Set.mem_singleton_iff.mp x).symm⟩))⟩

end Last

theorem aside_before {who : L → Two J} {o : List L} {U : Set J} (h : Aside who o U) (S : Set J) : before who o (S ∪ U) ⊆ before who o S ∪ U := by
  rw [before_is, before_is]; exact aside_after (aside_reverse h) S

theorem split {p1 p2 o1 o2 : List L} {k : L} (e : p1 ++ p2 = o1 ++ k :: o2) : (∃ q, p1 = o1 ++ k :: q ∧ o2 = q ++ p2) ∨ ∃ q, o1 = p1 ++ q ∧ p2 = q ++ k :: o2 := by
  rcases List.append_eq_append_iff.mp e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
  · exact Or.inr ⟨q, h1, h2⟩
  · cases q with
    | nil => exact Or.inr ⟨[], by simpa using h1.symm, by simpa using h2.symm⟩
    | cons x q =>
      rw [List.cons_append, List.cons.injEq] at h2
      exact Or.inl ⟨q, by rw [h1, h2.1], h2.2⟩

/-- Where the third look can be: before the meeting `l`, or after it. -/
theorem cut_at {p1 p2 o1 o2 : List L} {l : L} (e : p1 ++ l :: p2 = o1 ++ o2) : (∃ q, p1 = o1 ++ q ∧ o2 = q ++ l :: p2) ∨ ∃ q, o1 = p1 ++ l :: q ∧ p2 = q ++ o2 := by
  rcases split e.symm with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
  · exact Or.inr ⟨q, h1, h2⟩
  · exact Or.inl ⟨q, h1, h2⟩

namespace Last

variable {who : L → Two J} {s t a b : J} {p1 p2 : List L} {l : L}

/-- If from both of them something leads to the last look, the meeting can be left out: all the others still lie between, and nobody is lost. -/
theorem drop (h : Last who s t p1 l p2 a b) (ha : a ∈ before who p2 {t}) (hb : b ∈ before who p2 {t}) : Between who s t (p1 ++ p2) ∧ after who {s} (p1 ++ p2) = after who {s} (p1 ++ l :: p2) := by
  have eB : meet (before who p2 {t}) (who l) = before who p2 {t} := Set.Subset.antisymm (fun j hj => by
    rcases (h.mem_meet _ j).mp hj with hj | ⟨_, rfl | rfl⟩
    exacts [hj, ha, hb]) (sub_meet _ _)
  have bt : Between who s t (p1 ++ p2) := by
    constructor
    · intro o1 k o2 e
      rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · exact h.bt.fore o1 k (q ++ l :: p2) (by rw [h1]; simp)
      · have i := h.in_it (k := k) (by rw [h2]; simp)
        rw [h.all, h.all] at i
        have low : after who {s} p1 ⊆ after who {s} o1 := by rw [h1, after_append]; exact sub_after who _ q
        rcases i with ⟨i1 | i1, i2 | i2⟩
        · exact absurd (i1.trans i2.symm) (who k).2
        · exact Or.inr (low i2)
        · exact Or.inl (low i1)
        · exact Or.inl (low i1)
    · intro o1 k o2 e
      rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · have := h.bt.back o1 k (q ++ l :: p2) (by rw [h1]; simp)
        rw [before_append, before_cons, eB] at this
        rw [h2, before_append]; exact this
      · exact h.bt.back (p1 ++ l :: q) k o2 (by rw [h2]; simp)
  refine ⟨bt, Set.Subset.antisymm ?_ fun j hj => ?_⟩
  · rw [after_append, after_append, after_cons]; exact after_mono who (sub_meet _ _) p2
  · have low : after who {s} p1 ⊆ after who {s} (p1 ++ p2) := by rw [after_append]; exact sub_after who _ p2
    rcases (h.all j).mp hj with rfl | hj
    · by_contra hj'
      have as : Aside who p2 {j} := fun k hk => by
        obtain ⟨q1, q2, e⟩ := List.append_of_mem hk
        have m := bt.fore (p1 ++ q1) k q2 (by rw [e]; simp)
        rw [e, ← List.append_assoc, after_append, after_cons] at hj'
        exact ⟨fun x => hj' (sub_after who _ q2 (Or.inr ⟨m, Or.inl (Set.mem_singleton_iff.mp x).symm⟩)), fun x => hj' (sub_after who _ q2 (Or.inr ⟨m, Or.inr (Set.mem_singleton_iff.mp x).symm⟩))⟩
      rw [before_is] at ha hb
      have jt : j = t := aside_out (aside_reverse as) hb
      rw [← jt, aside_stays (aside_reverse as)] at ha
      exact h.ab ha
    · exact low hj

/-- If nothing leads from the newcomer to the last look, then the rest is a web in which everything lies between, and the newcomer is not in it. -/
theorem leaf (h : Last who s t p1 l p2 a b) (hb : b ∉ before who p2 {t}) : Between who s t (p1 ++ p2) ∧ after who {s} (p1 ++ p2) = after who {s} p1 := by
  have a1 := h.aside1
  have a2 := h.aside2 hb
  have m1 : ∀ S : Set J, meet S (who l) ⊆ (S ∪ {a}) ∪ {b} := fun S j hj => by
    rcases (h.mem_meet S j).mp hj with hj | ⟨_, rfl | rfl⟩
    exacts [Or.inl (Or.inl hj), Or.inl (Or.inr rfl), Or.inr rfl]
  have ha : a ∈ before who p2 {t} := ((h.met _).mp (h.bt.back p1 l p2 rfl)).resolve_right hb
  have mA : meet (after who {s} p1) (who l) ⊆ after who {s} p1 ∪ {b} := (m1 _).trans (Set.union_subset_union_left _ (Set.union_subset subset_rfl (Set.singleton_subset_iff.mpr h.old)))
  have mB : meet (before who p2 {t}) (who l) ⊆ before who p2 {t} ∪ {b} := (m1 _).trans (Set.union_subset_union_left _ (Set.union_subset subset_rfl (Set.singleton_subset_iff.mpr ha)))
  constructor
  · constructor
    · intro o1 k o2 e
      rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · exact h.bt.fore o1 k (q ++ l :: p2) (by rw [h1]; simp)
      · have := h.bt.fore (p1 ++ l :: q) k o2 (by rw [h2]; simp)
        rw [after_append, after_cons] at this
        have as : Aside who q {b} := fun x hx => a2 x (by rw [h2]; simp [hx])
        have := met_mono ((after_mono who mA q).trans (aside_after as _)) this
        have kb := a2 k (by rw [h2]; simp)
        rw [h1, after_append]
        exact this.imp (fun x => x.resolve_right kb.1) fun x => x.resolve_right kb.2
    · intro o1 k o2 e
      rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · have := h.bt.back o1 k (q ++ l :: p2) (by rw [h1]; simp)
        rw [before_append, before_cons] at this
        have as : Aside who q {b} := fun x hx => a1 x (by rw [h1]; simp [hx])
        have := met_mono ((before_mono who mB q).trans (aside_before as _)) this
        have kb := a1 k (by rw [h1]; simp)
        rw [h2, before_append]
        exact this.imp (fun x => x.resolve_right kb.1) fun x => x.resolve_right kb.2
      · exact h.bt.back (p1 ++ l :: q) k o2 (by rw [h2]; simp)
  · refine Set.Subset.antisymm (fun j hj => ?_) (by rw [after_append]; exact sub_after who _ p2)
    have hj' : j ∈ after who {s} (p1 ++ l :: p2) := by
      rw [after_append] at hj; rw [after_append, after_cons]; exact after_mono who (sub_meet _ _) p2 hj
    rcases (h.all j).mp hj' with rfl | hj'
    · rw [after_append] at hj; exact aside_out a2 hj
    · exact hj'

variable [DecidableEq J] [DecidableEq L]

/-- From the list `p` on, the records have changed their names. -/
def _root_.InsideKernel.NoTick.turned (who : L → Two J) (p : List L) (σ : Equiv.Perm J) : L → Two J := fun k => if k ∈ p then named σ (who k) else who k

theorem in_both {M : Set J} (ha : a ∈ M) (hb : b ∈ M) (j : J) : j ∈ M ↔ Equiv.swap a b j ∈ M := by
  by_cases ja : j = a
  · subst ja; simp [ha, hb]
  · by_cases jb : j = b
    · subst jb; simp [ha, hb]
    · rw [Equiv.swap_apply_of_ne_of_ne ja jb]

theorem turned1 (h : Last who s t p1 l p2 a b) (σ : Equiv.Perm J) : ∀ k ∈ p1, turned who p2 σ k = who k := fun k hk => ite_eq_right (h.not_in.2.2.2 k hk)
theorem turnedl (h : Last who s t p1 l p2 a b) (σ : Equiv.Perm J) : turned who p2 σ l = who l := ite_eq_right h.not_in.2.1
omit [DecidableEq J] in
theorem turned2 (σ : Equiv.Perm J) : ∀ k ∈ p2, turned who p2 σ k = named σ (who k) := fun k hk => ite_eq_left hk

omit [DecidableEq L] in
theorem swap_twice (a b j : J) : Equiv.swap a b (Equiv.swap a b j) = j := Equiv.swap_apply_self a b j

theorem flip_after (h : Last who s t p1 l p2 a b) {q : List L} (hq : ∀ k ∈ q, k ∈ p2) (j : J) : j ∈ after (turned who p2 (Equiv.swap a b)) {s} (p1 ++ l :: q) ↔ Equiv.swap a b j ∈ after who {s} (p1 ++ l :: q) := by
  rw [after_append, after_cons, after_append, after_cons, after_same (h.turned1 _), h.turnedl]
  exact after_named (swap_twice a b) (fun k hk => turned2 _ k (hq k hk)) (in_both ((h.mem_meet _ a).mpr (Or.inl h.old)) ((h.mem_meet _ b).mpr (Or.inr ⟨Or.inl h.old, Or.inr rfl⟩))) j

theorem flip_before {q : List L} (hq : ∀ k ∈ q, k ∈ p2) (j : J) : j ∈ before (turned who p2 (Equiv.swap a b)) q {Equiv.swap a b t} ↔ Equiv.swap a b j ∈ before who q {t} :=
  before_named (swap_twice a b) (fun k hk => turned2 _ k (hq k hk)) (fun j => ⟨fun h => by rw [Set.mem_singleton_iff] at h; rw [h, swap_twice]; rfl, fun h => by rw [Set.mem_singleton_iff] at h; rw [← h, swap_twice]; rfl⟩) j

theorem flip_before1 (h : Last who s t p1 l p2 a b) {q : List L} (hq : ∀ k ∈ q, k ∈ p1) : before (turned who p2 (Equiv.swap a b)) (q ++ l :: p2) {Equiv.swap a b t} = before who (q ++ l :: p2) {t} := by
  rw [before_append, before_cons, before_append, before_cons, before_same fun k hk => h.turned1 _ k (hq k hk), h.turnedl]
  congr 1
  ext j
  rw [h.mem_meet, h.mem_meet, flip_before (fun _ => id), flip_before (fun _ => id), flip_before (fun _ => id), Equiv.swap_apply_left, Equiv.swap_apply_right]
  by_cases ja : j = a
  · subst ja; simp; tauto
  · by_cases jb : j = b
    · subst jb; simp; tauto
    · rw [Equiv.swap_apply_of_ne_of_ne ja jb]; simp [ja, jb]

/-- The same web, told as if the two had changed places at their meeting. -/
theorem flip (h : Last who s t p1 l p2 a b) : Last (turned who p2 (Equiv.swap a b)) s (Equiv.swap a b t) p1 l p2 a b := by
  have met2 : ∀ {S S' : Set J} {k}, k ∈ p2 → (∀ j, j ∈ S' ↔ Equiv.swap a b j ∈ S) → Met S (who k) → Met S' (turned who p2 (Equiv.swap a b) k) := fun {S S' k} hk hS m => by
    rw [turned2 _ k hk]
    exact m.imp (fun x => (hS _).mpr (by change Equiv.swap a b (Equiv.swap a b _) ∈ S; rw [swap_twice]; exact x)) (fun x => (hS _).mpr (by change Equiv.swap a b (Equiv.swap a b _) ∈ S; rw [swap_twice]; exact x))
  refine ⟨h.once, ⟨?_, ?_⟩, ?_, by rw [h.turnedl]; exact h.two, by rw [after_same (h.turned1 _)]; exact h.old, by rw [after_same (h.turned1 _)]; exact h.new, fun j => ?_⟩
  · intro o1 k o2 e
    rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
    · rw [after_same fun x hx => h.turned1 _ x (by rw [h1]; simp [hx]), h.turned1 _ k (by rw [h1]; simp)]
      exact h.bt.fore o1 k (q ++ l :: p2) (by rw [h1]; simp)
    · cases q with
      | nil =>
        rw [List.nil_append, List.cons.injEq] at h2
        rw [h1, List.append_nil, ← h2.1, h.turnedl, after_same (h.turned1 _)]
        exact h.bt.fore p1 l p2 rfl
      | cons x q =>
        rw [List.cons_append, List.cons.injEq] at h2
        obtain ⟨rfl, h2⟩ := h2
        rw [h1]
        exact met2 (by rw [h2]; simp) (h.flip_after fun y hy => by rw [h2]; simp [hy]) (h.bt.fore (p1 ++ l :: q) k o2 (by rw [h2]; simp))
  · intro o1 k o2 e
    rcases split e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
    · rw [h.turned1 _ k (by rw [h1]; simp), h2, h.flip_before1 fun x hx => by rw [h1]; simp [hx]]
      exact h.bt.back o1 k (q ++ l :: p2) (by rw [h1]; simp)
    · cases q with
      | nil =>
        rw [List.nil_append, List.cons.injEq] at h2
        rw [← h2.1, ← h2.2, h.turnedl, h.met, flip_before (fun _ => id), flip_before (fun _ => id), Equiv.swap_apply_left, Equiv.swap_apply_right, or_comm, ← h.met]
        exact h.bt.back p1 l p2 rfl
      | cons x q =>
        rw [List.cons_append, List.cons.injEq] at h2
        obtain ⟨rfl, h2⟩ := h2
        exact met2 (by rw [h2]; simp) (flip_before fun y hy => by rw [h2]; simp [hy]) (h.bt.back (p1 ++ l :: q) k o2 (by rw [h2]; simp))
  · rw [h.flip_after fun _ => id, swap_twice]; exact h.ht
  · rw [h.flip_after fun _ => id, after_same (h.turned1 _), h.all]
    by_cases ja : j = a
    · subst ja; simp [h.old]
    · by_cases jb : j = b
      · subst jb; simp [h.old]
      · rw [Equiv.swap_apply_of_ne_of_ne ja jb]

theorem drop_before (h : Last who s t p1 l p2 a b) (ha : a ∈ before who p2 {t}) (hb : b ∈ before who p2 {t}) (q : List L) : before who (q ++ l :: p2) {t} = before who (q ++ p2) {t} := by
  rw [before_append, before_cons, before_append]
  congr 1
  refine Set.Subset.antisymm (fun j hj => ?_) (sub_meet _ _)
  rcases (h.mem_meet _ j).mp hj with hj | ⟨_, rfl | rfl⟩
  exacts [hj, ha, hb]

theorem leaf_before (h : Last who s t p1 l p2 a b) (hb : b ∉ before who p2 {t}) {q : List L} (hq : ∀ k ∈ q, k ∈ p1) : before who (q ++ l :: p2) {t} ⊆ before who (q ++ p2) {t} ∪ {b} := by
  have ha : a ∈ before who p2 {t} := ((h.met _).mp (h.bt.back p1 l p2 rfl)).resolve_right hb
  rw [before_append, before_cons, before_append]
  refine (before_mono who (fun j hj => ?_) q).trans (aside_before (fun x hx => h.aside1 x (hq x hx)) _)
  rcases (h.mem_meet _ j).mp hj with hj | ⟨_, rfl | rfl⟩
  exacts [Or.inl hj, Or.inl ha, Or.inr rfl]

theorem leaf_after (h : Last who s t p1 l p2 a b) (hb : b ∉ before who p2 {t}) {q : List L} (hq : ∀ k ∈ q, k ∈ p2) : after who {s} (p1 ++ l :: q) ⊆ after who {s} (p1 ++ q) ∪ {b} := by
  rw [after_append, after_cons, after_append]
  refine (after_mono who (fun j hj => ?_) q).trans (aside_after (fun x hx => h.aside2 hb x (hq x hx)) _)
  rcases (h.mem_meet _ j).mp hj with hj | ⟨_, rfl | rfl⟩
  exacts [Or.inl hj, Or.inl h.old, Or.inr rfl]

theorem flip_all (h : Last who s t p1 l p2 a b) : after (turned who p2 (Equiv.swap a b)) {s} (p1 ++ l :: p2) = after who {s} (p1 ++ l :: p2) := by
  ext j; rw [h.flip.all, h.all, after_same (h.turned1 _)]

end Last

end Order

/-! ## What happens in a web -/

section Run

variable {J L κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

/-- What happens between these two, told in the whole room. -/
def these (p : Two J) : Matrix (κ × κ) (κ × κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ := meeting p.1.1 p.1.2 p.2

/-- What happens at a meeting of the web. -/
def link (who : L → Two J) (l : L) : Matrix (κ × κ) (κ × κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ := these (who l)

/-- All the meetings of the list, one after another. -/
abbrev run (who : L → Two J) (o : List L) (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (J → κ) (J → κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ := tick (link who) o u

variable {who who' : L → Two J} {u v : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)}

theorem run_nil (x : Matrix (J → κ) (J → κ) ℂ) : run who [] u x = x := rfl
theorem run_cons (l : L) (o : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who (l :: o) u x = run who o u (link who l (u l) * x * link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ))) := rfl
theorem run_append (o o' : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who (o ++ o') u x = run who o' u (run who o u x) := turn_append _ _ _ _ _ _

theorem link_same {l : L} (h : who' l = who l) (y : Matrix (κ × κ) (κ × κ) ℂ) : link who' l y = link who l y := by
  change these (who' l) y = these (who l) y; rw [h]

theorem run_same {o : List L} (h : ∀ k ∈ o, who' k = who k) (g : ∀ k ∈ o, v k = u k) (x : Matrix (J → κ) (J → κ) ℂ) : run who' o v x = run who o u x := by
  induction o generalizing x with
  | nil => exact (run_nil x).trans (run_nil x).symm
  | cons l o ih =>
    have hl := h l List.mem_cons_self
    have gl := g l List.mem_cons_self
    have e := fun x => ih (fun k hk => h k (List.mem_cons_of_mem l hk)) (fun k hk => g k (List.mem_cons_of_mem l hk)) x
    have a : link who' l (v l : Matrix (κ × κ) (κ × κ) ℂ) = link who l (u l : Matrix (κ × κ) (κ × κ) ℂ) := by rw [gl]; exact link_same hl _
    have b : link who' l (star (v l : Matrix (κ × κ) (κ × κ) ℂ)) = link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ)) := by rw [gl]; exact link_same hl _
    refine (run_cons l o x).trans (Eq.trans ?_ (run_cons l o x).symm)
    rw [a, b]; exact e _

/-- A meeting leaves whoever is not at it alone. -/
theorem elsewhere {p : Two J} {b : J} (h1 : p.1.1 ≠ b) (h2 : p.1.2 ≠ b) (y : Matrix (κ × κ) (κ × κ) ℂ) (m : Matrix κ κ ℂ) : site b m * meeting p.1.1 p.1.2 p.2 y = meeting p.1.1 p.1.2 p.2 y * site b m := by
  have out : ∀ i, i ≠ b → ∀ m', site i m' ∈ Hidden (sites (κ := κ) ({b} : Set J)) := fun i hi m' => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g ⟨k, hk, n, e⟩ => by
    rw [Set.mem_singleton_iff] at hk; subst hk
    rw [e, site_star]; exact ⟨site_comm hi.symm _ _, site_comm hi.symm _ _⟩
  exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp (two_records (κ := κ) _ _ p.2 _ (out _ h1) (out _ h2) y) _ ⟨b, rfl, m, rfl⟩).1

theorem run_fixes {o : List L} {b : J} (h : Aside who o {b}) (m : Matrix κ κ ℂ) : run who o u (site b m) = site b m := by
  induction o with
  | nil => rfl
  | cons l o ih =>
    have hl := h l List.mem_cons_self
    have e : link who l (u l) * site b m * link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ)) = site b m := by
      have c : site b m * link who l (u l) = link who l (u l) * site b m := elsewhere hl.1 hl.2 _ m
      rw [← c, mul_assoc, ← map_mul, Unitary.mul_star_self_of_mem (u l).2, map_one, mul_one]
    rw [run_cons, e, ih fun k hk => h k (List.mem_cons_of_mem l hk)]

/-- Meetings of those who are all in `S`, or all not, do not lead out of `S`. -/
theorem run_stays {o : List L} {S : Set J} (h : ∀ k ∈ o, (who k).1.1 ∈ S ↔ (who k).1.2 ∈ S) {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) : run who o u x ∈ On (κ := κ) S := by
  induction o generalizing x with
  | nil => exact hx
  | cons l o ih => exact ih (fun k hk => h k (List.mem_cons_of_mem l hk)) (a_meeting_stays (who l).2 (h l List.mem_cons_self) (u l) hx)

/-! ### Changing the names -/

theorem reroll_is (π : Equiv.Perm J) (x : Matrix (J → κ) (J → κ) ℂ) : reroll π x = roll π * x * star (roll π) := by ext f g; rw [mul_roll, roll_mul]; rfl

theorem reroll_meeting (σ : Equiv.Perm J) (p : Two J) (y : Matrix (κ × κ) (κ × κ) ℂ) : meeting (named σ p).1.1 (named σ p).1.2 (named σ p).2 y = reroll σ (meeting p.1.1 p.1.2 p.2 y) := by
  ext f g
  change (if ∀ l, l ≠ σ p.1.1 → l ≠ σ p.1.2 → f l = g l then y (f (σ p.1.1), f (σ p.1.2)) (g (σ p.1.1), g (σ p.1.2)) else 0) = if ∀ l, l ≠ p.1.1 → l ≠ p.1.2 → f (σ l) = g (σ l) then _ else 0
  refine if_congr ⟨fun h l h1 h2 => h (σ l) (fun e => h1 (σ.injective e)) fun e => h2 (σ.injective e), fun h l h1 h2 => ?_⟩ rfl rfl
  have := h (σ.symm l) (fun e => h1 (by rw [← e, Equiv.apply_symm_apply])) fun e => h2 (by rw [← e, Equiv.apply_symm_apply])
  rwa [Equiv.apply_symm_apply] at this

theorem run_named {σ : Equiv.Perm J} {o : List L} (h : ∀ k ∈ o, who' k = named σ (who k)) (x : Matrix (J → κ) (J → κ) ℂ) : run who' o u (reroll σ x) = reroll σ (run who o u x) := by
  induction o generalizing x with
  | nil => rfl
  | cons l o ih =>
    have e : ∀ y : Matrix (κ × κ) (κ × κ) ℂ, link who' l y = reroll σ (link who l y) := fun y => by change these (who' l) y = _; rw [h l List.mem_cons_self]; exact reroll_meeting σ (who l) y
    rw [run_cons, run_cons, e, e, ← map_mul, ← map_mul, ih fun k hk => h k (List.mem_cons_of_mem l hk)]

theorem reroll_twice (a b : J) (x : Matrix (J → κ) (J → κ) ℂ) : reroll (Equiv.swap a b) (reroll (Equiv.swap a b) x) = x := by
  ext f g
  change x ((f ∘ Equiv.swap a b) ∘ Equiv.swap a b) ((g ∘ Equiv.swap a b) ∘ Equiv.swap a b) = x f g
  congr 1 <;> · funext i; simp

theorem on_reroll {S S' : Set J} (σ : Equiv.Perm J) (h : ∀ j ∈ S, σ j ∈ S') {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) : reroll σ x ∈ On (κ := κ) S' := by
  have : On (κ := κ) S ≤ (On (κ := κ) S').comap (reroll σ) := StarAlgebra.adjoin_le (s := sites S) fun q ⟨i, hi, m, e⟩ => by
    change reroll σ q ∈ On (κ := κ) S'
    rw [e, reroll_site]; exact site_on (h i hi) m
  exact this hx

/-! ### Three looks -/

/-- What is hidden from the first look, at `s`, what is hidden from the last look, at `t`, and something at `c` in between, where the list is cut open: they fit together only if all of them are plain numbers. Only records in `R` are spoken of. -/
def NoChance (who : L → Two J) (R : Set J) (s t : J) (o1 : List L) (c : J) (o2 : List L) (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Prop :=
  ∀ x ∈ On (κ := κ) (R \ {s}), ∀ y ∈ On (κ := κ) (R \ {t}), ∀ m, run who o2 u (run who o1 u x + site c m) + y = 0 → Plain x ∧ Plain m

/-! ### The three ways in which a web grows -/

section Steps

variable [DecidableEq L] {s t a b : J} {p1 p2 : List L} {l : L} {R : Set J}

theorem run_off {q : List L} (h : l ∉ q) (g : unitary (Matrix (κ × κ) (κ × κ) ℂ)) (x : Matrix (J → κ) (J → κ) ℂ) : run who q (Function.update u l g) x = run who q u x := by
  have e : ∀ k ∈ q, Function.update u l g k = u k := fun k hk => Function.update_of_ne (fun e : k = l => h (e ▸ hk)) _ _
  exact run_same (fun _ _ => rfl) e x

theorem run_cut {q1 q2 : List L} (h1 : l ∉ q1) (h2 : l ∉ q2) (g : unitary (Matrix (κ × κ) (κ × κ) ℂ)) (x : Matrix (J → κ) (J → κ) ℂ) :
    run who (q1 ++ l :: q2) (Function.update u l g) x = run who q2 u (link who l g * run who q1 u x * link who l (star (g : Matrix (κ × κ) (κ × κ) ℂ))) := by
  rw [run_append, run_cons, run_off h2, run_off h1, Function.update_self]

/-- A meeting at which nothing happens can be left out. -/
theorem run_drop {q1 q2 : List L} (h1 : l ∉ q1) (h2 : l ∉ q2) (x : Matrix (J → κ) (J → κ) ℂ) : run who (q1 ++ l :: q2) (Function.update u l 1) x = run who (q1 ++ q2) u x := by
  have e : ((1 : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = 1 := rfl
  rw [run_cut h1 h2, e, star_one, map_one, one_mul, mul_one, run_append]

theorem roll_two (h : Last who s t p1 l p2 a b) : roll (κ := κ) (Equiv.swap (who l).1.1 (who l).1.2) = roll (Equiv.swap a b) := by
  rcases h.two with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2]
  rw [Equiv.swap_comm]

/-- To change places at a meeting is to change the names from then on. -/
theorem run_flip (h : Last who s t p1 l p2 a b) {q1 q2 : List L} (h1 : ∀ k ∈ q1, k ∈ p1) (h2 : ∀ k ∈ q2, k ∈ p2) (x : Matrix (J → κ) (J → κ) ℂ) :
    run who (q1 ++ l :: q2) (Function.update u l (Meetings.pass * u l)) x = reroll (Equiv.swap a b) (run (turned who p2 (Equiv.swap a b)) (q1 ++ l :: q2) u x) := by
  have n := h.not_in
  have e1 : run (turned who p2 (Equiv.swap a b)) q1 u x = run who q1 u x := run_same (fun k hk => h.turned1 _ k (h1 k hk)) (fun _ _ => rfl) x
  have e2 : ∀ k ∈ q2, who k = named (Equiv.swap a b) (turned who p2 (Equiv.swap a b) k) := fun k hk => by
    rw [Last.turned2 _ k (h2 k hk)]
    exact Subtype.ext (Prod.ext (Last.swap_twice a b _).symm (Last.swap_twice a b _).symm)
  have p : link who l (Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = roll (κ := κ) (Equiv.swap a b) := (meeting_pass (κ := κ) _ _ (who l).2).trans (roll_two h)
  have c : ((Meetings.pass * u l : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = (Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) * (u l : Matrix (κ × κ) (κ × κ) ℂ) := rfl
  have k1 : link who l (((Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) * (u l : Matrix (κ × κ) (κ × κ) ℂ)) = roll (Equiv.swap a b) * link who l (u l : Matrix (κ × κ) (κ × κ) ℂ) := by rw [map_mul, p]
  have k2 : link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ) * star ((Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) = link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ)) * star (roll (Equiv.swap a b)) := by
    rw [map_mul, map_star (link who l) ((Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ), p]
  rw [run_cut (fun hl => n.1 (h1 l hl)) (fun hl => n.2.1 (h2 l hl)), run_append, run_cons, e1, link_same (h.turnedl _), link_same (h.turnedl _), ← run_named e2, reroll_is, c, star_mul, k1, k2]
  simp only [mul_assoc]

theorem step_drop (h : Last who s t p1 l p2 a b) {o1 o2 q1 q2 : List L} {c : J} (e : (o1 = q1 ∧ ∃ q, p1 = q1 ++ q ∧ o2 = q ++ l :: p2 ∧ q2 = q ++ p2) ∨ (o2 = q2 ∧ ∃ q, p2 = q ++ q2 ∧ o1 = p1 ++ l :: q ∧ q1 = p1 ++ q)) (g : NoChance who R s t q1 c q2 u) : NoChance who R s t o1 c o2 (Function.update u l 1) := by
  have n := h.not_in
  intro x hx y hy m eq
  refine g x hx y hy m ?_
  rw [← eq]
  rcases e with ⟨rfl, q, h1, rfl, rfl⟩ | ⟨rfl, q, h1, rfl, rfl⟩
  · rw [run_drop (fun hl => n.1 (by rw [h1]; simp [hl])) n.2.1, run_off fun hl => n.1 (by rw [h1]; simp [hl])]
  · rw [run_drop n.1 (fun hl => n.2.1 (by rw [h1]; simp [hl])), run_off fun hl => n.2.1 (by rw [h1]; simp [hl])]

/-- What is so for the web with the names changed is so for the web itself. -/
theorem step_flip (h : Last who s t p1 l p2 a b) {o1 o2 : List L} {c : J} (e : p1 ++ l :: p2 = o1 ++ o2) (hc : c ∈ after who {s} o1) (hc' : c ∈ before who o2 {t}) :
    ∃ c', c' ∈ after (turned who p2 (Equiv.swap a b)) {s} o1 ∧ c' ∈ before (turned who p2 (Equiv.swap a b)) o2 {Equiv.swap a b t} ∧ (∀ q, o1 = p1 ++ l :: q → c' = Equiv.swap a b c) ∧
      ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance (turned who p2 (Equiv.swap a b)) (after who {s} (p1 ++ l :: p2)) s (Equiv.swap a b t) o1 c' o2 u → ∃ v : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} (p1 ++ l :: p2)) s t o1 c o2 v := by
  have n := h.not_in
  have inR := Last.in_both ((h.all a).mpr (Or.inr h.old)) ((h.all b).mpr (Or.inl rfl))
  have far : ∀ y ∈ On (κ := κ) (after who {s} (p1 ++ l :: p2) \ {t}), reroll (Equiv.swap a b) y ∈ On (κ := κ) (after who {s} (p1 ++ l :: p2) \ {Equiv.swap a b t}) := fun y hy =>
    on_reroll (S := after who {s} (p1 ++ l :: p2) \ {t}) (S' := after who {s} (p1 ++ l :: p2) \ {Equiv.swap a b t}) _ (fun j hj => ⟨(inR j).mp hj.1, fun e => hj.2 ((Equiv.swap a b).injective e)⟩) hy
  have turn_back : ∀ {E y : Matrix (J → κ) (J → κ) ℂ}, reroll (Equiv.swap a b) E + y = 0 → E + reroll (Equiv.swap a b) y = 0 := fun {E y} eq => by
    have := congrArg (reroll (Equiv.swap a b)) eq
    rwa [map_add, reroll_twice, map_zero] at this
  rcases cut_at e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
  · have i1 : ∀ k ∈ o1, k ∈ p1 := fun k hk => by rw [h1]; simp [hk]
    have i2 : ∀ k ∈ q, k ∈ p1 := fun k hk => by rw [h1]; simp [hk]
    refine ⟨c, ?_, ?_, fun q' h3 => ?_, fun u g => ⟨Function.update u l (Meetings.pass * u l), fun x hx y hy m eq => ?_⟩⟩
    · rw [after_same fun k hk => h.turned1 _ k (i1 k hk)]; exact hc
    · rw [h2, h.flip_before1 i2, ← h2]; exact hc'
    · have := congrArg List.length h1; rw [h3] at this; simp only [List.length_append, List.length_cons] at this; omega
    · refine g x hx _ (far y hy) m (turn_back ?_)
      have s1 : run (turned who p2 (Equiv.swap a b)) o1 u x = run who o1 u x := run_same (fun k hk => h.turned1 _ k (i1 k hk)) (fun _ _ => rfl) x
      rw [← eq, h2, run_flip h i2 fun _ => id, run_off fun hl => n.1 (i1 l hl), s1]
  · have i1 : ∀ k ∈ q, k ∈ p2 := fun k hk => by rw [h2]; simp [hk]
    have i2 : ∀ k ∈ o2, k ∈ p2 := fun k hk => by rw [h2]; simp [hk]
    refine ⟨Equiv.swap a b c, ?_, ?_, fun _ _ => rfl, fun u g => ⟨Function.update u l (Meetings.pass * u l), fun x hx y hy m eq => ?_⟩⟩
    · rw [h1, h.flip_after i1, Last.swap_twice, ← h1]; exact hc
    · rw [Last.flip_before i2, Last.swap_twice]; exact hc'
    · refine g x hx _ (far y hy) m (turn_back ?_)
      have e2 : ∀ k ∈ o2, who k = named (Equiv.swap a b) (turned who p2 (Equiv.swap a b) k) := fun k hk => by
        rw [Last.turned2 _ k (i2 k hk)]
        exact Subtype.ext (Prod.ext (Last.swap_twice a b _).symm (Last.swap_twice a b _).symm)
      have s1 : (site c m : Matrix (J → κ) (J → κ) ℂ) = reroll (Equiv.swap a b) (site (Equiv.swap a b c) m) := by rw [reroll_site, Last.swap_twice]
      rw [← eq, ← run_named e2, map_add, ← s1, run_off fun hl => n.2.1 (i2 l hl), h1, run_flip h (fun _ => id) i1]

theorem site_add (i : J) (m m' : Matrix κ κ ℂ) : (site i (m + m') : Matrix (J → κ) (J → κ) ℂ) = site i m + site i m' := by
  ext f g; simp only [site, of_apply, Matrix.add_apply]; split_ifs <;> simp

/-- A question to the record at `c`, carried on. -/
def carried (T : Matrix (J → κ) (J → κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ) (c : J) : Matrix κ κ ℂ →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ where
  toFun m := T (site c m)
  map_add' m m' := by rw [site_add, map_add]
  map_smul' r m := by rw [site_smul, map_smul]; rfl

/-- The newcomer who meets one in the web, once, and goes. -/
theorem step_leaf [Nonempty κ] (h : Last who s t p1 l p2 a b) (hb : b ∉ before who p2 {t}) {o1 o2 : List L} {c : J} (e : p1 ++ l :: p2 = o1 ++ o2) (cb : c ≠ b) {q1 q2 : List L} (e' : (o1 = q1 ∧ ∃ q, p1 = q1 ++ q ∧ o2 = q ++ l :: p2 ∧ q2 = q ++ p2) ∨ (o2 = q2 ∧ ∃ q, p2 = q ++ q2 ∧ o1 = p1 ++ l :: q ∧ q1 = p1 ++ q))
    (g1 : NoChance who (after who {s} p1) s t q1 c q2 u) (g2 : NoChance who (after who {s} p1) s t p1 a p2 u) : ∃ v, NoChance (κ := κ) who (after who {s} (p1 ++ l :: p2)) s t o1 c o2 v := by
  have n := h.not_in
  have as1 := h.aside1
  have as2 := h.aside2 hb
  have eR : after who {s} (p1 ++ l :: p2) = insert b (after who {s} p1) := Set.ext fun j => h.all j
  have f1 : ∀ m, run who p1 u (site b m) = site b m := run_fixes as1
  have f2 : ∀ m, run who p2 u (site b m) = site b m := run_fixes as2
  have G2 : ∀ x ∈ On (κ := κ) (after who {s} p1 \ {s}), ∀ y ∈ On (κ := κ) (after who {s} p1 \ {t}), ∀ m, run who p2 u (run who p1 u x) + y + run who p2 u (site a m) = 0 → Plain x ∧ Plain m := fun x hx y hy m eq =>
    g2 x hx y hy m (by rw [map_add, ← eq]; abel)
  have law : ∀ (r : ℝ) (x : Matrix (J → κ) (J → κ) ℂ), link who l (half r : unitary (Matrix (κ × κ) (κ × κ) ℂ)) * x * link who l (star ((half r : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) = (rest r * rest r) • (x + (r : ℂ) • (Complex.I • (roll (Equiv.swap a b) * x - x * roll (Equiv.swap a b))) + ((r : ℂ) * r) • (roll (Equiv.swap a b) * x * roll (Equiv.swap a b))) := fun r x => by
    rw [← roll_two h]; exact half_does (who l).2 r x
  rw [eR]
  rcases e' with ⟨rfl, q, h1, rfl, rfl⟩ | ⟨rfl, q, h1, rfl, rfl⟩
  · have fq : ∀ m, run who q u (site b m) = site b m := run_fixes fun k hk => as1 k (by rw [h1]; simp [hk])
    obtain ⟨r, hr⟩ := grows h.ab (R := after who {s} p1) (s := s) (t := t) (run who p1 u) (run who p2 u) f1 f2 (carried (run who q u) c) 0
      (fun p p' m => by
        change OneMore.seen b p p' (run who q u (site c m)) = if p = p' then run who q u (site c m) else 0
        rw [seen_through p p' fq, seen_elsewhere cb]; split_ifs <;> simp)
      (fun p p' m => by simp) ⟨1, by change run who q u (site c 1) = _; rw [site_one, map_one, one_smul]⟩ ⟨0, by simp⟩
      (fun x hx y hy m eq => g1 x hx y hy m (by
        rw [← eq, run_append, map_add (run who q u), h1, run_append, LinearMap.zero_apply, add_zero]; rfl)) G2
    refine ⟨Function.update u l (half r), fun x hx y hy m eq => hr x hx y hy m ?_⟩
    rw [← eq, run_cut (fun hl => n.1 (by rw [h1]; simp [hl])) n.2.1, run_off (fun hl => n.1 (by rw [h1]; simp [hl])), law, map_add (run who q u), h1, run_append, LinearMap.zero_apply, add_zero]; rfl
  · obtain ⟨r, hr⟩ := grows h.ab (R := after who {s} p1) (s := s) (t := t) (run who p1 u) (run who p2 u) f1 f2 0 (carried (run who o2 u) c)
      (fun p p' m => by simp)
      (fun p p' m => by
        have fo : ∀ m, run who o2 u (site b m) = site b m := run_fixes fun k hk => as2 k (by rw [h1]; simp [hk])
        change OneMore.seen b p p' (run who o2 u (site c m)) = if p = p' then run who o2 u (site c m) else 0
        rw [seen_through p p' fo, seen_elsewhere cb]; split_ifs <;> simp) ⟨0, by simp⟩ ⟨1, by change run who o2 u (site c 1) = _; rw [site_one, map_one, one_smul]⟩
      (fun x hx y hy m eq => g1 x hx y hy m (by
        rw [← eq, map_add (run who o2 u), run_append, h1, run_append, LinearMap.zero_apply, add_zero]
        change _ = _ + (y + run who o2 u (site c m)); abel)) G2
    refine ⟨Function.update u l (half r), fun x hx y hy m eq => hr x hx y hy m ?_⟩
    have hq : l ∉ q := fun hl => n.2.1 (by rw [h1]; simp [hl])
    have ho : l ∉ o2 := fun hl => n.2.1 (by rw [h1]; simp [hl])
    rw [← eq, run_cut n.1 hq, run_off ho, law, map_add (run who o2 u), LinearMap.zero_apply, add_zero, h1, run_append]
    change _ + (y + run who o2 u (site c m)) = _; abel

end Steps

/-! ### Almost every web -/

section Numbers

variable {n m P : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m] [Fintype L]

/-- If some number that runs smoothly from web to web is not zero in one web, then it is so in almost every web. -/
theorem numbers {g : P → Sides m L → ℂ} (smooth : ∀ p, Differentiable ℂ (g p)) :
    IsOpen {u : L → unitary (Matrix m m ℂ) | ∃ p, g p (sides u) ≠ 0} ∧ ∀ w : L → unitary (Matrix m m ℂ), (∃ p, g p (sides w) ≠ 0) → Dense {u : L → unitary (Matrix m m ℂ) | ∃ p, g p (sides u) ≠ 0} := by
  constructor
  · refine isOpen_iff_mem_nhds.mpr fun u ⟨p, hp⟩ => ?_
    have c : Continuous fun u : L → unitary (Matrix m m ℂ) => sides u := by
      refine Continuous.prodMk (continuous_pi fun l => ?_) (continuous_pi fun l => ?_)
      · exact continuous_subtypeVal.comp (continuous_apply l)
      · exact continuous_star.comp (continuous_subtypeVal.comp (continuous_apply l))
    filter_upwards [((smooth p).continuous.comp c).continuousAt.eventually_ne hp] with v hv
    exact ⟨p, hv⟩
  · rintro w ⟨p, hp⟩ v
    choose H road using fun l => a_road (star (w l) * v l)
    let Q : ℂ → Sides m L := fun s => (fun l => (w l : Matrix m m ℂ) * NormedSpace.exp (s • (Complex.I • (H l : Matrix m m ℂ))), fun l => NormedSpace.exp (s • (-(Complex.I • (H l : Matrix m m ℂ)))) * star (w l : Matrix m m ℂ))
    let U : ℝ → L → unitary (Matrix m m ℂ) := fun s l => w l * selfAdjoint.expUnitary (s • H l)
    have QU : ∀ s : ℝ, Q s = sides (U s) := fun s => by
      have a : ∀ l, Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ) = (s : ℂ) • (Complex.I • (H l : Matrix m m ℂ)) := fun l => by
        rw [selfAdjoint.val_smul, smul_comm (s : ℂ) Complex.I]; congr 1
      have b : ∀ l, star ((s : ℂ) • (Complex.I • (H l : Matrix m m ℂ))) = (s : ℂ) • (-(Complex.I • (H l : Matrix m m ℂ))) := fun l => by
        rw [star_smul, star_smul, selfAdjoint.mem_iff.mp (H l).2]; simp
      refine Prod.ext (funext fun l => ?_) (funext fun l => ?_)
      · change _ = (w l : Matrix m m ℂ) * NormedSpace.exp (Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ))
        rw [a]
      · change _ = star ((w l : Matrix m m ℂ) * NormedSpace.exp (Complex.I • ((s • H l : selfAdjoint (Matrix m m ℂ)) : Matrix m m ℂ)))
        rw [a, star_mul, NormedSpace.star_exp, b]
    have dQ : Differentiable ℂ Q := by
      have e : ∀ x : Matrix m m ℂ, Differentiable ℂ fun s : ℂ => NormedSpace.exp (s • x) := fun x s => (hasDerivAt_exp_smul_const x s).differentiableAt
      exact (differentiable_pi.mpr fun l => (e _).const_mul _).prodMk (differentiable_pi.mpr fun l => (e _).mul_const _)
    have dg : Differentiable ℂ fun s => g p (Q s) := (smooth p).comp dQ
    have g0 : g p (Q 0) ≠ 0 := by
      have : Q 0 = sides w := by
        refine Prod.ext (funext fun l => ?_) (funext fun l => ?_)
        · change (w l : Matrix m m ℂ) * NormedSpace.exp ((0 : ℂ) • _) = _; rw [zero_smul, NormedSpace.exp_zero, mul_one]; rfl
        · change NormedSpace.exp ((0 : ℂ) • _) * star (w l : Matrix m m ℂ) = _; rw [zero_smul, NormedSpace.exp_zero, one_mul]; rfl
      rw [this]; exact hp
    have U1 : U 1 = v := funext fun l => by
      change w l * selfAdjoint.expUnitary ((1 : ℝ) • H l) = v l
      rw [one_smul, ← road, ← mul_assoc, Unitary.mul_star_self, one_mul]
    have cU : Continuous U := continuous_pi fun l => continuous_const.mul (selfAdjoint.continuous_expUnitary.comp (continuous_id.smul continuous_const))
    refine mem_closure_iff_nhds.mpr fun N hN => ?_
    by_contra none
    have z0 : ∀ᶠ s : ℝ in 𝓝 1, g p (Q (s : ℂ)) = 0 := by
      filter_upwards [cU.continuousAt.preimage_mem_nhds (U1.symm ▸ hN)] with s hs
      by_contra h
      exact none ⟨U s, hs, p, by rw [← QU s]; exact h⟩
    have t1 : Filter.Tendsto (fun s : ℝ => (s : ℂ)) (𝓝[≠] 1) (𝓝[≠] 1) :=
      tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ((Complex.continuous_ofReal.tendsto' 1 1 Complex.ofReal_one).mono_left nhdsWithin_le_nhds)
        (eventually_nhdsWithin_of_forall fun s hs h => hs (Complex.ofReal_eq_one.mp h))
    have fr : ∃ᶠ s in 𝓝[≠] (1 : ℂ), g p (Q s) = 0 := t1.frequently (z0.filter_mono nhdsWithin_le_nhds).frequently
    have an : AnalyticOnNhd ℂ (fun s => g p (Q s)) Set.univ := fun s _ => dg.analyticAt s
    exact g0 (an.eqOn_zero_of_preconnected_of_frequently_eq_zero isPreconnected_univ (Set.mem_univ 1) fr (Set.mem_univ 0))

omit [DecidableEq n] in
theorem det_smooth {d : ℕ} {F : Fin d → Fin d → Sides m L → ℂ} (h : ∀ i j, Differentiable ℂ (F i j)) : Differentiable ℂ fun s => (of fun i j => F i j s).det := by
  have prod : ∀ (S : Finset (Fin d)) (g : Fin d → Sides m L → ℂ), (∀ i, Differentiable ℂ (g i)) → Differentiable ℂ fun s => ∏ i ∈ S, g i s := fun S g hg => by
    induction S using Finset.induction_on with
    | empty => simp only [Finset.prod_empty]; exact differentiable_const 1
    | insert a S ha ih => simp only [Finset.prod_insert ha]; exact (hg a).mul ih
  simp only [det_apply, of_apply]
  exact Differentiable.fun_sum fun σ _ => Differentiable.const_smul (prod _ _ fun i => h (σ i) i) _

omit [Fintype L] in
theorem turn_add (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (o : List L) (a b : L → Matrix m m ℂ) (x y : Matrix n n ℂ) : turn link o a b (x + y) = turn link o a b x + turn link o a b y := by
  induction o generalizing x y with
  | nil => rfl
  | cons l o ih => rw [turn_cons, turn_cons, turn_cons, ← ih, mul_add, add_mul]

omit [Fintype L] in
theorem turn_smul (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (o : List L) (a b : L → Matrix m m ℂ) (r : ℂ) (x : Matrix n n ℂ) : turn link o a b (r • x) = r • turn link o a b x := by
  induction o generalizing x with
  | nil => rfl
  | cons l o ih => rw [turn_cons, turn_cons, ← ih, mul_smul_comm, smul_mul_assoc]

end Numbers

/-- **Almost never by chance.** If in one web only plain numbers fit together, then it is so in almost every web with the same meetings. -/
theorem almost_never [Fintype L] [Nonempty κ] (who : L → Two J) (R : Set J) (s t : J) (o1 : List L) (c : J) (o2 : List L) :
    IsOpen {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | NoChance who R s t o1 c o2 u} ∧ ∀ w : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who R s t o1 c o2 w → Dense {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | NoChance who R s t o1 c o2 u} := by
  let X := On (κ := κ) (R \ {s})
  let Y := On (κ := κ) (R \ {t})
  let V := Matrix (J → κ) (J → κ) ℂ × Matrix (J → κ) (J → κ) ℂ × Matrix κ κ ℂ
  let D : Submodule ℂ V := (Subalgebra.toSubmodule X.toSubalgebra ⊓ LinearMap.ker (traceLinearMap (J → κ) ℂ ℂ)).prod ((Subalgebra.toSubmodule Y.toSubalgebra).prod (LinearMap.ker (traceLinearMap κ ℂ ℂ)))
  let Φ : Sides (κ × κ) L → V →ₗ[ℂ] Matrix (J → κ) (J → κ) ℂ := fun p =>
    { toFun := fun v => turn (link who) o2 p.1 p.2 (turn (link who) o1 p.1 p.2 v.1 + site c v.2.2) + v.2.1
      map_add' := fun v w => by
        change turn (link who) o2 p.1 p.2 (turn (link who) o1 p.1 p.2 (v.1 + w.1) + site c (v.2.2 + w.2.2)) + (v.2.1 + w.2.1) = _
        simp only [site_add, turn_add]; abel
      map_smul' := fun r v => by
        change turn (link who) o2 p.1 p.2 (turn (link who) o1 p.1 p.2 (r • v.1) + site c (r • v.2.2)) + r • v.2.1 = r • _
        rw [site_smul, turn_smul, ← smul_add, turn_smul, ← smul_add] }
  have Φ_is : ∀ u v, Φ (sides u) v = run who o2 u (run who o1 u v.1 + site c v.2.2) + v.2.1 := fun _ _ => rfl
  let b := Module.finBasis ℂ D
  let g : (Fin (Module.finrank ℂ D) → Matrix (J → κ) (J → κ) ℂ →ₗ[ℂ] ℂ) → Sides (κ × κ) L → ℂ := fun ψ p => (of fun i j => ψ i (Φ p (b j))).det
  have smooth : ∀ ψ, Differentiable ℂ (g ψ) := fun ψ => det_smooth fun i j => by
    have d1 := (turn_smooth (link who) o1 (fun _ : Sides (κ × κ) L => ((b j : D) : V).1) (differentiable_const _)).1
    have d2 := (turn_smooth (link who) o2 _ (d1.add_const (site c ((b j : D) : V).2.2))).1
    exact (LinearMap.toContinuousLinearMap (ψ i)).differentiable.comp (d2.add_const ((b j : D) : V).2.1)
  have iff : ∀ u, NoChance who R s t o1 c o2 u ↔ ∃ ψ, g ψ (sides u) ≠ 0 := fun u => by
    refine Iff.trans ?_ (a_number_says b (Φ (sides u) ∘ₗ D.subtype))
    constructor
    · rintro h ⟨⟨x, y, m⟩, ⟨hx, tx⟩, hy, tm⟩ e
      replace tx : trace x = 0 := tx
      replace tm : trace m = 0 := tm
      have e' : run who o2 u (run who o1 u x + site c m) + y = 0 := e
      obtain ⟨px, pm⟩ := h x hx y hy m e'
      have x0 := plain_zero px tx
      have m0 := plain_zero pm tm
      subst x0 m0
      have z : (site c (0 : Matrix κ κ ℂ) : Matrix (J → κ) (J → κ) ℂ) = 0 := by simpa using site_smul (κ := κ) c 0 0
      rw [z, map_zero, add_zero, map_zero, zero_add] at e'
      exact Subtype.ext (Prod.ext rfl (Prod.ext e' rfl))
    · intro h x hx y hy m e
      obtain ⟨α, hα⟩ : ∃ α : ℂ, trace (x - α • (1 : Matrix (J → κ) (J → κ) ℂ)) = 0 := ⟨trace x / Fintype.card (J → κ), by
        rw [trace_sub, trace_smul, trace_one, smul_eq_mul, div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr Fintype.card_ne_zero), sub_self]⟩
      obtain ⟨μ, hμ⟩ : ∃ μ : ℂ, trace (m - μ • (1 : Matrix κ κ ℂ)) = 0 := ⟨trace m / Fintype.card κ, by
        rw [trace_sub, trace_smul, trace_one, smul_eq_mul, div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr Fintype.card_ne_zero), sub_self]⟩
      have hx' : x - α • (1 : Matrix (J → κ) (J → κ) ℂ) ∈ X := sub_mem hx (SMulMemClass.smul_mem _ (one_mem _))
      have hy' : y + (α + μ) • (1 : Matrix (J → κ) (J → κ) ℂ) ∈ Y := add_mem hy (SMulMemClass.smul_mem _ (one_mem _))
      have v0 := h ⟨(x - α • 1, y + (α + μ) • 1, m - μ • 1), ⟨hx', hα⟩, hy', hμ⟩ (by
        change run who o2 u (run who o1 u (x - α • 1) + site c (m - μ • 1)) + (y + (α + μ) • 1) = 0
        have z : (site c (m - μ • 1) : Matrix (J → κ) (J → κ) ℂ) = site c m - μ • 1 := by
          rw [sub_eq_add_neg, ← neg_smul, site_add, site_smul, site_one, neg_smul, ← sub_eq_add_neg]
        rw [z, map_sub, map_smul, map_one, show ∀ p q : Matrix (J → κ) (J → κ) ℂ, p - α • 1 + (q - μ • 1) = p + q - (α + μ) • 1 from fun p q => by rw [add_smul]; abel, map_sub (run who o2 u), map_smul (run who o2 u), map_one (run who o2 u), ← e]; abel)
      have := congrArg Subtype.val v0
      exact ⟨⟨α, sub_eq_zero.mp (congrArg Prod.fst this)⟩, ⟨μ, sub_eq_zero.mp (congrArg (fun v : V => v.2.2) this)⟩⟩
  have := numbers smooth
  simp only [← iff] at this
  exact this

/-! ### Every web -/

section Every

variable [Fintype L] [DecidableEq L] [Nonempty κ]

theorem plain_of_nobody {x : Matrix (J → κ) (J → κ) ℂ} {S : Set J} (h : S = ∅) (hx : x ∈ On (κ := κ) S) : Plain x := by
  subst h
  have : On (κ := κ) (∅ : Set J) ≤ ⊥ := StarAlgebra.adjoin_le fun q ⟨i, hi, _⟩ => absurd hi (Set.notMem_empty i)
  obtain ⟨c, rfl⟩ := StarSubalgebra.mem_bot.mp (this hx)
  exact ⟨c, Algebra.algebraMap_eq_smul_one c⟩

/-- **In every web.** Let every meeting of the list lie after the first look and before the last. Then there is a choice of what happens at the meetings for which the three looks do not fit together by chance, wherever the third is. -/
theorem there_is_one (n : ℕ) : ∀ (o : List L) (who : L → Two J) (s t : J), o.length = n → o.Nodup → Between who s t o → t ∈ after who {s} o →
    ∀ (o1 o2 : List L) (c : J), o = o1 ++ o2 → c ∈ after who {s} o1 → c ∈ before who o2 {t} → ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} o) s t o1 c o2 u := by
  induction n with
  | zero =>
    intro o who s t len _ _ ht o1 o2 c e hc _
    obtain rfl := List.eq_nil_of_length_eq_zero len
    obtain ⟨rfl, rfl⟩ := List.append_eq_nil_iff.mp e.symm
    obtain rfl : t = s := ht
    obtain rfl : c = t := hc
    have none : after who {c} [] \ {c} = (∅ : Set J) := Set.sdiff_self
    refine ⟨fun _ => 1, fun x hx y hy m eq => ?_⟩
    obtain ⟨p, rfl⟩ := plain_of_nobody none hx
    obtain ⟨q, rfl⟩ := plain_of_nobody none hy
    refine ⟨⟨p, rfl⟩, plain_site (a := c) ⟨-(p + q), ?_⟩⟩
    change p • (1 : Matrix (J → κ) (J → κ) ℂ) + site c m + q • 1 = 0 at eq
    rw [neg_smul, add_smul, eq_neg_iff_add_eq_zero, ← eq]; abel
  | succ n ih =>
    intro o who s t len once bt ht
    obtain ⟨p1, l, p2, a, b, rfl, h⟩ := cut_open once bt ht (fun e => by rw [e] at len; simp at len)
    -- if something leads from both to the last look, the meeting can be left out
    have by_drop : ∀ (who : L → Two J) (t : J), Last who s t p1 l p2 a b → a ∈ before who p2 {t} → b ∈ before who p2 {t} → ∀ (o1 o2 : List L) (c : J), p1 ++ l :: p2 = o1 ++ o2 → c ∈ after who {s} o1 → c ∈ before who o2 {t} →
        (∀ q, o1 = p1 ++ l :: q → c ∈ after who {s} (p1 ++ q)) → ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} (p1 ++ l :: p2)) s t o1 c o2 u := by
      intro who t h ha hb o1 o2 c e hc hc' low
      obtain ⟨bt', same⟩ := h.drop ha hb
      have len' : (p1 ++ p2).length = n := by simp at len ⊢; omega
      have ht' : t ∈ after who {s} (p1 ++ p2) := by rw [same]; exact h.ht
      rcases cut_at e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · obtain ⟨u, g⟩ := ih (p1 ++ p2) who s t len' h.not_in.2.2.1 bt' ht' o1 (q ++ p2) c (by rw [h1, List.append_assoc]) hc (by rw [← h.drop_before ha hb, ← h2]; exact hc')
        rw [same] at g
        exact ⟨_, step_drop h (Or.inl ⟨rfl, q, h1, h2, rfl⟩) g⟩
      · obtain ⟨u, g⟩ := ih (p1 ++ p2) who s t len' h.not_in.2.2.1 bt' ht' (p1 ++ q) o2 c (by rw [h2, List.append_assoc]) (low q h1) hc'
        rw [same] at g
        exact ⟨_, step_drop h (Or.inr ⟨rfl, q, h2, h1, rfl⟩) g⟩
    -- if nothing leads from the newcomer to the last look, it has come in by one meeting
    have by_leaf : ∀ (who : L → Two J) (t : J), Last who s t p1 l p2 a b → b ∉ before who p2 {t} → ∀ (o1 o2 : List L) (c : J), p1 ++ l :: p2 = o1 ++ o2 → c ∈ after who {s} o1 → c ∈ before who o2 {t} →
        ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} (p1 ++ l :: p2)) s t o1 c o2 u := by
      intro who t h hb o1 o2 c e hc hc'
      obtain ⟨bt', same⟩ := h.leaf hb
      have len' : (p1 ++ p2).length = n := by simp at len ⊢; omega
      have ha : a ∈ before who p2 {t} := ((h.met _).mp (h.bt.back p1 l p2 rfl)).resolve_right hb
      have ht' : t ∈ after who {s} (p1 ++ p2) := by
        rw [same]; exact ((h.all t).mp h.ht).resolve_left fun tb => hb (tb ▸ sub_before who {t} p2 rfl)
      obtain ⟨u2, g2⟩ := ih (p1 ++ p2) who s t len' h.not_in.2.2.1 bt' ht' p1 p2 a rfl h.old ha
      rw [same] at g2
      -- both at once: each is so in almost every web
      have both : ∀ {q1 q2 : List L}, (∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} p1) s t q1 c q2 u) → ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), NoChance who (after who {s} p1) s t q1 c q2 u ∧ NoChance who (after who {s} p1) s t p1 a p2 u := fun {q1 q2} ⟨u1, g1⟩ => by
        have d1 := (almost_never (κ := κ) who (after who {s} p1) s t q1 c q2).2 u1 g1
        have d2 := (almost_never (κ := κ) who (after who {s} p1) s t p1 a p2).2 u2 g2
        have o2 := (almost_never (κ := κ) who (after who {s} p1) s t p1 a p2).1
        obtain ⟨u, h1, h2⟩ := (d1.inter_of_isOpen_right d2 o2).nonempty
        exact ⟨u, h1, h2⟩
      rcases cut_at e with ⟨q, h1, h2⟩ | ⟨q, h1, h2⟩
      · have cb : c ≠ b := fun cb => h.new (by rw [h1, after_append]; exact sub_after who _ q (cb ▸ hc))
        have hq : ∀ k ∈ q, k ∈ p1 := fun k hk => by rw [h1]; simp [hk]
        have := ih (p1 ++ p2) who s t len' h.not_in.2.2.1 bt' ht' o1 (q ++ p2) c (by rw [h1, List.append_assoc]) hc (by
          rw [h2] at hc'; exact (h.leaf_before hb hq hc').resolve_right cb)
        rw [same] at this
        obtain ⟨u, g1, g2⟩ := both this
        exact step_leaf h hb e cb (Or.inl ⟨rfl, q, h1, h2, rfl⟩) g1 g2
      · have cb : c ≠ b := fun cb => hb (by rw [h2, before_append]; exact sub_before who _ q (cb ▸ hc'))
        have hq : ∀ k ∈ q, k ∈ p2 := fun k hk => by rw [h2]; simp [hk]
        have := ih (p1 ++ p2) who s t len' h.not_in.2.2.1 bt' ht' (p1 ++ q) o2 c (by rw [h2, List.append_assoc]) (by
          rw [h1] at hc; exact (h.leaf_after hb hq hc).resolve_right cb) hc'
        rw [same] at this
        obtain ⟨u, g1, g2⟩ := both this
        exact step_leaf h hb e cb (Or.inr ⟨rfl, q, h2, h1, rfl⟩) g1 g2
    intro o1 o2 c e hc hc'
    have flipped := h.flip
    by_cases hb : b ∈ before who p2 {t}
    · by_cases ha : a ∈ before who p2 {t}
      · by_cases low : ∀ q, o1 = p1 ++ l :: q → c ∈ after who {s} (p1 ++ q)
        · exact by_drop who t h ha hb o1 o2 c e hc hc' low
        · -- the third look is at the newcomer: change the names, and it is at the other
          push Not at low
          obtain ⟨q, h1, h2⟩ := low
          have cb : c = b := by
            have : c ∈ after who {s} (p1 ++ l :: p2) := by rw [e, after_append]; exact sub_after who _ o2 hc
            exact ((h.all c).mp this).resolve_right fun h3 => h2 (by rw [after_append]; exact sub_after who _ q h3)
          obtain ⟨c', k1, k2, k3, back⟩ := step_flip (κ := κ) h e hc hc'
          have c'a : c' = a := by rw [k3 q h1, cb, Equiv.swap_apply_right]
          have ha' : a ∈ before (turned who p2 (Equiv.swap a b)) p2 {Equiv.swap a b t} := by rw [Last.flip_before fun _ => id, Equiv.swap_apply_left]; exact hb
          have hb' : b ∈ before (turned who p2 (Equiv.swap a b)) p2 {Equiv.swap a b t} := by rw [Last.flip_before fun _ => id, Equiv.swap_apply_right]; exact ha
          obtain ⟨u, g⟩ := by_drop _ _ flipped ha' hb' o1 o2 c' e k1 k2 fun q' _ => by rw [c'a, after_append]; exact sub_after _ _ q' flipped.old
          rw [h.flip_all] at g
          exact back u g
      · -- the one who was there goes, and the newcomer stays: change the names
        obtain ⟨c', k1, k2, -, back⟩ := step_flip (κ := κ) h e hc hc'
        have hb' : b ∉ before (turned who p2 (Equiv.swap a b)) p2 {Equiv.swap a b t} := by rw [Last.flip_before fun _ => id, Equiv.swap_apply_right]; exact ha
        obtain ⟨u, g⟩ := by_leaf _ _ flipped hb' o1 o2 c' e k1 k2
        rw [h.flip_all] at g
        exact back u g
    · exact by_leaf who t h hb o1 o2 c e hc hc'

end Every

/-! ## Two looks -/

/-- The questions that I can ask with two looks: one at `s` before the first meeting, one at `t` after the last. They are told from the end. -/
def Looks (who : L → Two J) (o : List L) (s t : J) (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Set (Matrix (J → κ) (J → κ) ℂ) := {q | ∃ m, q = run who o u (site s m) ∨ q = site t m}

theorem on_all (S : Set J) (h : ∀ j, j ∈ S) : On (κ := κ) S = ⊤ :=
  (nothing_hidden_iff _).mpr fun x hx => only_the_trivial_is_hidden x fun i m => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hx (site i m) ⟨i, h i, m, rfl⟩).1

theorem on_apart [Nonempty κ] {S : Set J} {t : J} (h : t ∉ S) {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) (m : Matrix κ κ ℂ) : x * site t m = site t m * x :=
  ((StarSubalgebra.mem_centralizer_iff ℂ).mp ((only_the_outside_is_hidden S _).mpr (site_on (S := Sᶜ) h m)) x hx).1

/-- What happens leads no further than to those who come after. -/
theorem run_after {o : List L} {S : Set J} {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) : run who o u x ∈ On (κ := κ) (after who S o) := by
  induction o generalizing S x with
  | nil => exact hx
  | cons l o ih =>
    refine ih (a_meeting_stays (who l).2 ?_ (u l) (on_mono (sub_meet S (who l)) hx))
    constructor
    · rintro (h | ⟨m, -⟩)
      exacts [Or.inr ⟨Or.inl h, Or.inr rfl⟩, Or.inr ⟨m, Or.inr rfl⟩]
    · rintro (h | ⟨m, -⟩)
      exacts [Or.inr ⟨Or.inr h, Or.inl rfl⟩, Or.inr ⟨m, Or.inl rfl⟩]

/-- **My questions never leave what is in the web**, whatever happens at the meetings. -/
theorem looks_inside {o : List L} {s t : J} (ht : t ∈ after who {s} o) : Looks who o s t u ⊆ On (κ := κ) (after who {s} o) := by
  rintro q ⟨m, rfl | rfl⟩
  · exact run_after (site_on (S := {s}) rfl m)
  · exact site_on ht m

theorem run_back {o : List L} (x : Matrix (J → κ) (J → κ) ℂ) : back (link who) o u (run who o u x) = x := back_undoes _ _ _ x

theorem run_onto (o : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who o u (back (link who) o u x) = x := by
  have inj : Function.Injective (run who o u).toAlgHom.toLinearMap := fun x y h => by rw [← run_back (who := who) (u := u) (o := o) x, ← run_back (who := who) (u := u) (o := o) y]; exact congrArg _ h
  obtain ⟨y, rfl⟩ := (LinearMap.injective_iff_surjective.mp inj) x
  exact congrArg _ (run_back y)

theorem seen_hidden [Nonempty κ] {Q : Set (Matrix (J → κ) (J → κ) ℂ)} {R : Set J} (inside : Q ⊆ On (κ := κ) R) {b : J} (hb : b ∉ R) {h : Matrix (J → κ) (J → κ) ℂ} (hh : h ∈ Hidden Q) (p q : κ) : OneMore.seen b p q h ∈ Hidden Q := by
  have c : ∀ y ∈ On (κ := κ) R, y * h = h * y → y * OneMore.seen b p q h = OneMore.seen b p q h * y := fun y hy hc => by
    rw [seen_is, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun c _ => ?_
    have l := on_apart hb hy (single c p 1)
    have r := on_apart hb hy (single q c 1)
    calc y * (site b (single c p 1) * h * site b (single q c 1)) = (y * site b (single c p 1)) * h * site b (single q c 1) := by simp only [mul_assoc]
      _ = site b (single c p 1) * (y * h) * site b (single q c 1) := by rw [l]; simp only [mul_assoc]
      _ = site b (single c p 1) * h * (y * site b (single q c 1)) := by rw [hc]; simp only [mul_assoc]
      _ = _ := by rw [r]; simp only [mul_assoc]
  refine (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun y hy => ?_
  have hy' := (StarSubalgebra.mem_centralizer_iff ℂ).mp hh y hy
  exact ⟨c y (inside hy) hy'.1, c _ (star_mem (inside hy)) hy'.2⟩

/-- If nothing but plain numbers is hidden from me here, then nothing but what is elsewhere is hidden from me at all. -/
theorem nobody_else [Nonempty κ] {Q : Set (Matrix (J → κ) (J → κ) ℂ)} {R : Set J} (inside : Q ⊆ On (κ := κ) R) (here : ∀ h ∈ Hidden Q, h ∈ On (κ := κ) R → Plain h) : Asked Q = On (κ := κ) R := by
  have all : ∀ P : Finset J, (∀ j ∈ P, j ∉ R) → ∀ h ∈ Hidden Q, h ∈ On (κ := κ) (R ∪ P) → h ∈ On (κ := κ) (P : Set J) := fun P => by
    induction P using Finset.induction_on with
    | empty =>
      intro _ h hh h'
      obtain ⟨c, rfl⟩ := here h hh (by simpa using h')
      exact SMulMemClass.smul_mem _ (one_mem _)
    | insert b P _ ih =>
      intro out h hh h'
      have part : ∀ p q, OneMore.seen b p q h ∈ On (κ := κ) (P : Set J) := fun p q => by
        refine ih (fun j hj => out j (Finset.mem_insert_of_mem hj)) _ (seen_hidden inside (out b (Finset.mem_insert_self b P)) hh p q) (seen_on (S := R ∪ (insert b P : Finset J)) (fun j hj jb => ?_) p q h')
        rcases hj with hj | hj
        · exact Or.inl hj
        · exact Or.inr ((Finset.mem_insert.mp hj).resolve_left jb)
      have sub : (P : Set J) ⊆ (insert b P : Finset J) := fun j hj => Finset.mem_insert_of_mem hj
      have mine : ∀ p q, OneMore.seen b p q h * site b (single p q 1) ∈ On (κ := κ) ((insert b P : Finset J) : Set J) := fun p q =>
        mul_mem (on_mono sub (part p q)) (site_on (S := ((insert b P : Finset J) : Set J)) (Finset.mem_insert_self b P) _)
      rw [put_together b h]
      exact sum_mem fun p _ => sum_mem fun q _ => mine p q
  haveI := Classical.decPred (· ∉ R)
  refine (the_last_link inside).mpr fun h hh x hx => ?_
  have h' := all (Finset.univ.filter (· ∉ R)) (fun j hj => (Finset.mem_filter.mp hj).2) h hh (by
    rw [on_all _ fun j => by by_cases hj : j ∈ R; exacts [Or.inl hj, Or.inr (Finset.mem_filter.mpr ⟨Finset.mem_univ j, hj⟩)]]; trivial)
  have h2 : h ∈ On (κ := κ) Rᶜ := on_mono (fun j hj => (Finset.mem_filter.mp hj).2) h'
  exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp ((only_the_outside_is_hidden R h).mpr h2) x hx).1

/-- If nothing fits together by chance, my two looks give away everything. -/
theorem looks_fill [Nonempty κ] {o : List L} {s t : J} (bt : Between who s t o) (ht : t ∈ after who {s} o) (g : NoChance who (after who {s} o) s t [] s o u) : Asked (Looks who o s t u) = On (κ := κ) (after who {s} o) := by
  set R := after who {s} o with hR
  have inside : Looks who o s t u ⊆ On (κ := κ) R := looks_inside ht
  have both : ∀ k ∈ o, ((who k).1.1 ∈ R ↔ (who k).1.2 ∈ R) := fun k hk => by
    obtain ⟨q1, q2, e⟩ := List.append_of_mem hk
    have m := bt.fore _ _ _ e
    rw [hR, e, after_append, after_cons]
    exact ⟨fun _ => sub_after who _ q2 (Or.inr ⟨m, Or.inr rfl⟩), fun _ => sub_after who _ q2 (Or.inr ⟨m, Or.inl rfl⟩)⟩
  have hid : ∀ h ∈ Hidden (Looks who o s t u), ∀ q ∈ Looks who o s t u, q * h = h * q := fun h hh q hq => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hh q hq).1
  -- what is hidden and about the web itself is a plain number
  have here : ∀ h ∈ Hidden (Looks who o s t u), h ∈ On (κ := κ) R → Plain h := fun h hh hR' => by
    have ht' : h ∈ On (κ := κ) (R \ {t}) := leave_out hR' fun m => hid h hh _ ⟨m, Or.inr rfl⟩
    set x := back (link who) o u h with hx
    have e : run who o u x = h := run_onto o h
    have xR : x ∈ On (κ := κ) R := by
      refine run_stays (who := who) (o := o.reverse) (u := fun l => star (u l)) (fun k hk => both k (List.mem_reverse.mp hk)) hR'
    have hs' : x ∈ On (κ := κ) (R \ {s}) := leave_out xR fun m => by
      have := hid h hh _ ⟨m, Or.inl rfl⟩
      rw [← e, ← map_mul, ← map_mul] at this
      rw [← run_back (who := who) (u := u) (o := o) (site s m * x), this, run_back]
    have z : (site s (0 : Matrix κ κ ℂ) : Matrix (J → κ) (J → κ) ℂ) = 0 := by simpa using site_smul (κ := κ) s 0 0
    obtain ⟨c, hc⟩ := (g x hs' (-h) (neg_mem ht') 0 (by rw [run_nil, z, add_zero, e, add_neg_cancel])).1
    exact ⟨c, by rw [← e, hc, map_smul, map_one]⟩
  exact nobody_else inside here

/-- **Two looks are enough.** Take any web of meetings, finite but of any size and any shape, without a tick. Let each meeting lie after my first look and before my last one. Then for almost everything that may happen at the meetings, my two looks give away all that can be asked of anybody in it: such webs lie all round each of them, and as near as you like to every web. -/
theorem two_looks_are_enough [Fintype L] [DecidableEq L] [Nonempty κ] {who : L → Two J} {o : List L} {s t : J} (once : o.Nodup) (bt : Between who s t o) (ht : t ∈ after who {s} o) :
    IsOpen {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | Asked (Looks who o s t u) = On (κ := κ) (after who {s} o)} ∧ Dense {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | Asked (Looks who o s t u) = On (κ := κ) (after who {s} o)} := by
  let f : Bool × Matrix κ κ ℂ → Sides (κ × κ) L → Matrix (J → κ) (J → κ) ℂ := fun i p => if i.1 then turn (link who) o p.1 p.2 (site s i.2) else site t i.2
  have smooth : ∀ i, Differentiable ℂ (f i) := fun ⟨b, m⟩ => by
    cases b
    · exact differentiable_const _
    · exact (turn_smooth (link who) o (fun _ => site s m) (differentiable_const _)).1
  have f1 : ∀ (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) m, f (true, m) (sides u) = run who o u (site s m) := fun _ _ => rfl
  have f2 : ∀ (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) m, f (false, m) (sides u) = site t m := fun _ _ => rfl
  have same : ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), Set.range (fun i => f i (sides u)) = Looks who o s t u ∪ star (Looks who o s t u) := fun u => by
    ext q
    constructor
    · rintro ⟨⟨b, m⟩, rfl⟩
      cases b
      · exact Or.inl ⟨m, Or.inr rfl⟩
      · exact Or.inl ⟨m, Or.inl rfl⟩
    · rintro (⟨m, rfl | rfl⟩ | ⟨m, e | e⟩)
      · exact ⟨(true, m), f1 u m⟩
      · exact ⟨(false, m), f2 u m⟩
      · exact ⟨(true, star m), by change f (true, star m) (sides u) = q; rw [f1, ← site_star, map_star, ← e, star_star]⟩
      · exact ⟨(false, star m), by change f (false, star m) (sides u) = q; rw [f2, ← site_star, ← e, star_star]⟩
  have inside : ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), Looks who o s t u ⊆ On (κ := κ) (after who {s} o) := fun u => looks_inside ht
  obtain ⟨w, hw⟩ := there_is_one (κ := κ) o.length o who s t rfl once bt ht [] o s rfl rfl (after_iff_before.mp ht)
  exact ⟨near_it smooth same inside, almost_every smooth same inside w (looks_fill bt ht hw)⟩

/-! ## The order between strangers -/

section Strangers

/-- No record is at both meetings. -/
def Strangers (p q : Two J) : Prop := q.1.1 ≠ p.1.1 ∧ q.1.1 ≠ p.1.2 ∧ q.1.2 ≠ p.1.1 ∧ q.1.2 ≠ p.1.2

theorem strangers_comm {p q : Two J} (h : Strangers p q) (x y : Matrix (κ × κ) (κ × κ) ℂ) : these p x * these q y = these q y * these p x := by
  have out : ∀ i, i ≠ p.1.1 → i ≠ p.1.2 → ∀ m, site i m ∈ Hidden {these p x, star (these p x)} := fun i h1 h2 m => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g hg => by
    have c : ∀ y, these p y * site i m = site i m * these p y := fun y => (elsewhere h1.symm h2.symm y m).symm
    have c' : star (these p x) * site i m = site i m * star (these p x) := by rw [← map_star]; exact c _
    rcases hg with rfl | hg
    · exact ⟨c x, c'⟩
    · rw [Set.mem_singleton_iff.mp hg, star_star]; exact ⟨c', c x⟩
  exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp (two_records (κ := κ) _ _ q.2 _ (out _ h.1 h.2.1) (out _ h.2.2.1 h.2.2.2) y) _ (Or.inl rfl)).1

/-- **Between strangers there is no before and after.** Two meetings with no record in common can be told in either order, and nothing in the whole web tells which. -/
theorem no_order_between_strangers {k l : L} (h : Strangers (who k) (who l)) (o : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who (k :: l :: o) u x = run who (l :: k :: o) u x := by
  rw [run_cons, run_cons, run_cons, run_cons]
  refine congrArg (run who o u) ?_
  have a : link who k (u k : Matrix (κ × κ) (κ × κ) ℂ) * link who l (u l : Matrix (κ × κ) (κ × κ) ℂ) = link who l (u l : Matrix (κ × κ) (κ × κ) ℂ) * link who k (u k : Matrix (κ × κ) (κ × κ) ℂ) := strangers_comm h _ _
  have b : link who k (star (u k : Matrix (κ × κ) (κ × κ) ℂ)) * link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ)) = link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ)) * link who k (star (u k : Matrix (κ × κ) (κ × κ) ℂ)) := strangers_comm h _ _
  calc _ = link who l (u l : Matrix (κ × κ) (κ × κ) ℂ) * link who k (u k : Matrix (κ × κ) (κ × κ) ℂ) * x * (link who k (star (u k : Matrix (κ × κ) (κ × κ) ℂ)) * link who l (star (u l : Matrix (κ × κ) (κ × κ) ℂ))) := by simp only [mul_assoc]
    _ = _ := by rw [← a, b]; simp only [mul_assoc]

/-- So a meeting can be put off past all meetings of strangers. -/
theorem put_off {l : L} {q : List L} (h : ∀ k ∈ q, Strangers (who l) (who k)) (o : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who (l :: (q ++ o)) u x = run who (q ++ l :: o) u x := by
  induction q generalizing x with
  | nil => rw [List.nil_append, List.nil_append]
  | cons k q ih =>
    rw [List.cons_append, no_order_between_strangers (h k List.mem_cons_self), run_cons, ih (fun k' hk => h k' (List.mem_cons_of_mem k hk)), List.cons_append, run_cons]

/-- **The list is only a way of telling.** Tell the same meetings in any other order, and change only the order of strangers. Then everything that happens is the same. So no tick is shared by all: there is only before and after, along the records. -/
theorem any_telling [DecidableEq L] {o o' : List L} (once : o.Nodup) (same : o'.Perm o) (keeps : ∀ k l, ¬ Strangers (who k) (who l) → [k, l].Sublist o → [k, l].Sublist o') (x : Matrix (J → κ) (J → κ) ℂ) : run who o u x = run who o' u x := by
  induction o generalizing o' x with
  | nil => rw [List.perm_nil.mp same]
  | cons k q ih =>
    obtain ⟨a, b, rfl⟩ := List.append_of_mem (same.mem_iff.mpr List.mem_cons_self)
    have once' : (k :: (a ++ b)).Nodup := (List.perm_middle.symm.trans same).nodup_iff.mpr once
    have n := List.nodup_cons.mp once'
    have ka : k ∉ a := fun h => n.1 (List.mem_append_left b h)
    have kq : k ∉ q := (List.nodup_cons.mp once).1
    have str : ∀ l ∈ a, Strangers (who k) (who l) := fun l hl => by
      by_contra ns
      have lq : l ∈ q := (List.mem_cons.mp (same.mem_iff.mp (List.mem_append_left _ hl))).resolve_left fun e => ka (e ▸ hl)
      obtain ⟨l1, l2, e, h1, h2⟩ := List.sublist_append_iff.mp (keeps k l ns ((List.singleton_sublist.mpr lq).cons_cons k))
      cases l1 with
      | nil =>
        rw [List.nil_append] at e
        rw [← e] at h2
        exact (List.disjoint_of_nodup_append n.2) hl (List.singleton_sublist.mp (List.cons_sublist_cons.mp h2))
      | cons z l1 =>
        rw [List.cons_append, List.cons.injEq] at e
        exact ka (h1.subset (e.1 ▸ List.mem_cons_self))
    rw [← put_off str, run_cons, run_cons]
    refine ih (List.nodup_cons.mp once).2 (List.perm_middle.symm.trans same).cons_inv (fun k' l' ns sub => ?_) _
    have s := (keeps k' l' ns (sub.cons k)).erase k
    have out : k ∉ [k', l'] := fun h => kq (sub.subset h)
    rwa [List.erase_of_not_mem out, List.erase_append_right _ ka, List.erase_cons_head] at s

end Strangers

/-! ## Any web at all -/

section Any

open Classical in
/-- The meetings that come too early to be touched by a first look at `S`. -/
noncomputable def early (who : L → Two J) (S : Set J) : List L → List L
  | [] => []
  | l :: o => if Met S (who l) then early who (meet S (who l)) o else l :: early who S o

open Classical in
/-- The meetings that lie in between: after a first look at `S` and before a last look at `T`. -/
noncomputable def lying (who : L → Two J) (T : Set J) (S : Set J) : List L → List L
  | [] => []
  | l :: o => if Met S (who l) then (if Met (before who o T) (who l) then l :: lying who T (meet S (who l)) o else lying who T (meet S (who l)) o) else lying who T S o

open Classical in
/-- The meetings that come after the first look, but too late to touch the last one. -/
noncomputable def late (who : L → Two J) (T : Set J) (S : Set J) : List L → List L
  | [] => []
  | l :: o => if Met S (who l) then (if Met (before who o T) (who l) then late who T (meet S (who l)) o else l :: late who T (meet S (who l)) o) else late who T S o

omit [Fintype J] [DecidableEq J] in
theorem lying_sub (who : L → Two J) (T S : Set J) (o : List L) : (lying who T S o).Sublist o := by
  induction o generalizing S with
  | nil => exact List.Sublist.refl _
  | cons l o ih => rw [lying]; split_ifs; exacts [(ih _).cons_cons l, (ih _).cons l, (ih _).cons l]

omit [Fintype J] [DecidableEq J] in
theorem early_out {T S : Set J} {o : List L} (h : T ⊆ S) : ∀ k ∈ early who S o, ¬ Met T (who k) := by
  induction o generalizing S with
  | nil => intro k hk; exact absurd hk List.not_mem_nil
  | cons l o ih =>
    rw [early]; split_ifs with m
    · exact ih (h.trans (sub_meet _ _))
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | hk
      · exact fun h' => m (met_mono h h')
      · exact ih h k hk

omit [Fintype J] [DecidableEq J] in
theorem late_out {T S : Set J} {o : List L} : ∀ k ∈ late who T S o, ¬ Met T (who k) := by
  induction o generalizing S with
  | nil => intro k hk; exact absurd hk List.not_mem_nil
  | cons l o ih =>
    rw [late]; split_ifs with m m'
    · exact ih
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | hk
      · exact fun h' => m' (met_mono (sub_before who T o) h')
      · exact ih k hk
    · exact ih

omit [Fintype J] [DecidableEq J] in
theorem lying_before {T S : Set J} {o : List L} : ∀ k ∈ lying who T S o, (who k).1.1 ∈ before who o T ∧ (who k).1.2 ∈ before who o T := by
  induction o generalizing S with
  | nil => intro k hk; exact absurd hk List.not_mem_nil
  | cons l o ih =>
    have up : ∀ S, ∀ k ∈ lying who T S o, (who k).1.1 ∈ before who (l :: o) T ∧ (who k).1.2 ∈ before who (l :: o) T := fun S k hk => ⟨sub_meet _ _ (ih k hk).1, sub_meet _ _ (ih k hk).2⟩
    rw [lying]; split_ifs with m m'
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | hk
      · exact ⟨Or.inr ⟨m', Or.inl rfl⟩, Or.inr ⟨m', Or.inr rfl⟩⟩
      · exact up _ k hk
    · exact up _
    · exact up _

/-- Every web can be told so: first what comes too early for me, then what lies in between, then what comes too late. -/
theorem told_so (T S : Set J) (o : List L) (x : Matrix (J → κ) (J → κ) ℂ) : run who o u x = run who (early who S o ++ (lying who T S o ++ late who T S o)) u x := by
  induction o generalizing S x with
  | nil => rfl
  | cons l o ih =>
    have str : ∀ {M : Set J} {k}, (who l).1.1 ∈ M → (who l).1.2 ∈ M → ¬ Met M (who k) → Strangers (who l) (who k) := fun {M k} h1 h2 n =>
      ⟨fun e => n (Or.inl (e ▸ h1)), fun e => n (Or.inl (e ▸ h2)), fun e => n (Or.inr (e ▸ h1)), fun e => n (Or.inr (e ▸ h2))⟩
    by_cases m : Met S (who l)
    · have s1 : ∀ k ∈ early who (meet S (who l)) o, Strangers (who l) (who k) := fun k hk => str (M := meet S (who l)) (Or.inr ⟨m, Or.inl rfl⟩) (Or.inr ⟨m, Or.inr rfl⟩) (early_out subset_rfl k hk)
      by_cases m' : Met (before who o T) (who l)
      · rw [early, lying, late, ite_eq_left m, ite_eq_left m, ite_eq_left m, ite_eq_left m', ite_eq_left m', run_cons, ih (meet S (who l)), ← run_cons, put_off s1, List.cons_append]
      · have s2 : ∀ k ∈ lying who T (meet S (who l)) o, Strangers (who l) (who k) := fun k hk => by
          have hk' := lying_before k hk
          exact ⟨fun e => m' (Or.inl (e ▸ hk'.1)), fun e => m' (Or.inr (e ▸ hk'.1)), fun e => m' (Or.inl (e ▸ hk'.2)), fun e => m' (Or.inr (e ▸ hk'.2))⟩
        rw [early, lying, late, ite_eq_left m, ite_eq_left m, ite_eq_left m, ite_eq_right m', ite_eq_right m', run_cons, ih (meet S (who l)), ← run_cons, ← List.append_assoc,
          put_off fun k hk => (List.mem_append.mp hk).elim (s1 k) (s2 k), List.append_assoc]
    · rw [early, lying, late, ite_eq_right m, ite_eq_right m, ite_eq_right m, run_cons, ih S, List.cons_append, run_cons]

omit [Fintype J] [DecidableEq J] in
theorem lying_after {T S : Set J} {o : List L} : ∀ o1 k o2, lying who T S o = o1 ++ k :: o2 → Met (after who S o1) (who k) := by
  induction o generalizing S with
  | nil => intro o1 k o2 e; rw [lying] at e; exact absurd e (by simp)
  | cons l o ih =>
    intro o1 k o2 e
    rw [lying] at e; split_ifs at e with m m'
    · cases o1 with
      | nil => rw [List.nil_append, List.cons.injEq] at e; rw [← e.1]; exact m
      | cons x o1 =>
        rw [List.cons_append, List.cons.injEq] at e
        rw [← e.1]; exact ih o1 k o2 e.2
    · have m1 := ih o1 k o2 e
      have asd : ∀ x ∈ o1 ++ k :: o2, (who x).1.1 ∉ ({(who l).1.1, (who l).1.2} : Set J) ∧ (who x).1.2 ∉ ({(who l).1.1, (who l).1.2} : Set J) := fun x hx => by
        have hx' := lying_before x (e.symm ▸ hx : x ∈ lying who T (meet S (who l)) o)
        constructor
        · rintro (h | h)
          exacts [m' (Or.inl (h ▸ hx'.1)), m' (Or.inr (Set.mem_singleton_iff.mp h ▸ hx'.1))]
        · rintro (h | h)
          exacts [m' (Or.inl (h ▸ hx'.2)), m' (Or.inr (Set.mem_singleton_iff.mp h ▸ hx'.2))]
      have le : meet S (who l) ⊆ S ∪ {(who l).1.1, (who l).1.2} := fun j hj => hj.imp id fun ⟨_, e⟩ => e
      have m2 := met_mono ((after_mono who le o1).trans (aside_after (fun x hx => asd x (by simp [hx])) S)) m1
      have kk := asd k (by simp)
      exact m2.imp (fun h => h.resolve_right kk.1) fun h => h.resolve_right kk.2
    · exact ih o1 k o2 e

omit [Fintype J] [DecidableEq J] in
theorem leads_on {T S : Set J} {o : List L} {j : J} (hj : j ∈ S) (h : j ∈ before who o T) : j ∈ before who (lying who T S o) T := by
  induction o generalizing S j with
  | nil => exact h
  | cons l o ih =>
    rw [lying]
    rcases h with h | ⟨m', e⟩
    · split_ifs with m m'
      · exact sub_meet _ _ (ih (sub_meet _ _ hj) h)
      · exact ih (sub_meet _ _ hj) h
      · exact ih hj h
    · have m : Met S (who l) := e.imp (fun x => by rw [← x]; exact hj) fun x => by rw [← x]; exact hj
      have m2 : Met (before who o T) (who l) := m'
      rw [ite_eq_left m, ite_eq_left m2]
      exact Or.inr ⟨m'.imp (ih (Or.inr ⟨m, Or.inl rfl⟩)) (ih (Or.inr ⟨m, Or.inr rfl⟩)), e⟩

omit [Fintype J] [DecidableEq J] in
theorem lying_leads {T S : Set J} {o : List L} : ∀ o1 k o2, lying who T S o = o1 ++ k :: o2 → Met (before who o2 T) (who k) := by
  induction o generalizing S with
  | nil => intro o1 k o2 e; rw [lying] at e; exact absurd e (by simp)
  | cons l o ih =>
    intro o1 k o2 e
    rw [lying] at e; split_ifs at e with m m'
    · cases o1 with
      | nil =>
        rw [List.nil_append, List.cons.injEq] at e
        rw [← e.1, ← e.2]
        exact m'.imp (leads_on (Or.inr ⟨m, Or.inl rfl⟩)) (leads_on (Or.inr ⟨m, Or.inr rfl⟩))
      | cons x o1 =>
        rw [List.cons_append, List.cons.injEq] at e
        exact ih o1 k o2 e.2
    · exact ih o1 k o2 e
    · exact ih o1 k o2 e

omit [Fintype J] [DecidableEq J] in
theorem lying_between (who : L → Two J) (s t : J) (o : List L) : Between who s t (lying who {t} {s} o) := ⟨lying_after, lying_leads⟩

/-- **My two looks give away what lies between them, and nothing else.** Take any web of meetings, and let something lead from my first look, at `s`, to my last one, at `t` (as it does if both are at myself). Then whatever happens, I learn nothing but what lies in between; and for almost everything that may happen, I can learn all of it. What came in between is told as seen from the end, after what came too late for me. -/
theorem what_lies_between [Fintype L] [DecidableEq L] [Nonempty κ] (who : L → Two J) {o : List L} (once : o.Nodup) {s t : J} (ht : t ∈ after who {s} o) :
    (∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), Asked (Looks who o s t u) ≤ (On (κ := κ) (after who {s} (lying who {t} {s} o))).map (run who (late who {t} {s} o) u)) ∧
      IsOpen {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | Asked (Looks who o s t u) = (On (κ := κ) (after who {s} (lying who {t} {s} o))).map (run who (late who {t} {s} o) u)} ∧
        Dense {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | Asked (Looks who o s t u) = (On (κ := κ) (after who {s} (lying who {t} {s} o))).map (run who (late who {t} {s} o) u)} := by
  set M := lying who {t} {s} o with hM
  have bt : Between who s t M := lying_between who s t o
  have ht' : t ∈ after who {s} M := after_iff_before.mpr (leads_on rfl (after_iff_before.mp ht))
  have look : ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), Asked (Looks who o s t u) = (Asked (Looks who M s t u)).map (run who (late who {t} {s} o) u) := fun u => by
    have e1 : ∀ m : Matrix κ κ ℂ, run who (early who {s} o) u (site s m) = site s m := run_fixes fun k hk => by
      have := early_out (who := who) (T := {s}) (S := {s}) (o := o) subset_rfl k hk
      exact ⟨fun h => this (Or.inl h), fun h => this (Or.inr h)⟩
    have e2 : ∀ m : Matrix κ κ ℂ, run who (late who {t} {s} o) u (site t m) = site t m := run_fixes fun k hk => by
      have := late_out (who := who) (T := {t}) (S := {s}) (o := o) k hk
      exact ⟨fun h => this (Or.inl h), fun h => this (Or.inr h)⟩
    have e3 : ∀ m : Matrix κ κ ℂ, run who o u (site s m) = run who (late who {t} {s} o) u (run who M u (site s m)) := fun m => by
      rw [told_so {t} {s} o, run_append, run_append, e1]
    have : Looks who o s t u = run who (late who {t} {s} o) u '' Looks who M s t u := by
      ext q
      constructor
      · rintro ⟨m, rfl | rfl⟩
        · exact ⟨_, ⟨m, Or.inl rfl⟩, (e3 m).symm⟩
        · exact ⟨_, ⟨m, Or.inr rfl⟩, e2 m⟩
      · rintro ⟨_, ⟨m, rfl | rfl⟩, rfl⟩
        · exact ⟨m, Or.inl (e3 m).symm⟩
        · exact ⟨m, Or.inr (e2 m)⟩
    rw [this]; exact (StarAlgHom.map_adjoin _ _).symm
  have iff : ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), Asked (Looks who o s t u) = (On (κ := κ) (after who {s} M)).map (run who (late who {t} {s} o) u) ↔ Asked (Looks who M s t u) = On (κ := κ) (after who {s} M) := fun u => by
    rw [look]
    refine ⟨fun h => StarSubalgebra.map_injective (f := run who (late who {t} {s} o) u) (fun x y e => ?_) h, fun h => by rw [h]⟩
    rw [← run_back (who := who) (u := u) (o := late who {t} {s} o) x, e, run_back]
  have main := two_looks_are_enough (κ := κ) (once.sublist (lying_sub who {t} {s} o)) bt ht'
  refine ⟨fun u => ?_, ?_⟩
  · rw [look]; exact StarSubalgebra.map_mono (StarAlgebra.adjoin_le (looks_inside ht'))
  · simp only [iff]; exact main

/-- Then what is hidden from my two looks is just what is left for others. -/
theorem the_rest_is_for_others [Nonempty κ] {o : List L} {s t : J} (all : Asked (Looks who o s t u) = On (κ := κ) (after who {s} o)) (x : Matrix (J → κ) (J → κ) ℂ) : x ∈ Hidden (Looks who o s t u) ↔ x ∈ On (κ := κ) (after who {s} o)ᶜ := by
  rw [← only_the_outside_is_hidden, ← all]
  refine ⟨fun h => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g hg => ⟨hidden_from_all h hg, hidden_from_all h (star_mem hg)⟩, fun h => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g hg => ?_⟩
  exact (StarSubalgebra.mem_centralizer_iff ℂ).mp h g (StarAlgebra.subset_adjoin ℂ _ hg)

end Any

/-! ## Before and after are felt -/

section Felt

theorem a_way [DecidableEq L] {o : List L} (once : o.Nodup) {s t : J} (h : t ∈ after who {s} o) : ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), ∀ m : Matrix κ κ ℂ, run who o u (site s m) = site t m := by
  induction o generalizing s with
  | nil => exact ⟨fun _ => 1, fun m => by rw [show t = s from h]; rfl⟩
  | cons l o ih =>
    obtain ⟨lo, once⟩ := List.nodup_cons.mp once
    obtain ⟨j, hj, hr⟩ := after_one (S := meet {s} (who l)) h
    obtain ⟨u, hu⟩ := ih once hr
    have go : ∀ g : unitary (Matrix (κ × κ) (κ × κ) ℂ), (∀ m : Matrix κ κ ℂ, link who l g * site s m * link who l (star (g : Matrix (κ × κ) (κ × κ) ℂ)) = site j m) → ∃ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), ∀ m : Matrix κ κ ℂ, run who (l :: o) u (site s m) = site t m := fun g hg =>
      ⟨Function.update u l g, fun m => by rw [run_cons, Function.update_self, hg, run_off lo, hu]⟩
    by_cases js : j = s
    · refine go 1 fun m => ?_
      have e : ((1 : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ) = 1 := rfl
      rw [e, star_one, map_one, one_mul, mul_one, js]
    · have two : Equiv.swap (who l).1.1 (who l).1.2 s = j := by
        rcases hj with hj | ⟨m | m, e | e⟩
        · exact absurd hj js
        · exact absurd (e.trans m) js
        · rw [← show (who l).1.1 = s from m, Equiv.swap_apply_left, e]
        · rw [← show (who l).1.2 = s from m, Equiv.swap_apply_right, e]
        · exact absurd (e.trans m) js
      refine go Meetings.pass fun m => ?_
      have p : link who l (Meetings.pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = roll (κ := κ) (Equiv.swap (who l).1.1 (who l).1.2) := meeting_pass (κ := κ) _ _ (who l).2
      rw [map_star, p, roll_site, two]

/-- **Before and after are felt, and nothing else is.** Somebody asks at `s` at the beginning, and somebody at `t` at the end. If nothing leads from the one to the other, they never disturb each other, whatever happens in the web. If something does, they disturb each other for almost everything that may happen. So what came before what can be found out from inside, by who disturbs whom. -/
theorem before_is_felt [Fintype L] [DecidableEq L] [Nontrivial κ] (who : L → Two J) {o : List L} (once : o.Nodup) (s t : J) :
    (t ∉ after who {s} o → ∀ (u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ)) (m m' : Matrix κ κ ℂ), run who o u (site s m) * site t m' = site t m' * run who o u (site s m)) ∧
      (t ∈ after who {s} o → IsOpen {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | ∃ m m' : Matrix κ κ ℂ, run who o u (site s m) * site t m' ≠ site t m' * run who o u (site s m)} ∧
        Dense {u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ) | ∃ m m' : Matrix κ κ ℂ, run who o u (site s m) * site t m' ≠ site t m' * run who o u (site s m)}) := by
  refine ⟨fun h u m m' => on_apart h (run_after (site_on (S := {s}) rfl m)) m', fun h => ?_⟩
  let g : (Matrix κ κ ℂ × Matrix κ κ ℂ) × (J → κ) × (J → κ) → Sides (κ × κ) L → ℂ := fun i p => (turn (link who) o p.1 p.2 (site s i.1.1) * site t i.1.2 - site t i.1.2 * turn (link who) o p.1 p.2 (site s i.1.1)) i.2.1 i.2.2
  have smooth : ∀ i, Differentiable ℂ (g i) := fun i => by
    have d := (turn_smooth (link who) o (fun _ : Sides (κ × κ) L => site s i.1.1) (differentiable_const _)).1
    have d2 := (d.mul_const (site t i.1.2)).sub (d.const_mul (site t i.1.2))
    let ψ : Matrix (J → κ) (J → κ) ℂ →ₗ[ℂ] ℂ := { toFun := fun x => x i.2.1 i.2.2, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
    exact (LinearMap.toContinuousLinearMap ψ).differentiable.comp d2
  have iff : ∀ u : L → unitary (Matrix (κ × κ) (κ × κ) ℂ), (∃ i, g i (sides u) ≠ 0) ↔ ∃ m m' : Matrix κ κ ℂ, run who o u (site s m) * site t m' ≠ site t m' * run who o u (site s m) := fun u => by
    constructor
    · rintro ⟨⟨⟨m, m'⟩, f, f'⟩, hi⟩
      exact ⟨m, m', fun e => hi (by change (run who o u (site s m) * site t m' - site t m' * run who o u (site s m)) f f' = 0; rw [e, sub_self]; rfl)⟩
    · rintro ⟨m, m', hm⟩
      by_contra none
      push Not at none
      exact hm (sub_eq_zero.mp (Matrix.ext fun f f' => none ((m, m'), f, f')))
  obtain ⟨w, hw⟩ := a_way (κ := κ) once h
  have main := numbers smooth
  simp only [iff] at main
  refine ⟨main.1, main.2 w ?_⟩
  obtain ⟨p, q, pq⟩ := exists_pair_ne κ
  refine ⟨single p q 1, single q p 1, fun e => ?_⟩
  rw [hw, site_mul, site_mul, single_mul_single_same, single_mul_single_same, mul_one] at e
  have := congrFun (congrFun (site_inj e) p) p
  simp [single_apply, pq.symm] at this

end Felt

end Run

end InsideKernel.NoTick