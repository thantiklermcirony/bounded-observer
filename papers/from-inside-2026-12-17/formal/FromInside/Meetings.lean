import FromInside.Almost

/-!
# A web of meetings

A round of `N` places. At each place there are two records, one on its way to the right and one on its way to the left. In each tick the two records at a place meet, and then each meets its next neighbour from the other side. What happens at a meeting may be anything: it is a *link* of two records.

* In the web of light the two pass each other and nothing else happens. There everything that comes by can be asked at my own place, and what comes by within the note is the whole round (`in_light_I_can_ask_everything`).
* So in almost every web of meetings I can ask everything: the links for which something stays hidden are never a whole neighbourhood (`in_almost_every_web_of_meetings`).
* The same light, and a looker who is alike on both sides: they never learn from which side it came (`the_same_light_and_a_looker_alike_on_both_sides`). So it takes some lopsidedness in the looker or in the web.
* What happens at a place that I cannot tell from myself while a note lasts can be asked on my own line, in light (`what_happens_here_can_be_asked`).
* What is hidden from me is just the room that I leave for others (`hidden_is_room_for_others`). Where I can ask everything, nobody else fits in (`nobody_else_fits_in_here`).

**What is not shown.** The second point is said here for a note as long as the round. For a ball within a larger web it is in `Larger.lean`. And *can be asked* is said of all that can be made out of my questions, as if the same moment could be had again and again. It does not say how much of it one note can hold: that is much less.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator

namespace InsideKernel.Meetings

open MyLine Almost

section Places

variable {J κ : Type*} [Fintype J] [DecidableEq J] [Fintype κ] [DecidableEq κ]

/-- A question to the single record at place `i`. -/
def site (i : J) (m : Matrix κ κ ℂ) : Matrix (J → κ) (J → κ) ℂ := of fun f g => if ∀ j, j ≠ i → f j = g j then m (f i) (g i) else 0

/-- The records change places. -/
def roll (π : Equiv.Perm J) : Matrix (J → κ) (J → κ) ℂ := of fun f g => if g = f ∘ π then 1 else 0

theorem roll_mul (π : Equiv.Perm J) (x : Matrix (J → κ) (J → κ) ℂ) (f g : J → κ) : (roll π * x : Matrix (J → κ) (J → κ) ℂ) f g = x (f ∘ π) g := by
  rw [Matrix.mul_apply, Finset.sum_eq_single (f ∘ π) (fun e _ he => by simp [roll, he]) (by simp)]; simp [roll]

theorem mul_roll (π : Equiv.Perm J) (x : Matrix (J → κ) (J → κ) ℂ) (f g : J → κ) : (x * star (roll π) : Matrix (J → κ) (J → κ) ℂ) f g = x f (g ∘ π) := by
  rw [Matrix.mul_apply, Finset.sum_eq_single (g ∘ π) (fun e _ he => by simp [roll, star_apply, he]) (by simp)]; simp [roll, star_apply]

/-- A question to one record becomes the same question to the record that came there. -/
theorem roll_site (π : Equiv.Perm J) (i : J) (m : Matrix κ κ ℂ) : roll π * site i m * star (roll π) = site (π i) m := by
  ext f g
  rw [mul_roll, roll_mul]
  have : (∀ j, j ≠ i → (f ∘ π) j = (g ∘ π) j) ↔ ∀ j, j ≠ π i → f j = g j :=
    ⟨fun h j hj => by simpa using h (π.symm j) (fun e => hj (by rw [← e, Equiv.apply_symm_apply])), fun h j hj => h (π j) (fun e => hj (π.injective e))⟩
  simp only [site, of_apply]
  exact if_congr this rfl rfl

