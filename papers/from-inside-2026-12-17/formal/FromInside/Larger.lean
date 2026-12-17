import FromInside.Meetings

/-!
# A ball within a larger web

A round of `N` places, as in `Meetings.lean`, as large as you like. I stay at the place `0` and ask at each tick of a note, from `h` ticks before its middle to `h` ticks after it. The ball of this note is made of the places `-h, …, h` at its middle: an echo from there goes out and is back within the note.

* Whatever happens at the meetings, my questions never leave the ball (`my_questions_never_leave`).
* In light they fill it (`in_light_they_fill_the_ball`). So in almost every web they fill it: all webs near such a web are such webs, and there are such webs as near as you like to every web (`in_almost_every_larger_web`).
* Then what is hidden from me is just what is outside (`only_the_outside_is_hidden`). It is room for others, and all the room there is for them.

That what is asked in a thin tube round a line is all that can be asked in a larger region round it is known for fields in smooth space (Borchers; Araki; Strohmaier and Witten, 2023, 2302.02709 and 2303.16380), and Witten (2023, 2303.02837) takes what can be asked along an observer's line in the place of a region. We have not found the same stated for a finite web, where it needs *almost every*.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise

namespace InsideKernel.Larger

open MyLine Almost Meetings

section Back

variable {n m L : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m]