/-- **Single questions make up everything:** whatever leaves each single record alone is trivial. -/
theorem only_the_trivial_is_hidden (h : Matrix (J → κ) (J → κ) ℂ) (c : ∀ i m, site i m * h = h * site i m) : ∃ z : ℂ, h = z • (1 : Matrix (J → κ) (J → κ) ℂ) := by
  have right : ∀ i a b f g, (h * site i (single a b 1)) f g = if b = g i then h f (Function.update g i a) else 0 := fun i a b f g => by
    rw [Matrix.mul_apply, Finset.sum_eq_single (Function.update g i a)]
    · have : ∀ j, j ≠ i → Function.update g i a j = g j := fun j hj => Function.update_of_ne hj _ _
      simp only [site, of_apply, ite_eq_left this, Function.update_self, single_apply, true_and]
      split_ifs <;> simp
    · intro e _ he
      simp only [site, of_apply, single_apply]
      split_ifs with h1 h2
      · exact absurd (funext fun j => by by_cases hj : j = i; · subst hj; rw [Function.update_self, h2.1]
                                         · rw [Function.update_of_ne hj, h1 j hj]) he
      · rw [mul_zero]
      · rw [mul_zero]
    · simp
  have left : ∀ i a b f g, (site i (single a b 1) * h) f g = if a = f i then h (Function.update f i b) g else 0 := fun i a b f g => by
    rw [Matrix.mul_apply, Finset.sum_eq_single (Function.update f i b)]
    · have : ∀ j, j ≠ i → f j = Function.update f i b j := fun j hj => (Function.update_of_ne hj _ _).symm
      simp only [site, of_apply, ite_eq_left this, Function.update_self, single_apply, and_true]
      split_ifs <;> simp
    · intro e _ he
      simp only [site, of_apply, single_apply]
      split_ifs with h1 h2
      · exact absurd (funext fun j => by by_cases hj : j = i; · subst hj; rw [Function.update_self, h2.2]
                                         · rw [Function.update_of_ne hj, h1 j hj]) he
      · rw [zero_mul]
      · rw [zero_mul]
    · simp
  have key : ∀ i a b f g, (if a = f i then h (Function.update f i b) g else 0) = if b = g i then h f (Function.update g i a) else 0 := fun i a b f g => by
    rw [← left, ← right, c]
  have off : ∀ f g, f ≠ g → h f g = 0 := fun f g ne => by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp ne
    have := key i (g i) (g i) f g
    rw [ite_eq_right (Ne.symm hi), ite_eq_left rfl, Function.update_eq_self] at this
    exact this.symm
  have one : ∀ i b f, h (Function.update f i b) (Function.update f i b) = h f f := fun i b f => by
    have := key i (f i) b f (Function.update f i b)
    rwa [ite_eq_left rfl, Function.update_self, ite_eq_left rfl, Function.update_idem, Function.update_eq_self] at this
  have all : ∀ f g : J → κ, h f f = h g g := fun f g => by
    have : ∀ S : Finset J, h (fun j => if j ∈ S then f j else g j) (fun j => if j ∈ S then f j else g j) = h g g := fun S => by
      induction S using Finset.induction_on with
      | empty => simp
      | insert a S ha ih =>
        have : (fun j => if j ∈ insert a S then f j else g j) = Function.update (fun j => if j ∈ S then f j else g j) a (f a) := funext fun j => by
          by_cases hj : j = a
          · subst hj; simp
          · simp [hj, Function.update_of_ne hj]
        rw [this]; exact (one a (f a) _).trans ih
    simpa using this Finset.univ
  rcases isEmpty_or_nonempty (J → κ) with e | ⟨⟨o⟩⟩
  · exact ⟨0, by ext f; exact e.elim f⟩
  · refine ⟨h o o, ?_⟩
    ext f g
    rw [Matrix.smul_apply, smul_eq_mul]
    by_cases fg : f = g
    · subst fg; rw [Matrix.one_apply_eq, mul_one]; exact all f o
    · rw [Matrix.one_apply_ne fg, mul_zero]; exact off f g fg

/-- What happens at the meeting of the records at `i` and `j`, told in the whole room. -/
def meeting (i j : J) (ij : i ≠ j) : Matrix (κ × κ) (κ × κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ where
  toFun x := of fun f g => if ∀ l, l ≠ i → l ≠ j → f l = g l then x (f i, f j) (g i, g j) else 0
  map_one' := by
    ext f g
    by_cases fg : f = g
    · subst fg; simp
    · rw [Matrix.one_apply_ne fg, of_apply]
      split_ifs with h
      · refine Matrix.one_apply_ne fun e => fg (funext fun l => ?_)
        by_cases li : l = i
        · rw [li]; exact congrArg Prod.fst e
        · by_cases lj : l = j
          · rw [lj]; exact congrArg Prod.snd e
          · exact h l li lj
      · rfl
  map_mul' x y := by
    ext f g
    let up : κ × κ → J → κ := fun p => Function.update (Function.update g i p.1) j p.2
    have ui : ∀ p, up p i = p.1 := fun p => by simp [up, Function.update_of_ne ij]
    have uj : ∀ p, up p j = p.2 := fun p => by simp [up]
    have ul : ∀ p l, l ≠ i → l ≠ j → up p l = g l := fun p l li lj => by simp [up, Function.update_of_ne li, Function.update_of_ne lj]
    rw [Matrix.mul_apply]
    simp only [of_apply]
    rw [← Fintype.sum_of_injective up (fun p q h => Prod.ext (by rw [← ui p, ← ui q, h]) (by rw [← uj p, ← uj q, h]))
      (fun p => (if ∀ l, l ≠ i → l ≠ j → f l = up p l then x (f i, f j) (up p i, up p j) else 0) * (if ∀ l, l ≠ i → l ≠ j → up p l = g l then y (up p i, up p j) (g i, g j) else 0))
      _ (fun e he => ?_) (fun p => rfl)]
    · have e1 : ∀ p, (∀ l, l ≠ i → l ≠ j → up p l = g l) := ul
      have e2 : ∀ p, (∀ l, l ≠ i → l ≠ j → f l = up p l) ↔ ∀ l, l ≠ i → l ≠ j → f l = g l := fun p => forall₃_congr fun l li lj => by rw [ul p l li lj]
      simp only [e2, ite_eq_left (e1 _), ui, uj, Prod.mk.eta]
      split_ifs
      · rw [Matrix.mul_apply]
      · simp
    · by_cases h : ∀ l, l ≠ i → l ≠ j → e l = g l
      · refine absurd ⟨(e i, e j), funext fun l => ?_⟩ he
        by_cases li : l = i
        · rw [li, ui]
        · by_cases lj : l = j
          · rw [lj, uj]
          · rw [ul _ l li lj, h l li lj]
      · rw [ite_eq_right h, mul_zero]
  map_zero' := by ext f g; simp
  map_add' x y := by ext f g; simp only [of_apply, Matrix.add_apply]; split_ifs <;> simp
  commutes' r := by
    ext f g
    rw [Algebra.algebraMap_eq_smul_one, Algebra.algebraMap_eq_smul_one]
    by_cases fg : f = g
    · subst fg; simp
    · rw [Matrix.smul_apply, Matrix.one_apply_ne fg, smul_zero, of_apply]
      split_ifs with h
      · rw [Matrix.smul_apply, Matrix.one_apply_ne, smul_zero]
        refine fun e => fg (funext fun l => ?_)
        by_cases li : l = i
        · rw [li]; exact congrArg Prod.fst e
        · by_cases lj : l = j
          · rw [lj]; exact congrArg Prod.snd e
          · exact h l li lj
      · rfl
  map_star' x := by
    ext f g
    simp only [of_apply, star_apply]
    have : (∀ l, l ≠ i → l ≠ j → f l = g l) ↔ ∀ l, l ≠ i → l ≠ j → g l = f l := forall₃_congr fun l _ _ => eq_comm
    rw [if_congr this rfl rfl]
    split_ifs <;> simp

/-- The two pass each other, and nothing else happens. -/
def pass : unitary (Matrix (κ × κ) (κ × κ) ℂ) := ⟨of fun p q => if q = p.swap then 1 else 0, by
  have s : star (of fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0) = of fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0 := by
    ext p q
    rw [star_apply, of_apply, of_apply, apply_ite star, star_one, star_zero]
    exact if_congr ⟨fun h => by rw [h, Prod.swap_swap], fun h => by rw [h, Prod.swap_swap]⟩ rfl rfl
  have t : (of fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0) * (of fun p q : κ × κ => if q = p.swap then (1 : ℂ) else 0) = 1 := by
    ext p q
    rw [Matrix.mul_apply, Finset.sum_eq_single p.swap (fun e _ he => by simp [he]) (by simp)]
    simp [Matrix.one_apply, eq_comm]
  rw [Unitary.mem_iff, s]; exact ⟨t, t⟩⟩

theorem meeting_pass (i j : J) (ij : i ≠ j) : meeting (κ := κ) i j ij (pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = roll (Equiv.swap i j) := by
  ext f g
  change (if ∀ l, l ≠ i → l ≠ j → f l = g l then (if (g i, g j) = (f i, f j).swap then (1 : ℂ) else 0) else 0) = if g = f ∘ Equiv.swap i j then 1 else 0
  by_cases h : g = f ∘ Equiv.swap i j
  · rw [ite_eq_left h, ite_eq_left, ite_eq_left]
    · rw [h]; simp
    · intro l li lj; rw [h, Function.comp_apply, Equiv.swap_apply_of_ne_of_ne li lj]
  · rw [ite_eq_right h]
    split_ifs with h1 h2
    · refine absurd (funext fun l => ?_) h
      by_cases li : l = i
      · rw [li, Function.comp_apply, Equiv.swap_apply_left]; exact congrArg Prod.fst h2
      · by_cases lj : l = j
        · rw [lj, Function.comp_apply, Equiv.swap_apply_right]; exact congrArg Prod.snd h2
        · rw [Function.comp_apply, Equiv.swap_apply_of_ne_of_ne li lj, h1 l li lj]
    · rfl
    · rfl

/-- The whole web with its records at other places. -/
def reroll (π : Equiv.Perm J) : Matrix (J → κ) (J → κ) ℂ →⋆ₐ[ℂ] Matrix (J → κ) (J → κ) ℂ where
  toFun x := of fun f g => x (f ∘ π) (g ∘ π)
  map_one' := by ext f g; simp only [of_apply, Matrix.one_apply, π.surjective.injective_comp_right.eq_iff]
  map_mul' x y := by
    ext f g
    simp only [of_apply, Matrix.mul_apply]
    exact (Equiv.sum_comp (Equiv.arrowCongr π.symm (Equiv.refl κ)) fun e => x (f ∘ π) e * y e (g ∘ π)).symm
  map_zero' := rfl
  map_add' _ _ := rfl
  commutes' r := by ext f g; simp only [of_apply, Algebra.algebraMap_eq_smul_one, Matrix.smul_apply, Matrix.one_apply, π.surjective.injective_comp_right.eq_iff]
  map_star' _ := rfl

theorem reroll_site (π : Equiv.Perm J) (i : J) (m : Matrix κ κ ℂ) : reroll π (site i m) = site (π i) m := by
  rw [← roll_site]; ext f g; rw [mul_roll, roll_mul]; rfl

end Places

/-! ## The round -/

section Round

variable (N : ℕ) [NeZero N] (κ : Type*) [Fintype κ] [DecidableEq κ]

/-- The links: `(x, false)` is where the two records at the place `x` meet, and `(x, true)` is where one of them meets the next from the other side. The spots: `(x, true)` is on its way to the right, `(x, false)` to the left. -/
noncomputable def link : ZMod N × Bool → Matrix (κ × κ) (κ × κ) ℂ →⋆ₐ[ℂ] Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ
  | (x, false) => meeting (x, true) (x, false) (by simp)
  | (x, true) => meeting (x, false) (x + 1, true) (by simp)

/-- First the meetings at the places, then those between them. -/
noncomputable def order : List (ZMod N × Bool) := (Finset.univ : Finset (ZMod N)).toList.map (·, false) ++ (Finset.univ : Finset (ZMod N)).toList.map (·, true)

/-- One tick of a web of meetings, in which `u l` happens at the link `l`. -/
noncomputable abbrev web (u : ZMod N × Bool → unitary (Matrix (κ × κ) (κ × κ) ℂ)) := tick (link N κ) (order N) u

/-- The web of light: all pass each other. -/
noncomputable abbrev light := web N κ fun _ => pass

/-- What I can ask in a moment at my own place. -/
def here : Set (Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ) := {q | ∃ s m, q = site (0, s) m}

variable {N κ}

/-- If pairs change places one after another, each of them once, then in the end just these have changed. -/
theorem each_once {X J : Type*} [DecidableEq X] [DecidableEq J] (a b : X → J) (ha : Function.Injective a) (hb : Function.Injective b) (ab : ∀ x y, a x ≠ b y) (l : List X) (nd : l.Nodup) (y : X) :
    l.foldl (fun j x => Equiv.swap (a x) (b x) j) (a y) = (if y ∈ l then b y else a y) ∧ l.foldl (fun j x => Equiv.swap (a x) (b x) j) (b y) = if y ∈ l then a y else b y := by
  induction l generalizing y with
  | nil => simp
  | cons x l ih =>
    obtain ⟨hx, nd'⟩ := List.nodup_cons.mp nd
    rw [List.foldl_cons, List.foldl_cons]
    by_cases yx : y = x
    · subst yx
      rw [Equiv.swap_apply_left, Equiv.swap_apply_right, (ih nd' y).1, (ih nd' y).2]
      simp [hx]
    · rw [Equiv.swap_apply_of_ne_of_ne (ha.ne yx) (ab y x), Equiv.swap_apply_of_ne_of_ne (ab x y).symm (hb.ne yx), (ih nd' y).1, (ih nd' y).2]
      simp [yx]

/-- Where light goes in one tick. -/
def goes : ZMod N × Bool → ZMod N × Bool
  | (x, true) => (x + 1, true)
  | (x, false) => (x - 1, false)

/-- **In light, each question moves on by one place in each tick.** -/
theorem light_goes (i : ZMod N × Bool) (m : Matrix κ κ ℂ) : light N κ (site i m) = site (goes i) m := by
  let carry : ZMod N × Bool → Equiv.Perm (ZMod N × Bool) := fun l => match l with
    | (x, false) => Equiv.swap (x, true) (x, false)
    | (x, true) => Equiv.swap (x, false) (x + 1, true)
  have lc : ∀ l, link N κ l (pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) = roll (carry l) := fun ⟨x, s⟩ => by
    cases s
    · exact meeting_pass (x, true) (x, false) (by simp)
    · exact meeting_pass (x, false) (x + 1, true) (by simp)
  have fold : ∀ (o : List (ZMod N × Bool)) (i : ZMod N × Bool), turn (link N κ) o (fun _ => ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) (fun _ => star ((pass : unitary (Matrix (κ × κ) (κ × κ) ℂ)) : Matrix (κ × κ) (κ × κ) ℂ)) (site i m) = site (o.foldl (fun j l => carry l j) i) m := fun o => by
    induction o with
    | nil => intro i; rfl
    | cons l o ih => intro i; rw [turn_cons, map_star, lc, roll_site, ih]; rfl
  change turn (link N κ) (order N) _ _ (site i m) = _
  rw [fold]
  congr 1
  have nd := (Finset.univ : Finset (ZMod N)).nodup_toList
  have A := each_once (fun x : ZMod N => (x, true)) (fun x => (x, false)) (fun x y h => congrArg Prod.fst h) (fun x y h => congrArg Prod.fst h) (fun x y h => by simpa using congrArg Prod.snd h) _ nd
  have B := each_once (fun x : ZMod N => (x, false)) (fun x => (x + 1, true)) (fun x y h => congrArg Prod.fst h) (fun x y h => add_right_cancel (congrArg Prod.fst h)) (fun x y h => by simpa using congrArg Prod.snd h) _ nd
  simp only [Finset.mem_toList, Finset.mem_univ, ite_true] at A B
  rw [order, List.foldl_append, List.foldl_map, List.foldl_map]
  obtain ⟨x, s⟩ := i
  cases s
  · change List.foldl (fun j y => Equiv.swap (y, false) (y + 1, true) j) (List.foldl (fun j y => Equiv.swap (y, true) (y, false) j) (x, false) _) _ = (x - 1, false)
    have := (B (x - 1)).2
    rw [sub_add_cancel] at this
    rw [(A x).2, this]
  · change List.foldl (fun j y => Equiv.swap (y, false) (y + 1, true) j) (List.foldl (fun j y => Equiv.swap (y, true) (y, false) j) (x, true) _) _ = (x + 1, true)
    rw [(A x).1, (B x).1]

/-- What goes to the right and passes me at the tick `t`. -/
theorem light_to_the_right (t : ℕ) (m : Matrix κ κ ℂ) : (light N κ)^[t] (site (0, true) m) = site ((t : ZMod N), true) m := by
  induction t with
  | zero => simp
  | succ t ih => rw [Function.iterate_succ_apply', ih, light_goes]; simp [goes]

/-- What goes to the left and passes me at the tick `t`. -/
theorem light_to_the_left (t : ℕ) (m : Matrix κ κ ℂ) : (light N κ)^[t] (site (0, false) m) = site (-(t : ZMod N), false) m := by
  induction t with
  | zero => simp
  | succ t ih => rw [Function.iterate_succ_apply', ih, light_goes]; simp only [goes]; congr 2; push_cast; ring

/-- Whatever may be asked of two records together is made of questions to each. -/
theorem two_records {J : Type*} [Fintype J] [DecidableEq J] (i j : J) (ij : i ≠ j) (B : StarSubalgebra ℂ (Matrix (J → κ) (J → κ) ℂ)) (hi : ∀ m, site i m ∈ B) (hj : ∀ m, site j m ∈ B) (x : Matrix (κ × κ) (κ × κ) ℂ) : meeting i j ij x ∈ B := by
  have one : ∀ p q : κ × κ, meeting i j ij (single p q 1) = site i (single p.1 q.1 1) * site j (single p.2 q.2 1) := fun p q => by
    ext f g
    have e : ∀ l, l ≠ j → Function.update g j (f j) l = g l := fun l hl => Function.update_of_ne hl _ _
    rw [Matrix.mul_apply, Finset.sum_eq_single (Function.update g j (f j)) ?_ (by simp)]
    · change (if ∀ l, l ≠ i → l ≠ j → f l = g l then single p q (1 : ℂ) (f i, f j) (g i, g j) else 0) = _
      have h1 : (∀ l, l ≠ i → f l = Function.update g j (f j) l) ↔ ∀ l, l ≠ i → l ≠ j → f l = g l := forall₂_congr fun l _ => by
        by_cases lj : l = j
        · subst lj; simp
        · rw [e l lj]; simp [lj]
      simp only [site, of_apply, h1, ite_eq_left e, e i ij, Function.update_self, single_apply, Prod.ext_iff]
      split_ifs <;> simp_all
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
  rw [matrix_eq_sum_single x, map_sum]
  refine sum_mem fun p _ => ?_
  rw [map_sum]
  refine sum_mem fun q _ => ?_
  rw [show single p q (x p q) = x p q • single p q (1 : ℂ) by rw [smul_single, smul_eq_mul, mul_one], map_smul, one]
  exact SMulMemClass.smul_mem _ (mul_mem (hi _) (hj _))

/-- **What happens here can be asked, in light.** Let a note last from `c` to `d`, and let me ask at my own place at each tick `0, …, k` of it. Take any meeting in the round: the echo of it goes out at the tick `p` and is back at the tick `q`. If I have the same note at both, so that I cannot tell the place from myself, then whatever may be asked of the two that meet there I can ask on my own line. -/
theorem what_happens_here_can_be_asked {Note : Type*} {note : ℝ → Note} {a b c d : ℝ} {i : Note} (m : Moment.IsMoment note a b i c d) {k p q : ℕ} (ticks : d < k + 1)
    (out : (p : ℝ) ∈ Set.Icc a b ∧ note p = i) (back : (q : ℝ) ∈ Set.Icc a b ∧ note q = i) (x : Matrix (κ × κ) (κ × κ) ℂ) :
    meeting ((p : ZMod N), true) (-(q : ZMod N), false) (by simp) x ∈ Asked (Line (light N κ) (here N κ) k) := by
  have le : ∀ r : ℕ, (r : ℝ) ∈ Set.Icc a b ∧ note r = i → r ≤ k := fun r hr => by
    have : (r : ℝ) < k + 1 := (m.ends.1 hr).trans_lt ticks
    exact Nat.lt_succ_iff.mp (by exact_mod_cast this)
  refine two_records _ _ _ _ (fun z => ?_) (fun z => ?_) x
  · exact StarAlgebra.subset_adjoin ℂ _ ⟨p, le p out, site (0, true) z, ⟨true, z, rfl⟩, (light_to_the_right p z).symm⟩
  · exact StarAlgebra.subset_adjoin ℂ _ ⟨q, le q back, site (0, false) z, ⟨false, z, rfl⟩, (light_to_the_left q z).symm⟩

/-- **In light I can ask everything.** Let the note last until what went out on one side could have come round (`N` ticks). Then all that is in the round can be asked at my own place. -/
theorem in_light_I_can_ask_everything (k : ℕ) (long : N ≤ k + 1) : Asked (Line (light N κ) (here N κ) k) = ⊤ := by
  refine (nothing_hidden_iff _).mpr fun h hh => only_the_trivial_is_hidden h fun i m => ?_
  refine ((StarSubalgebra.mem_centralizer_iff ℂ).mp hh (site i m) ?_).1
  obtain ⟨x, s⟩ := i
  cases s
  · exact ⟨(-x).val, by have := ZMod.val_lt (-x); omega, site (0, false) m, ⟨false, m, rfl⟩, by rw [light_to_the_left, ZMod.natCast_zmod_val, neg_neg]⟩
  · exact ⟨x.val, by have := ZMod.val_lt x; omega, site (0, true) m, ⟨true, m, rfl⟩, by rw [light_to_the_right, ZMod.natCast_zmod_val]⟩

/-- **In almost every web of meetings I can ask everything.** Whatever may happen at each meeting: the webs in which nothing in the round stays hidden from my own place are all round each of them, and as near as you like to every web. -/
theorem in_almost_every_web_of_meetings (k : ℕ) (long : N ≤ k + 1) :
    IsOpen {u | Asked (Line (web N κ u) (here N κ) k) = ⊤} ∧ Dense {u | Asked (Line (web N κ u) (here N κ) k) = ⊤} :=
  ⟨near_it_all_the_same (link N κ) (order N) (here N κ) k, almost_every_web (link N κ) (order N) (here N κ) k (fun _ => pass) (in_light_I_can_ask_everything k long)⟩

variable (N κ) in
/-- The mirror: left for right, and what went to the right now goes to the left. -/
def mirror : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ →⋆ₐ[ℂ] Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ :=
  reroll (Function.Involutive.toPerm (fun i : ZMod N × Bool => (-i.1, !i.2)) fun i => by simp)

theorem light_is_alike_on_both_sides (x : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ) : mirror N κ (light N κ x) = light N κ (mirror N κ x) := by
  have all : StarAlgebra.adjoin ℂ {q : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ | ∃ i m, q = site i m} = ⊤ :=
    (nothing_hidden_iff _).mpr fun h hh => only_the_trivial_is_hidden h fun i m => ((StarSubalgebra.mem_centralizer_iff ℂ).mp hh (site i m) ⟨i, m, rfl⟩).1
  have : (mirror N κ).comp (light N κ) = (light N κ).comp (mirror N κ) := StarAlgHom.ext_of_adjoin_eq_top all fun q ⟨i, m, hq⟩ => by
    rw [hq, StarAlgHom.comp_apply, StarAlgHom.comp_apply, light_goes, mirror, reroll_site, reroll_site, light_goes]
    congr 1
    obtain ⟨x, s⟩ := i
    cases s
    · change (-(x - 1), true) = (-x + 1, true); congr 1; ring
    · change (-(x + 1), false) = (-x - 1, false); congr 1; ring
  exact DFunLike.congr_fun this x

variable (N κ) in
/-- All that can be asked in a moment at my own place, as long as it is the same in the mirror. -/
def alike : Set (Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ) := {q | q ∈ Asked (here N κ) ∧ mirror N κ q = q}

/-- **The same light, and a looker who is alike on both sides.** They may ask at their own place whatever is the same in the mirror, as long as they like. The plain question "what comes from the left?" they can never ask, and a world and its mirror image answer them alike. -/
theorem the_same_light_and_a_looker_alike_on_both_sides {a b : κ} (two : a ≠ b) (k : ℕ) :
    site (0, true) (single a a 1) ∉ Asked (Line (light N κ) (alike N κ) k) ∧
    ∀ world : Matrix (ZMod N × Bool → κ) (ZMod N × Bool → κ) ℂ →ₗ[ℂ] ℂ, ∀ x ∈ Asked (Line (light N κ) (alike N κ) k), world (mirror N κ x) = world x := by
  refine ⟨fun h => ?_, (left_is_never_told_from_right light_is_alike_on_both_sides (fun q (hq : q ∈ alike N κ) => hq.2) k).1⟩
  have e := alike_on_both_sides light_is_alike_on_both_sides (fun q (hq : q ∈ alike N κ) => hq.2) k h
  rw [mirror, reroll_site] at e
  have := congrFun (congrFun e fun i => if i.2 then a else b) fun i => if i.2 then a else b
  simp only [site, of_apply, ne_eq, implies_true, ite_true] at this
  change single a a (1 : ℂ) b b = single a a (1 : ℂ) a a at this
  rw [single_apply_of_row_ne two, single_apply_same] at this
  exact zero_ne_one this

end Round

/-! ## What is hidden is room for somebody else -/

open InsideKernel.Reconstruction

/-- All that I can ask, as a record with real weights. -/
noncomputable def mine {n : Type*} [Fintype n] [DecidableEq n] (Q : Set (Matrix n n ℂ)) : StarSubalgebra ℝ (Matrix n n ℂ) := { (Asked Q).toSubalgebra.restrictScalars ℝ with star_mem' := fun {_} h => (Asked Q).star_mem' h }

/-- **What is hidden from me is just the room that I leave for others:** the readings that none of mine disturbs (`Rest`). -/
theorem hidden_is_room_for_others {n : Type*} [Fintype n] [DecidableEq n] (Q : Set (Matrix n n ℂ)) (h : Matrix n n ℂ) : h ∈ Hidden Q ↔ h ∈ Rest (mine Q) := by
  rw [mem_rest]
  refine ⟨fun hh a (ha : a ∈ Asked Q) => hidden_from_all hh ha, fun c => (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun q hq => ?_⟩
  have hq' : q ∈ Asked Q := StarAlgebra.subset_adjoin ℂ Q hq
  exact ⟨c q hq', c _ (star_mem hq')⟩

/-- **Nobody else fits in here.** Where I can ask everything, no second record has room whose readings I do not disturb, unless it has nothing to say that depends on the order of asking. -/
theorem nobody_else_fits_in_here {n : Type*} [Fintype n] [DecidableEq n] {Q : Set (Matrix n n ℂ)} (all : Asked Q = ⊤) {B : StarSubalgebra ℝ (Matrix n n ℂ)} (apart : B ≤ Rest (mine Q)) : ¬ NonClassical B := by
  rintro ⟨x, hx, y, hy, h⟩
  obtain ⟨z, rfl⟩ := (nothing_hidden_iff Q).mp all x ((hidden_is_room_for_others Q x).mpr (apart hx))
  simp_all

end InsideKernel.Meetings