/-- One tick back: each link undone, the last one first. -/
def back (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (u : L → unitary (Matrix m m ℂ)) : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ := tick link order.reverse fun l => star (u l)

theorem turn_append (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (o o' : List L) (a b : L → Matrix m m ℂ) (x : Matrix n n ℂ) : turn link (o ++ o') a b x = turn link o' a b (turn link o a b x) := List.foldl_append

theorem back_eq (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (u : L → unitary (Matrix m m ℂ)) : (back link order u : Matrix n n ℂ → Matrix n n ℂ) = turn link order.reverse (sides u).2 (sides u).1 := by
  funext x
  change turn link order.reverse _ (fun l => star (star (u l : Matrix m m ℂ))) x = _
  simp only [star_star]; rfl

/-- It does undo the tick. -/
theorem back_undoes (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (u : L → unitary (Matrix m m ℂ)) (x : Matrix n n ℂ) : back link order u (tick link order u x) = x := by
  rw [back_eq]
  change turn link order.reverse _ _ (turn link order _ _ x) = x
  induction order generalizing x with
  | nil => rfl
  | cons l o ih =>
    have e : link l (star (u l : Matrix m m ℂ)) * link l (u l) = 1 := by rw [← map_mul, Unitary.star_mul_self_of_mem (u l).2, map_one]
    rw [List.reverse_cons, turn_append, turn_cons link l o, ih]
    change link l (star (u l : Matrix m m ℂ)) * (link l (u l) * x * link l (star (u l : Matrix m m ℂ))) * link l (u l) = x
    calc _ = link l (star (u l : Matrix m m ℂ)) * link l (u l) * x * (link l (star (u l : Matrix m m ℂ)) * link l (u l)) := by simp only [mul_assoc]
      _ = x := by rw [e, one_mul, mul_one]

/-- The questions that I can ask at my own place from `h` ticks before to `h` ticks after the middle of a note. -/
def Note (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (h : ℕ) (u : L → unitary (Matrix m m ℂ)) : Set (Matrix n n ℂ) :=
  {x | ∃ t ≤ h, ∃ q ∈ Q, x = (tick link order u)^[t] q ∨ x = (back link order u)^[t] q}

/-- The same questions and their turnings back, for any two sides of the links. -/
def asks (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (h : ℕ) (i : Bool × Fin (h + 1) × Q × Bool) (s : Sides m L) : Matrix n n ℂ :=
  match i with
  | (true, t, q, b) => (turn link order s.1 s.2)^[t] (if b then star q.1 else q.1)
  | (false, t, q, b) => (turn link order.reverse s.2 s.1)^[t] (if b then star q.1 else q.1)

theorem asks_smooth [Fintype L] (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (h : ℕ) (i : Bool × Fin (h + 1) × Q × Bool) : Differentiable ℂ (asks link order Q h i) := by
  obtain ⟨d, t, q, b⟩ := i
  cases d
  · exact (turns_smooth link order.reverse _ _).2
  · exact (turns_smooth link order _ _).1

theorem asks_range (link : L → Matrix m m ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (order : List L) (Q : Set (Matrix n n ℂ)) (h : ℕ) (u : L → unitary (Matrix m m ℂ)) : Set.range (fun i => asks link order Q h i (sides u)) = Note link order Q h u ∪ star (Note link order Q h u) := by
  have it : ∀ (T : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ) j y, T^[j] (star y) = star (T^[j] y) := fun T j => by
    induction j with
    | zero => intro y; rfl
    | succ j ih => intro y; rw [Function.iterate_succ_apply, Function.iterate_succ_apply, map_star, ih]
  have a1 : ∀ t q b, asks link order Q h (true, t, q, b) (sides u) = (tick link order u)^[t] (if b then star q.1 else q.1) := fun _ _ _ => rfl
  have a2 : ∀ t q b, asks link order Q h (false, t, q, b) (sides u) = (back link order u)^[t] (if b then star q.1 else q.1) := fun _ _ _ => by rw [back_eq]; rfl
  ext x
  constructor
  · rintro ⟨⟨d, t, q, b⟩, rfl⟩
    have ht := Nat.le_of_lt_succ t.2
    cases d <;> cases b <;> simp only [a1, a2]
    · exact Or.inl ⟨t, ht, q, q.2, Or.inr rfl⟩
    · exact Or.inr ⟨t, ht, q, q.2, Or.inr (by rw [ite_true, it, star_star])⟩
    · exact Or.inl ⟨t, ht, q, q.2, Or.inl rfl⟩
    · exact Or.inr ⟨t, ht, q, q.2, Or.inl (by rw [ite_true, it, star_star])⟩
  · rintro (⟨t, ht, q, hq, rfl | rfl⟩ | ⟨t, ht, q, hq, e | e⟩)
    · exact ⟨(true, ⟨t, Nat.lt_succ_of_le ht⟩, ⟨q, hq⟩, false), a1 _ _ _⟩
    · exact ⟨(false, ⟨t, Nat.lt_succ_of_le ht⟩, ⟨q, hq⟩, false), a2 _ _ _⟩
    · exact ⟨(true, ⟨t, Nat.lt_succ_of_le ht⟩, ⟨q, hq⟩, true), by change asks link order Q h _ (sides u) = x; rw [a1, ite_eq_left rfl, it, ← e, star_star]⟩
    · exact ⟨(false, ⟨t, Nat.lt_succ_of_le ht⟩, ⟨q, hq⟩, true), by change asks link order Q h _ (sides u) = x; rw [a2, ite_eq_left rfl, it, ← e, star_star]⟩

end Back

/-! ## What can be asked of a few places -/

section On

variable {J κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

theorem site_mul (i : J) (a b : Matrix κ κ ℂ) : site i a * site i b = site i (a * b) := by
  ext f g
  rw [Matrix.mul_apply, ← Fintype.sum_of_injective (fun c => Function.update g i c) (fun c d h => by simpa using congrFun h i)
    (fun c => site i a f (Function.update g i c) * site i b (Function.update g i c) g) _ (fun e he => ?_) (fun c => rfl)]
  · have h1 : ∀ c, (∀ j, j ≠ i → f j = Function.update g i c j) ↔ ∀ j, j ≠ i → f j = g j := fun c => forall₂_congr fun j hj => by rw [Function.update_of_ne hj]
    have h2 : ∀ c, ∀ j, j ≠ i → Function.update g i c j = g j := fun c j hj => Function.update_of_ne hj _ _
    simp only [site, of_apply, h1, ite_eq_left (h2 _), Function.update_self]
    split_ifs
    · rw [Matrix.mul_apply]
    · simp
  · by_cases h : ∀ j, j ≠ i → e j = g j
    · refine absurd ⟨e i, funext fun j => ?_⟩ he
      by_cases hj : j = i
      · subst hj; exact Function.update_self _ _ _
      · exact (Function.update_of_ne hj _ _).trans (h j hj).symm
    · rw [show site i b e g = 0 from ite_eq_right h, mul_zero]

theorem site_one (i : J) : site i (1 : Matrix κ κ ℂ) = 1 := by
  ext f g
  by_cases fg : f = g
  · subst fg; simp [site]
  · rw [Matrix.one_apply_ne fg]
    change (if ∀ j, j ≠ i → f j = g j then (1 : Matrix κ κ ℂ) (f i) (g i) else 0) = 0
    split_ifs with h
    · refine Matrix.one_apply_ne fun e => fg (funext fun j => ?_)
      by_cases hj : j = i
      · rw [hj, e]
      · exact h j hj
    · rfl

theorem site_sum {X : Type*} (S : Finset X) (i : J) (a : X → Matrix κ κ ℂ) : site i (∑ c ∈ S, a c) = ∑ c ∈ S, site i (a c) := by
  ext f g
  rw [Matrix.sum_apply]
  simp only [site, of_apply, Matrix.sum_apply]
  split_ifs <;> simp

theorem site_smul (i : J) (r : ℂ) (a : Matrix κ κ ℂ) : site i (r • a) = r • site i a := by
  ext f g
  simp only [site, of_apply, Matrix.smul_apply]
  split_ifs <;> simp

theorem site_star (i : J) (a : Matrix κ κ ℂ) : star (site i a) = site i (star a) := by
  ext f g
  simp only [site, of_apply, star_apply]
  rw [if_congr (forall₂_congr fun j _ => eq_comm (a := g j)) rfl rfl]
  split_ifs <;> simp

/-- Questions to different records go side by side. -/
theorem site_comm {i j : J} (ij : i ≠ j) (a b : Matrix κ κ ℂ) : site i a * site j b = site j b * site i a := by
  have one : ∀ {i j : J}, i ≠ j → ∀ (a b : Matrix κ κ ℂ) (f g : J → κ), (site i a * site j b) f g = if ∀ l, l ≠ i → l ≠ j → f l = g l then a (f i) (g i) * b (f j) (g j) else 0 := fun {i j} ij a b f g => by
    have e : ∀ l, l ≠ j → Function.update g j (f j) l = g l := fun l hl => Function.update_of_ne hl _ _
    rw [Matrix.mul_apply, Finset.sum_eq_single (Function.update g j (f j)) ?_ (by simp)]
    · have h1 : (∀ l, l ≠ i → f l = Function.update g j (f j) l) ↔ ∀ l, l ≠ i → l ≠ j → f l = g l := forall₂_congr fun l _ => by
        by_cases lj : l = j
        · subst lj; simp
        · rw [e l lj]; simp [lj]
      simp only [site, of_apply, h1, ite_eq_left e, e i ij, Function.update_self]
      split_ifs <;> simp
    · intro h _ hh
      simp only [site, of_apply]
      by_cases h1 : ∀ l, l ≠ i → f l = h l
      · by_cases h2 : ∀ l, l ≠ j → h l = g l
        · refine absurd (funext fun l => ?_) hh
          by_cases lj : l = j
          · subst lj; rw [Function.update_self, h1 l ij.symm]
          · rw [e l lj, h2 l lj]
        · rw [ite_eq_right h2, mul_zero]
      · rw [ite_eq_right h1, zero_mul]
  ext f g
  rw [one ij, one ij.symm, if_congr (forall_congr' fun l => forall_comm) (mul_comm _ _) rfl]

/-- The questions to single records at the places in `S`. -/
def sites (S : Set J) : Set (Matrix (J → κ) (J → κ) ℂ) := {q | ∃ i ∈ S, ∃ m, q = site i m}

/-- All that can be asked of the records at the places in `S`. -/
def On (S : Set J) : StarSubalgebra ℂ (Matrix (J → κ) (J → κ) ℂ) := Asked (sites S)

theorem site_on {S : Set J} {i : J} (hi : i ∈ S) (m : Matrix κ κ ℂ) : site i m ∈ On (κ := κ) S := StarAlgebra.subset_adjoin ℂ _ ⟨i, hi, m, rfl⟩

theorem on_mono {S T : Set J} (h : S ⊆ T) : On (κ := κ) S ≤ On T := StarAlgebra.adjoin_mono fun _ ⟨i, hi, m, e⟩ => ⟨i, h hi, m, e⟩

/-- A meeting of two records that are both here, or both elsewhere, does not lead out of here. -/
theorem a_meeting_stays {S : Set J} {i j : J} (ij : i ≠ j) (both : i ∈ S ↔ j ∈ S) (v : unitary (Matrix (κ × κ) (κ × κ) ℂ)) {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) : meeting i j ij v * x * meeting i j ij (star (v : Matrix (κ × κ) (κ × κ) ℂ)) ∈ On (κ := κ) S := by
  by_cases hi : i ∈ S
  · have t := two_records (κ := κ) i j ij (On S) (site_on hi) (site_on (both.mp hi))
    exact mul_mem (mul_mem (t _) hx) (t _)
  · have hj : j ∉ S := fun h => hi (both.mpr h)
    have out : ∀ k, k ∉ S → ∀ m, site k m ∈ StarSubalgebra.centralizer ℂ (On (κ := κ) S : Set (Matrix (J → κ) (J → κ) ℂ)) := fun k hk m => by
      refine (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g hg => ?_
      have : ∀ g ∈ On (κ := κ) S, g * site k m = site k m * g := fun g hg => hidden_from_all (Q := sites S) ((StarSubalgebra.mem_centralizer_iff ℂ).mpr fun q ⟨l, hl, m', e⟩ => by
        have kl : l ≠ k := fun h => hk (h ▸ hl)
        rw [e, site_star]; exact ⟨site_comm kl _ _, site_comm kl _ _⟩) hg
      exact ⟨this g hg, this _ (star_mem hg)⟩
    have t := two_records (κ := κ) i j ij _ (out i hi) (out j hj)
    have := ((StarSubalgebra.mem_centralizer_iff ℂ).mp (t v) x hx).1
    rw [← this, mul_assoc, ← map_mul, Unitary.mul_star_self_of_mem v.2, map_one, mul_one]
    exact hx

/-- If a record tells nothing, it can be left out: whatever does not disturb the record at `i` is about the others. -/
theorem leave_out [Nonempty κ] {S : Set J} {i : J} {x : Matrix (J → κ) (J → κ) ℂ} (hx : x ∈ On (κ := κ) S) (c : ∀ m, site i m * x = x * site i m) : x ∈ On (κ := κ) (S \ {i}) := by
  let e : κ → κ → Matrix (J → κ) (J → κ) ℂ := fun a b => site i (single a b 1)
  let part : κ → κ → Matrix (J → κ) (J → κ) ℂ → Matrix (J → κ) (J → κ) ℂ := fun a b x => ∑ c, e c a * x * e b c
  have ee : ∀ a b c d, e a b * e c d = if b = c then e a d else 0 := fun a b c d => by
    change site i _ * site i _ = _
    rw [site_mul]
    split_ifs with h
    · subst h; rw [single_mul_single_same, mul_one]
    · rw [single_mul_single_of_ne _ _ _ _ h]; ext f g; simp [site]
  have all : ∑ c, e c c = 1 := by
    rw [← site_sum, ← site_one i]; congr 1
    ext a b
    rw [Matrix.sum_apply, Finset.sum_eq_single a (fun c _ hc => by rw [single_apply_of_row_ne hc]) (by simp)]
    simp [single_apply, Matrix.one_apply]
  have key : ∀ a b, part a b x ∈ On (κ := κ) (S \ {i}) := by
    clear c
    induction hx using StarAlgebra.adjoin_induction with
    | mem x hx =>
      obtain ⟨j, hj, m, rfl⟩ := hx
      intro a b
      by_cases ji : j = i
      · subst ji
        have : part a b (site j m) = m a b • 1 := by
          rw [← all, Finset.smul_sum]
          refine Finset.sum_congr rfl fun c _ => ?_
          change site j _ * site j _ * site j _ = m a b • site j _
          rw [site_mul, site_mul, ← site_smul]; congr 1
          ext f g
          simp [Matrix.mul_apply, single_apply, ite_and, Finset.sum_ite_eq, mul_comm]
          split_ifs <;> rfl
        rw [this]; exact SMulMemClass.smul_mem _ (one_mem _)
      · have : part a b (site j m) = (if a = b then (1 : ℂ) else 0) • site j m := by
          have : ∀ c, e c a * site j m * e b c = (if a = b then (1 : ℂ) else 0) • (e c c * site j m) := fun c => by
            rw [mul_assoc, show site j m * e b c = e b c * site j m from site_comm ji _ _, ← mul_assoc, ee]
            split_ifs <;> simp
          change ∑ c, _ = _
          rw [Finset.sum_congr rfl fun c _ => this c, ← Finset.smul_sum, ← Finset.sum_mul, all, one_mul]
        rw [this]; exact SMulMemClass.smul_mem _ (site_on (S := S \ {i}) ⟨hj, ji⟩ m)
    | algebraMap r =>
      intro a b
      have : part a b (algebraMap ℂ _ r) = (if a = b then r else 0) • 1 := by
        rw [← all, Finset.smul_sum]
        refine Finset.sum_congr rfl fun c _ => ?_
        rw [Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one, smul_mul_assoc, ee]
        split_ifs <;> simp
      rw [this]; exact SMulMemClass.smul_mem _ (one_mem _)
    | add x y _ _ ihx ihy =>
      intro a b
      have : part a b (x + y) = part a b x + part a b y := by simp only [part, mul_add, add_mul, Finset.sum_add_distrib]
      rw [this]; exact add_mem (ihx a b) (ihy a b)
    | mul x y _ _ ihx ihy =>
      intro a b
      have : part a b (x * y) = ∑ d, part a d x * part d b y := by
        have : ∀ d, part a d x * part d b y = ∑ c, e c a * x * e d d * y * e b c := fun d => by
          simp only [part, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl fun c _ => ?_
          rw [Finset.sum_eq_single c]
          · rw [show e c a * x * e d c * (e c d * y * e b c) = e c a * x * (e d c * e c d) * y * e b c by simp only [mul_assoc], ee, ite_eq_left rfl]
          · intro c' _ hc
            rw [show e c' a * x * e d c' * (e c d * y * e b c) = e c' a * x * (e d c' * e c d) * y * e b c by simp only [mul_assoc], ee, ite_eq_right hc]; simp
          · simp
        rw [Finset.sum_congr rfl fun d _ => this d, Finset.sum_comm]
        refine Finset.sum_congr rfl fun c _ => ?_
        rw [← Finset.sum_mul, ← Finset.sum_mul, ← Finset.mul_sum, all, mul_one]; simp only [mul_assoc]
      rw [this]; exact sum_mem fun d _ => mul_mem (ihx a d) (ihy d b)
    | star x _ ihx =>
      intro a b
      have : part a b (star x) = star (part b a x) := by
        have s : ∀ a b, star (e a b) = e b a := fun a b => by change star (site i _) = site i _; rw [site_star, star_eq_conjTranspose, conjTranspose_single, star_one]
        simp only [part, star_sum, star_mul, s, mul_assoc]
      rw [this]; exact star_mem (ihx b a)
  obtain ⟨a⟩ := ‹Nonempty κ›
  have : part a a x = x := by
    change ∑ c, e c a * x * e a c = x
    have : ∀ d, e d a * x * e a d = x * e d d := fun d => by rw [show e d a * x = x * e d a from c _, mul_assoc, ee, ite_eq_left rfl]
    rw [Finset.sum_congr rfl fun d _ => this d, ← Finset.mul_sum, all, mul_one]
  exact this ▸ key a a

/-- **Only the outside is hidden.** Whatever leaves every record in `S` alone is about the records outside `S`, and all of that does. -/
theorem only_the_outside_is_hidden [Nonempty κ] (S : Set J) (x : Matrix (J → κ) (J → κ) ℂ) : x ∈ Hidden (On (κ := κ) S : Set (Matrix (J → κ) (J → κ) ℂ)) ↔ x ∈ On (κ := κ) Sᶜ := by
  classical
  constructor
  · intro hx
    have c : ∀ i ∈ S, ∀ m, site i m * x = x * site i m := fun i hi m => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hx _ (site_on hi m)).1
    have all : ∀ F : Finset J, (∀ i ∈ F, i ∈ S) → x ∈ On (κ := κ) (F : Set J)ᶜ := fun F => by
      induction F using Finset.induction_on with
      | empty =>
        intro _
        have : On (κ := κ) ((∅ : Finset J) : Set J)ᶜ = ⊤ := (nothing_hidden_iff _).mpr fun h hh => only_the_trivial_is_hidden h fun i m => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hh (site i m) ⟨i, by simp, m, rfl⟩).1
        rw [this]; trivial
      | insert a F _ ih =>
        intro h
        have := leave_out (ih fun i hi => h i (Finset.mem_insert_of_mem hi)) (c a (h a (Finset.mem_insert_self a F)))
        refine on_mono (fun j hj => ?_) this
        simp only [Finset.coe_insert, Set.mem_compl_iff, Set.mem_insert_iff, not_or]
        exact ⟨hj.2, hj.1⟩
    have := all S.toFinset fun i hi => by simpa using hi
    simpa using this
  · intro hx
    refine (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g hg => ?_
    have out : ∀ g ∈ On (κ := κ) S, x ∈ Hidden {g} := fun g hg => by
      refine (StarAlgebra.adjoin_le (s := sites Sᶜ) fun q ⟨k, hk, m, e⟩ => ?_ : On (κ := κ) Sᶜ ≤ Hidden {g}) hx
      refine (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g' hg' => ?_
      rw [Set.mem_singleton_iff.mp hg']
      have : ∀ g ∈ On (κ := κ) S, g * q = q * g := fun g hg => hidden_from_all (Q := sites S) ((StarSubalgebra.mem_centralizer_iff ℂ).mpr fun q' ⟨l, hl, m', e'⟩ => by
        have kl : l ≠ k := fun h => hk (h ▸ hl)
        rw [e, e', site_star]; exact ⟨site_comm kl _ _, site_comm kl _ _⟩) hg
      exact ⟨this g hg, this _ (star_mem hg)⟩
    exact (StarSubalgebra.mem_centralizer_iff ℂ).mp (out g hg) g rfl

end On

/-! ## The ball in the round -/

section Round

variable {N : ℕ} [NeZero N] {κ : Type*} [Fintype κ] [DecidableEq κ]

variable (N) in
/-- The places `-h, …, h`, each with both its records. -/
def near (h : ℕ) : Set (ZMod N × Bool) := {i | ∃ a : ℤ, -h ≤ a ∧ a ≤ h ∧ i.1 = a}

variable (N) in
/-- The same, half a tick on: one record less at each end. -/
def half (h : ℕ) : Set (ZMod N × Bool) := {i | ∃ a : ℤ, (if i.2 then -h < a ∧ a ≤ h else -h ≤ a ∧ a < h) ∧ i.1 = a}

theorem near_half (h : ℕ) : near N h ⊆ half N (h + 1) := fun ⟨x, s⟩ ⟨a, h1, h2, e⟩ => ⟨a, by cases s <;> simp <;> omega, e⟩

theorem half_near (h : ℕ) : half N h ⊆ near N h := fun ⟨x, s⟩ ⟨a, h1, e⟩ => by
  cases s <;> simp at h1 <;> exact ⟨a, by omega, by omega, e⟩

theorem near_mono {h h' : ℕ} (le : h ≤ h') : near N h ⊆ near N h' := fun _ ⟨a, h1, h2, e⟩ => ⟨a, by omega, by omega, e⟩

/-- A round of meetings at the places does not lead out of `near`, and a round of meetings between them does not lead out of `half`. -/
theorem a_round_stays (o : List (ZMod N)) (h : ℕ) (u : ZMod N × Bool → unitary (Matrix (κ × κ) (κ × κ) ℂ)) :
    (∀ x ∈ On (κ := κ) (near N h), turn (link N κ) (o.map (·, false)) (fun l => u l) (fun l => star (u l : Matrix (κ × κ) (κ × κ) ℂ)) x ∈ On (κ := κ) (near N h)) ∧
    ∀ x ∈ On (κ := κ) (half N h), turn (link N κ) (o.map (·, true)) (fun l => u l) (fun l => star (u l : Matrix (κ × κ) (κ × κ) ℂ)) x ∈ On (κ := κ) (half N h) := by
  constructor
  · induction o with
    | nil => exact fun x hx => hx
    | cons y o ih => exact fun x hx => ih _ (a_meeting_stays (S := near N h) (i := (y, true)) (j := (y, false)) (by simp) Iff.rfl (u (y, false)) hx)
  · have b : ∀ y : ZMod N, (y, false) ∈ half N h ↔ (y + 1, true) ∈ half N h := fun y => by
      constructor
      · rintro ⟨a, h1, e⟩
        simp at h1
        exact ⟨a + 1, by simp; omega, by push_cast; exact congrArg (· + 1) e⟩
      · rintro ⟨a, h1, e⟩
        simp at h1
        exact ⟨a - 1, by simp; omega, by push_cast; exact eq_sub_of_add_eq e⟩
    induction o with
    | nil => exact fun x hx => hx
    | cons y o ih => exact fun x hx => ih _ (a_meeting_stays (S := half N h) (i := (y, false)) (j := (y + 1, true)) (by simp) (b y) (u (y, true)) hx)

/-- In one tick, forth or back, whatever happens at the meetings, the ball grows by one place at each side and no more. -/
theorem one_tick_one_place (u : ZMod N × Bool → unitary (Matrix (κ × κ) (κ × κ) ℂ)) (h : ℕ) {x : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ} (hx : x ∈ On (κ := κ) (near N h)) :
    tick (link N κ) (order N) u x ∈ On (κ := κ) (near N (h + 1)) ∧ back (link N κ) (order N) u x ∈ On (κ := κ) (near N (h + 1)) := by
  constructor
  · change turn (link N κ) (_ ++ _) _ _ x ∈ _
    rw [turn_append]
    exact on_mono (half_near _) ((a_round_stays _ _ u).2 _ (on_mono (near_half h) ((a_round_stays _ _ u).1 x hx)))
  · change turn (link N κ) (order N).reverse (fun l => ((star (u l) : unitary _) : Matrix (κ × κ) (κ × κ) ℂ)) (fun l => star ((star (u l) : unitary _) : Matrix (κ × κ) (κ × κ) ℂ)) x ∈ _
    rw [order, List.reverse_append, ← List.map_reverse, ← List.map_reverse, turn_append]
    exact (a_round_stays _ _ fun l => star (u l)).1 _ (on_mono (half_near _) ((a_round_stays _ _ fun l => star (u l)).2 _ (on_mono (near_half h) hx)))

/-- **My questions never leave the ball,** whatever happens at the meetings. -/
theorem my_questions_never_leave (u : ZMod N × Bool → unitary (Matrix (κ × κ) (κ × κ) ℂ)) (h : ℕ) : Note (link N κ) (order N) (here N κ) h u ⊆ On (κ := κ) (near N h) := by
  rintro x ⟨t, ht, q, ⟨s, m, rfl⟩, e⟩
  have z : site (0, s) m ∈ On (κ := κ) (near N 0) := site_on (S := near N 0) ⟨0, by simp, by simp, by simp⟩ m
  have f : ∀ t, (tick (link N κ) (order N) u)^[t] (site (0, s) m) ∈ On (κ := κ) (near N t) := fun t => by
    induction t with
    | zero => exact z
    | succ t ih => rw [Function.iterate_succ_apply']; exact (one_tick_one_place u t ih).1
  have b : ∀ t, (back (link N κ) (order N) u)^[t] (site (0, s) m) ∈ On (κ := κ) (near N t) := fun t => by
    induction t with
    | zero => exact z
    | succ t ih => rw [Function.iterate_succ_apply']; exact (one_tick_one_place u t ih).2
  rcases e with rfl | rfl
  · exact on_mono (near_mono ht) (f t)
  · exact on_mono (near_mono ht) (b t)

/-- **In light they fill it.** -/
theorem in_light_they_fill_the_ball (h : ℕ) : Asked (Note (link N κ) (order N) (here N κ) h fun _ => pass) = On (κ := κ) (near N h) := by
  refine le_antisymm (StarAlgebra.adjoin_le (my_questions_never_leave _ h)) (StarAlgebra.adjoin_le (s := sites (near N h)) ?_)
  have b : ∀ (i : ZMod N × Bool) (m : Matrix κ κ ℂ), back (link N κ) (order N) (fun _ => pass) (site (goes i) m) = site i m := fun i m => by
    rw [← light_goes]; exact back_undoes _ _ _ _
  have r : ∀ (t : ℕ) (m : Matrix κ κ ℂ), (back (link N κ) (order N) fun _ => pass)^[t] (site (0, true) m) = site (-(t : ZMod N), true) m := fun t m => by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Function.iterate_succ_apply', ih, ← b (-((t + 1 : ℕ) : ZMod N), true)]
      congr 2; simp only [goes]; congr 1; push_cast; ring
  have l : ∀ (t : ℕ) (m : Matrix κ κ ℂ), (back (link N κ) (order N) fun _ => pass)^[t] (site (0, false) m) = site ((t : ZMod N), false) m := fun t m => by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Function.iterate_succ_apply', ih, ← b (((t + 1 : ℕ) : ZMod N), false)]
      congr 2; simp only [goes]; congr 1; push_cast; ring
  rintro _ ⟨⟨x, s⟩, ⟨a, h1, h2, e⟩, m, rfl⟩
  change x = a at e
  refine StarAlgebra.subset_adjoin ℂ _ ?_
  rcases le_total 0 a with a0 | a0
  · obtain ⟨t, rfl⟩ := Int.eq_ofNat_of_zero_le a0
    rw [Int.cast_natCast] at e
    cases s
    · exact ⟨t, by omega, site (0, false) m, ⟨false, m, rfl⟩, Or.inr (by rw [l, e])⟩
    · exact ⟨t, by omega, site (0, true) m, ⟨true, m, rfl⟩, Or.inl (by rw [e]; exact (light_to_the_right t m).symm)⟩
  · obtain ⟨t, ht⟩ := Int.eq_ofNat_of_zero_le (neg_nonneg.mpr a0)
    have e' : x = -(t : ZMod N) := by rw [e, ← Int.cast_natCast, ← ht]; push_cast; ring
    cases s
    · exact ⟨t, by omega, site (0, false) m, ⟨false, m, rfl⟩, Or.inl (by rw [e']; exact (light_to_the_left t m).symm)⟩
    · exact ⟨t, by omega, site (0, true) m, ⟨true, m, rfl⟩, Or.inr (by rw [r, e'])⟩

/-- **In almost every web, however large, my own line asks the whole ball and nothing else.** Whatever may happen at each meeting: the webs in which it is so lie all round each of them, and as near as you like to every web. -/
theorem in_almost_every_larger_web (h : ℕ) :
    IsOpen {u | Asked (Note (link N κ) (order N) (here N κ) h u) = On (κ := κ) (near N h)} ∧ Dense {u | Asked (Note (link N κ) (order N) (here N κ) h u) = On (κ := κ) (near N h)} :=
  ⟨near_it (asks_smooth (link N κ) (order N) (here N κ) h) (asks_range (link N κ) (order N) (here N κ) h) fun u => my_questions_never_leave u h,
    almost_every (asks_smooth (link N κ) (order N) (here N κ) h) (asks_range (link N κ) (order N) (here N κ) h) (fun u => my_questions_never_leave u h) (fun _ => pass) (in_light_they_fill_the_ball h)⟩

/-- **So only the outside is left for others.** In such a web the room that I leave for others in a note is just what can be asked outside the ball. -/
theorem the_outside_is_for_others [Nonempty κ] {h : ℕ} {u : ZMod N × Bool → unitary (Matrix (κ × κ) (κ × κ) ℂ)} (fills : Asked (Note (link N κ) (order N) (here N κ) h u) = On (κ := κ) (near N h)) (x : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ) :
    x ∈ Reconstruction.Rest (mine (Note (link N κ) (order N) (here N κ) h u)) ↔ x ∈ On (κ := κ) (near N h)ᶜ := by
  rw [← only_the_outside_is_hidden, ← fills, Reconstruction.mem_rest]
  exact ⟨fun c => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun g (hg : g ∈ Asked (Note (link N κ) (order N) (here N κ) h u)) => ⟨c g hg, c _ (star_mem hg)⟩, fun hx g hg => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hx g hg).1⟩

/-- **The ball of a moment.** Let a note last from the tick `-h` to the tick `h` and no longer. A place belongs to the ball exactly if its echo, sent and heard at ticks equally far from the middle, goes out and is back within the one note: exactly if I cannot tell it from myself. -/
theorem the_ball_of_a_moment {Note' : Type*} {note : ℝ → Note'} {a b c d : ℝ} {i : Note'} (m : Moment.IsMoment note a b i c d) {h : ℕ} (ends : d < h + 1) (all : ∀ t : ℤ, -h ≤ t → t ≤ h → (t : ℝ) ∈ Set.Icc a b ∧ note t = i) (x : ZMod N) (s : Bool) :
    (x, s) ∈ near N h ↔ ∃ t : ℤ, x = t ∧ ((-|t| : ℤ) : ℝ) ∈ Moment.during note a b i ∧ ((|t| : ℤ) : ℝ) ∈ Moment.during note a b i := by
  constructor
  · rintro ⟨t, h1, h2, e⟩
    have ht : |t| ≤ h := abs_le.mpr ⟨h1, h2⟩
    have := abs_nonneg t
    exact ⟨t, e, all _ (by omega) (by omega), all _ (by omega) ht⟩
  · rintro ⟨t, e, -, h2⟩
    have : ((|t| : ℤ) : ℝ) < h + 1 := (m.ends.1 h2).trans_lt ends
    have : |t| < h + 1 := by exact_mod_cast this
    have := abs_le.mp (Int.lt_add_one_iff.mp this)
    exact ⟨t, this.1, this.2, e⟩

end Round

end InsideKernel.Larger