import InsideKernel

/-!
# Gravity in a lawful web

Part of the second release of 17 December 2026. The paper, The One Law, came before it and does not use it.

The paper gives the law and the road to gravity, but in its Lean library the two have no object in common. Here they stand in one web, with one account `W` of what round trips leave, which obeys the law in every
finite part. The interval, the turns, what small loops leave, who moves, the room of every edge, the chance of every thing, what a clock reads and the doubt that is left to the rest are worked out from `W`.
Which ways are the steps, and what is done in a ball, is chosen.
* `the_edge_pays_exactly`, `empty_is_fullest`: what a clock reads and the doubt that the edge has room for make up the same whole, exactly, whatever is done. An empty ball cannot be packed tighter. These
  were premises.
* `gravity_in_a_lawful_web`: two rulers agree, if and only if the clocks read one table and Einstein's equation holds. `gravity_for_a_known_table` and `nearly_is_enough` say it for a table known already, and with errors.
* `the_edge_holds_the_doubt`, `a_full_edge`, `counting_links`: what the law says about edges, and what is left to bet.
* `one_rate_for_all_kinds`, `one_rate_at_all_places`, `an_extra_is_only_a_constant`: what follows if energy is kept.
* `undone_brings_nothing`, `undone_is_empty`: what can be undone by its echo brings in no content. Content is what one comes to know.
* `any_steps_are_lawful`, `a_lawful_world_with_gravity`: the premises can be met.
* `the_law_does_not_decide`: with all other premises kept, the bet can hold and it can fail. So it does not follow from the law, and neither does its opposite.

**The bet is as strong as Einstein's equation, and no reason for it.** The law gives the stage: finite rooms, real chances, the interval, and an exact balance between what a clock reads and the doubt of the rest.
The bet says that this doubt follows the edge that loops tell of.

What else is put in: four counts name a place. At every place there is a smallest record with four plain directions, and ways between places that keep the interval (*One light*). Near rest things change in
proportion, and small loops leave no gap. Edges are full, no two things share one, and together they have all the room there is. *Empty* means that nothing is known but that the ball is there. All is to first
order beside rest, for each mover by itself. That what the clocks read is the energy that one weighs is not shown here.
-/
namespace InsideKernel.FromTheLaw

open Reconstruction Balls Matrix Finset
open scoped ComplexOrder

universe u v

/-! ## Two alike travellers, on paper -/

/-- What two alike travellers leave, one along `X` and one along `Y`: each in their own place, less the two exchanged. Halved and with the sign
that makes it the interval. -/
noncomputable def both {n : ℕ} (X Y : Matrix (Fin n) (Fin n) ℂ) : ℂ := -(trace X * trace Y - trace (X * Y)) / 2

theorem both_sum {n : ℕ} {ι : Type*} (s : Finset ι) (X : Matrix (Fin n) (Fin n) ℂ) (c : ι → ℂ) (Y : ι → Matrix (Fin n) (Fin n) ℂ) :
    both X (∑ e ∈ s, c e • Y e) = ∑ e ∈ s, c e * both X (Y e) := by
  simp only [both, trace_sum, trace_smul, Matrix.mul_smul, smul_eq_mul, Finset.mul_sum, ← Finset.sum_sub_distrib,
    ← Finset.sum_neg_distrib, Finset.sum_div]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- What two leave is a plain number if both ways are their own echo. -/
theorem both_real {n : ℕ} {X Y : Matrix (Fin n) (Fin n) ℂ} (hX : Xᴴ = X) (hY : Yᴴ = Y) : ((both X Y).re : ℂ) = both X Y := by
  rw [← Complex.conj_eq_iff_re]
  have tr : ∀ Z : Matrix (Fin n) (Fin n) ℂ, (starRingEnd ℂ) (trace Z) = trace Zᴴ := fun Z => (trace_conjTranspose Z).symm
  simp only [both, map_div₀, map_neg, map_sub, map_mul, tr, conjTranspose_mul, hX, hY, trace_mul_comm Y X, map_ofNat]

/-- **Four directions tell everything.** In a smallest record, four ways that two travellers tell apart as the interval does are enough to tell
every way. -/
theorem frame_tells_all {n : ℕ} (hn : n = 2) {P : Fin 4 → Matrix (Fin n) (Fin n) ℂ} (hP : ∀ c d, both (P c) (P d) = (g c d : ℂ))
    (Y : Matrix (Fin n) (Fin n) ℂ) : Y = ∑ e, ((sg e : ℂ) * both (P e) Y) • P e := by
  subst hn
  let C : Matrix (Fin 2 × Fin 2) (Fin 4) ℂ := of fun p e => P e p.1 p.2
  let A : Matrix (Fin 4) (Fin 2 × Fin 2) ℂ := of fun e p => (sg e : ℂ) * both (P e) (single p.1 p.2 1)
  have lin : ∀ (X Z : Matrix (Fin 2) (Fin 2) ℂ), both X Z = ∑ p : Fin 2 × Fin 2, both X (single p.1 p.2 1) * Z p.1 p.2 := fun X Z => by
    have e : Z = ∑ p : Fin 2 × Fin 2, Z p.1 p.2 • single p.1 p.2 (1 : ℂ) := by
      rw [Fintype.sum_prod_type]
      conv_lhs => rw [matrix_eq_sum_single Z]
      simp
    conv_lhs => rw [e]
    rw [both_sum]
    exact Finset.sum_congr rfl fun p _ => mul_comm _ _
  have h1 : A * C = 1 := by
    ext e f
    have : (A * C) e f = (sg e : ℂ) * both (P e) (P f) := by
      rw [lin (P e) (P f), Finset.mul_sum, Matrix.mul_apply]
      exact Finset.sum_congr rfl fun p _ => by simp only [A, C, of_apply]; ring
    rw [this, hP, g, Matrix.one_apply]
    by_cases h : e = f
    · subst h
      have := sg_sq e
      simp only [ite_true]
      exact_mod_cast this
    · simp [h]
  have h2 : C * A = 1 := (mul_eq_one_comm_of_card_eq (Fin 4) (Fin 2 × Fin 2) ℂ (by simp)).mp h1
  ext i j
  have h3 : (C * A * of fun (p : Fin 2 × Fin 2) (_ : Unit) => Y p.1 p.2) (i, j) () = Y i j := by rw [h2, Matrix.one_mul]; rfl
  rw [← h3, Matrix.mul_assoc, Matrix.mul_apply, Matrix.sum_apply]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Matrix.smul_apply, smul_eq_mul, lin (P e) Y, Matrix.mul_apply]
  simp only [A, C, of_apply, Finset.mul_sum, Finset.sum_mul]
  exact Finset.sum_congr rfl fun p _ => by ring

/-- **Who goes out and back as a pair keeps the interval.** If two alike travellers who both go out over `G` and back leave as much as two who stay,
then carrying anything over `G` keeps what two leave. -/
theorem carry_keeps {n m : ℕ} (hn : n = 2) (hm : m = 2) (G : Matrix (Fin n) (Fin m) ℂ) (pair : both (Gᴴ * G) (Gᴴ * G) = -1)
    (X Y : Matrix (Fin m) (Fin m) ℂ) : both (G * X * Gᴴ) (G * Y * Gᴴ) = both X Y := by
  subst hn hm
  have one : (G 0 0 * G 1 1 - G 0 1 * G 1 0) * (star (G 0 0) * star (G 1 1) - star (G 0 1) * star (G 1 0)) = 1 := by
    have h := pair
    simp only [both, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, conjTranspose_apply] at h
    linear_combination -h
  have e : both (G * X * Gᴴ) (G * Y * Gᴴ)
      = (G 0 0 * G 1 1 - G 0 1 * G 1 0) * (star (G 0 0) * star (G 1 1) - star (G 0 1) * star (G 1 0)) * both X Y := by
    simp only [both, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, conjTranspose_apply]
    ring
  rw [e, one, one_mul]

/-! ## Two alike travellers, in a web -/

section Web

variable {V : Type u} {L : Links.{u, v} V}

/-- Go out over `g` from its other end, do `s` there, and come back. -/
def carry {x y : V} (w : L.Hom y x) (s : L.Hom y y) : L.Hom x x := L.comp (L.comp w s) (L.echo w)

/-- What two alike travellers leave, one along `a` and one along `b`: each in their own place, less the two exchanged. Halved, and with the sign that
makes it the interval. Nothing goes in but what round trips leave. -/
noncomputable def pair (W : ∀ x, L.Hom x x → ℂ) {x : V} (a b : L.Hom x x) : ℂ := -(W x a * W x b - W x (L.comp a b)) / 2

/-- It is the signed count of section 2, for a crowd of two. -/
theorem pair_is_a_crowd (W : ∀ x, L.Hom x x → ℂ) {x : V} (a b : L.Hom x x) : pair W a b = -joined (W x) 2 ![b, a] / 2 := by
  simp [pair, joined, Fin.tail, mul_comm]
  rfl

variable {W : ∀ x, L.Hom x x → ℂ} {n : V → ℕ} {Q : RecordWeb L n}

theorem pair_eq (hQ : ∀ x w, (Q.act w).trace = W x w) {x : V} (a b : L.Hom x x) : pair W a b = both (Q.act a) (Q.act b) := by
  simp only [pair, both, ← Q.act_comp, hQ]

/-- Four plain directions at a place: ways that are their own echo, and that two alike travellers tell apart as the interval does. -/
structure Frame (W : ∀ x, L.Hom x x → ℂ) (x : V) where
  way : Fin 4 → L.Hom x x
  echo : ∀ c, L.echo (way c) = way c
  interval : ∀ c d, pair W (way c) (way d) = (g c d : ℂ)

/-- How a way turns directions: carry the direction `d` over `w`, and let two alike travellers hold it against the direction `c`. -/
noncomputable def turned {x y : V} (P : Frame W x) (P' : Frame W y) (w : L.Hom y x) (c d : Fin 4) : ℝ :=
  (pair W (P.way c) (carry w (P'.way d))).re

variable (hQ : ∀ x w, (Q.act w).trace = W x w)
include hQ

omit hQ in
theorem act_carry {x y : V} (w : L.Hom y x) (s : L.Hom y y) : Q.act (carry w s) = Q.act w * Q.act s * (Q.act w)ᴴ := by
  simp only [carry, Q.act_comp, Q.act_echo]

theorem size_two {x : V} (small : W x (L.id x) = 2) : n x = 2 := by
  have h := hQ x (L.id x)
  rw [Q.act_id, trace_one, Fintype.card_fin, small] at h
  exact_mod_cast h

/-- Told against four plain directions, a carried way is the sum of what is told. -/
theorem told_by_frame {x y : V} (small : W y (L.id y) = 2) (P : Frame W x) (P' : Frame W y) (w : L.Hom y x) {s : L.Hom y y}
    (hs : L.echo s = s) (c : Fin 4) :
    (pair W (P.way c) (carry w s)).re = ∑ e, sg e * turned P P' w c e * (pair W (P'.way e) s).re := by
  have real : ∀ {z : V} (a b : L.Hom z z), L.echo a = a → L.echo b = b → ((pair W a b).re : ℂ) = pair W a b := fun a b ha hb => by
    rw [pair_eq hQ]
    exact both_real (by rw [← Q.act_echo, ha]) (by rw [← Q.act_echo, hb])
  have self : ∀ {t : L.Hom y y}, L.echo t = t → L.echo (carry w t) = carry w t := fun {t} ht => by
    simp only [carry, L.echo_comp, L.echo_echo, ht, L.assoc]
  have all := frame_tells_all (size_two hQ small) (P := fun e => Q.act (P'.way e)) (fun c d => by rw [← pair_eq hQ]; exact P'.interval c d) (Q.act s)
  have e1 : pair W (P.way c) (carry w s) = ∑ e, (sg e : ℂ) * pair W (P'.way e) s * pair W (P.way c) (carry w (P'.way e)) := by
    simp only [pair_eq hQ, act_carry]
    conv_lhs => rw [all]
    rw [Matrix.mul_sum, Matrix.sum_mul]
    simp only [Matrix.mul_smul, Matrix.smul_mul]
    rw [both_sum]
  have e2 : ((pair W (P.way c) (carry w s)).re : ℂ) = ((∑ e, sg e * turned P P' w c e * (pair W (P'.way e) s).re : ℝ) : ℂ) := by
    rw [real _ _ (P.echo c) (self hs), e1]
    push_cast
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [turned, real _ _ (P.echo c) (self (P'.echo e)), real _ _ (P'.echo e) hs]
    ring
  exact_mod_cast e2

/-- **Turns join.** Going one way and then another turns directions by the one and then by the other. -/
theorem turned_comp {x y z : V} (small : W y (L.id y) = 2) (P : Frame W x) (P' : Frame W y) (P'' : Frame W z) (w : L.Hom y x) (w' : L.Hom z y)
    (c d : Fin 4) : turned P P'' (L.comp w w') c d = ∑ e, sg e * turned P P' w c e * turned P' P'' w' e d := by
  have e : carry (L.comp w w') (P''.way d) = carry w (carry w' (P''.way d)) := by
    simp only [carry, L.echo_comp, L.assoc]
  rw [turned, e, told_by_frame hQ small P P' w (by simp only [carry, L.echo_comp, L.echo_echo, P''.echo, L.assoc]) c]
  rfl

omit hQ in
theorem turned_id {x : V} (P : Frame W x) (c d : Fin 4) : turned P P (L.id x) c d = g c d := by
  have e : carry (L.id x) (P.way d) = P.way d := by simp only [carry, L.echo_id, L.id_comp, L.comp_id]
  rw [turned, e, P.interval, Complex.ofReal_re]

/-- **Turns keep the interval**, if a pair that goes out and back leaves what a pair leaves that stays. -/
theorem turned_keeps {x y : V} (smallx : W x (L.id x) = 2) (smally : W y (L.id y) = 2) (P : Frame W x) (P' : Frame W y) (w : L.Hom y x)
    (keeps : pair W (L.comp (L.echo w) w) (L.comp (L.echo w) w) = pair W (L.id y) (L.id y)) (c d : Fin 4) :
    ∑ e, sg e * turned P P' w e c * turned P P' w e d = g c d := by
  have hx := size_two hQ smallx
  have hy := size_two hQ smally
  have one : both ((Q.act w)ᴴ * Q.act w) ((Q.act w)ᴴ * Q.act w) = -1 := by
    have h := keeps
    rw [pair_eq hQ, pair_eq hQ, Q.act_comp, Q.act_echo, Q.act_id] at h
    rw [h, both, Matrix.one_mul, trace_one, Fintype.card_fin, hy]
    norm_num
  have self : L.echo (carry w (P'.way c)) = carry w (P'.way c) := by
    simp only [carry, L.echo_comp, L.echo_echo, P'.echo, L.assoc]
  have flip : ∀ (a b : L.Hom x x), pair W a b = pair W b a := fun a b => by
    simp only [pair_eq hQ, both, trace_mul_comm (Q.act a) (Q.act b), mul_comm (trace (Q.act a))]
  have k : pair W (carry w (P'.way c)) (carry w (P'.way d)) = (g c d : ℂ) := by
    rw [pair_eq hQ, act_carry, act_carry, carry_keeps hx hy _ one, ← pair_eq hQ, P'.interval]
  have all := frame_tells_all hx (P := fun e => Q.act (P.way e)) (fun c d => by rw [← pair_eq hQ]; exact P.interval c d) (Q.act (carry w (P'.way d)))
  have real : ∀ e b, ((turned P P' w e b : ℝ) : ℂ) = pair W (P.way e) (carry w (P'.way b)) := fun e b => by
    rw [turned, pair_eq hQ]
    exact both_real (by rw [← Q.act_echo, P.echo]) (by simp only [act_carry, conjTranspose_mul, ← Q.act_echo, L.echo_echo, P'.echo, Matrix.mul_assoc])
  have : ((∑ e, sg e * turned P P' w e c * turned P P' w e d : ℝ) : ℂ) = (g c d : ℂ) := by
    rw [← k]
    push_cast
    conv_rhs => rw [pair_eq hQ, all, both_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [real, real, ← pair_eq hQ, ← pair_eq hQ, flip (carry w (P'.way c))]
    ring
  exact_mod_cast this

end Web

/-! ## What small loops leave -/

/-- Four counts name a place. -/
abbrev Place := Fin 4 → ℤ

/-- The place one step further in the direction `a`. -/
abbrev next (x : Place) (a : Fin 4) : Place := x + Pi.single a 1

section Loops

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- **Ways that tell directions.** At every place there is a smallest record, and from any place to any other a way that is undone by the way back. `ε` says how far
the world is from rest. Everything is told by what round trips leave.

* `small`: staying put leaves two,
* `plain`: at each place there are four plain directions,
* `keeps`: two alike travellers who both go out over a way and back leave what two leave who stay put. This is the bet *One light*,
* `step`: the steps to the next places. They are their own echo,
* `rest_way`, `rest_step`: at rest no way turns anything, and every step is a plain one,
* `smooth_way`, `smooth_step`: near rest, a little more changes things in proportion,
* `back`: whoever is back is back. Round a small loop the steps leave no gap, to first order. -/
structure Directions (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) where
  spot : ℝ → Place → V
  small : ∀ ε x, W (spot ε x) (L.id (spot ε x)) = 2
  plain : ∀ ε x, Frame W (spot ε x)
  way : ∀ ε x y, L.Hom (spot ε x) (spot ε y)
  undone : ∀ ε x y, L.comp (way ε y x) (way ε x y) = L.id (spot ε x)
  keeps : ∀ ε x y, pair W (L.comp (L.echo (way ε x y)) (way ε x y)) (L.comp (L.echo (way ε x y)) (way ε x y))
    = pair W (L.id (spot ε x)) (L.id (spot ε x))
  step : ∀ ε x, Fin 4 → L.Hom (spot ε x) (spot ε x)
  step_echo : ∀ ε x a, L.echo (step ε x a) = step ε x a
  rest_way : ∀ x y c d, turned (plain 0 x) (plain 0 y) (way 0 y x) c d = g c d
  rest_step : ∀ x a c, (pair W ((plain 0 x).way c) (step 0 x a)).re = g c a
  smooth_way : ∀ x y c d, DifferentiableAt ℝ (fun ε => turned (plain ε x) (plain ε y) (way ε y x) c d) 0
  smooth_step : ∀ x a c, DifferentiableAt ℝ (fun ε => (pair W ((plain ε x).way c) (step ε x a)).re) 0
  back : ∀ x a b c, HasDerivAt (fun ε =>
      ((pair W ((plain ε x).way c) (step ε x a)).re + (pair W ((plain ε x).way c) (carry (way ε (next x a) x) (step ε (next x a) b))).re)
      - ((pair W ((plain ε x).way c) (step ε x b)).re + (pair W ((plain ε x).way c) (carry (way ε (next x b) x) (step ε (next x b) a))).re)) 0 0

namespace Directions

variable (D : Directions L W)

/-- A small loop at `x` with the sides `a` and `b`: out along `b`, on along `a`, and home along the other two sides. -/
def round (ε : ℝ) (x : Place) (a b : Fin 4) : L.Hom (D.spot ε x) (D.spot ε x) :=
  L.comp (D.way ε (next x a) x) (L.comp (D.way ε (next (next x a) b) (next x a))
    (L.comp (D.way ε (next x b) (next (next x a) b)) (D.way ε x (next x b))))

/-- **What small loops leave**, to first order: how the loop turns the direction `d` towards `c`, as two alike travellers tell it. -/
noncomputable def leaves (x : Place) : Balls.Loops := fun a b c d =>
  deriv (fun ε => turned (D.plain ε x) (D.plain ε x) (D.round ε x a b) c d) 0

/-- How the ways back over single links turn directions, to first order. -/
noncomputable def turns (x : Place) : Balls.Turns := fun a c d =>
  deriv (fun ε => turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) c d) 0

/-- By how much steps differ from plain ones, to first order. -/
noncomputable def steps (x : Place) (a c : Fin 4) : ℝ :=
  deriv (fun ε => (pair W ((D.plain ε x).way c) (D.step ε x a)).re) 0

end Directions

/-- Turns that are joined add up, to first order beside rest. -/
theorem joined_turns_add {A : ℝ → Fin 4 → ℝ} {B : ℝ → Fin 4 → ℝ} {A' B' : Fin 4 → ℝ} {c d : Fin 4} (hA : ∀ e, A 0 e = g c e)
    (hB : ∀ e, B 0 e = g e d) (dA : ∀ e, HasDerivAt (fun ε => A ε e) (A' e) 0) (dB : ∀ e, HasDerivAt (fun ε => B ε e) (B' e) 0) :
    HasDerivAt (fun ε => ∑ e, sg e * A ε e * B ε e) (A' d + B' c) 0 := by
  have h : HasDerivAt (fun ε => ∑ e, sg e * A ε e * B ε e) (∑ e, (sg e * A' e * B 0 e + sg e * A 0 e * B' e)) 0 :=
    HasDerivAt.fun_sum fun e _ => ((dA e).const_mul (sg e)).mul (dB e)
  refine h.congr_deriv ?_
  have l : ∑ e, sg e * A' e * g e d = A' d := by
    rw [Finset.sum_eq_single d (fun e _ h => by simp [g, h]) fun h => absurd (Finset.mem_univ _) h]
    simp only [g, ite_true]
    linear_combination A' d * sg_sq d
  have r : ∑ e, sg e * g c e * B' e = B' c := by
    rw [Finset.sum_eq_single c (fun e _ h => by simp [g, Ne.symm h]) fun h => absurd (Finset.mem_univ _) h]
    simp only [g, ite_true]
    linear_combination B' c * sg_sq c
  simp only [hA, hB, Finset.sum_add_distrib, l, r]

variable (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W)
include law

/-- **What small loops leave is made of turns on the links**, and both are read from one lawful account. -/
theorem loops_from_links (x : Place) : D.leaves x = face D.turns x := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have d : ∀ y z c d, HasDerivAt (fun ε => turned (D.plain ε y) (D.plain ε z) (D.way ε z y) c d)
      (deriv (fun ε => turned (D.plain ε y) (D.plain ε z) (D.way ε z y) c d) 0) 0 := fun y z c d => (D.smooth_way y z c d).hasDerivAt
  have out : ∀ y z c e, deriv (fun ε => turned (D.plain ε z) (D.plain ε y) (D.way ε y z) c e) 0
      = -deriv (fun ε => turned (D.plain ε y) (D.plain ε z) (D.way ε z y) c e) 0 := fun y z c e => by
    have one : (fun ε => ∑ f, sg f * turned (D.plain ε y) (D.plain ε z) (D.way ε z y) c f * turned (D.plain ε z) (D.plain ε y) (D.way ε y z) f e)
        = fun _ => g c e := funext fun ε => by
      rw [← turned_comp hQ (D.small ε z), D.undone, turned_id]
    have h := joined_turns_add (c := c) (d := e) (fun f => D.rest_way y z c f) (fun f => D.rest_way z y f e) (fun f => d y z c f) fun f => d z y f e
    rw [one] at h
    linarith [h.unique (hasDerivAt_const (0 : ℝ) (g c e))]
  funext a b c e
  have s1 := fun f => joined_turns_add (c := f) (d := e) (fun h => D.rest_way (next (next x a) b) (next x b) f h) (fun h => D.rest_way (next x b) x h e)
    (fun h => d _ _ f h) fun h => d _ _ h e
  have r1 : ∀ f, ∑ h, sg h * turned (D.plain 0 (next (next x a) b)) (D.plain 0 (next x b)) (D.way 0 (next x b) (next (next x a) b)) f h
      * turned (D.plain 0 (next x b)) (D.plain 0 x) (D.way 0 x (next x b)) h e = g f e := fun f => by
    simp only [D.rest_way]
    fin_cases f <;> fin_cases e <;> simp [g, sg]
  have s2 := fun f => joined_turns_add (c := f) (d := e) (fun h => D.rest_way (next x a) (next (next x a) b) f h) r1 (fun h => d _ _ f h) s1
  have r2 : ∀ f, ∑ i, sg i * turned (D.plain 0 (next x a)) (D.plain 0 (next (next x a) b)) (D.way 0 (next (next x a) b) (next x a)) f i
      * (∑ h, sg h * turned (D.plain 0 (next (next x a) b)) (D.plain 0 (next x b)) (D.way 0 (next x b) (next (next x a) b)) i h
      * turned (D.plain 0 (next x b)) (D.plain 0 x) (D.way 0 x (next x b)) h e) = g f e := fun f => by
    simp only [D.rest_way]
    fin_cases f <;> fin_cases e <;> simp [g, sg]
  have s3 := joined_turns_add (c := c) (d := e) (fun h => D.rest_way x (next x a) c h) r2 (fun h => d _ _ c h) s2
  have whole : (fun ε => turned (D.plain ε x) (D.plain ε x) (D.round ε x a b) c e) = fun ε =>
      ∑ j, sg j * turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) c j
      * (∑ i, sg i * turned (D.plain ε (next x a)) (D.plain ε (next (next x a) b)) (D.way ε (next (next x a) b) (next x a)) j i
      * (∑ h, sg h * turned (D.plain ε (next (next x a) b)) (D.plain ε (next x b)) (D.way ε (next x b) (next (next x a) b)) i h
      * turned (D.plain ε (next x b)) (D.plain ε x) (D.way ε x (next x b)) h e)) := funext fun ε => by
    rw [Directions.round, turned_comp hQ (D.small ε _) _ (D.plain ε (next x a))]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [turned_comp hQ (D.small ε _) _ (D.plain ε (next (next x a) b))]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [turned_comp hQ (D.small ε _) _ (D.plain ε (next x b))]
  have swap : next (next x a) b = next (next x b) a := add_right_comm _ _ _
  rw [Directions.leaves, whole, s3.deriv, out x (next x b) c e]
  have o := out (next x b) (next (next x a) b) c e
  rw [o, swap]
  simp only [face, Directions.turns]
  rw [← swap]
  ring

/-- Ways that keep the interval turn one direction towards another by as much as the other away from the one. -/
theorem turns_keep (x : Place) (a c d : Fin 4) : D.turns x a d c = -D.turns x a c d := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have dd : ∀ c d, HasDerivAt (fun ε => turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) c d) (D.turns x a c d) 0 :=
    fun c d => (D.smooth_way x (next x a) c d).hasDerivAt
  have gs : ∀ i j : Fin 4, g i j = g j i := fun i j => by
    unfold g
    by_cases h : i = j
    · subst h; rfl
    · simp [h, Ne.symm h]
  have h := joined_turns_add (c := c) (d := d) (fun e => (D.rest_way x (next x a) e c).trans (gs e c)) (fun e => D.rest_way x (next x a) e d)
    (fun e => dd e c) fun e => dd e d
  have one : (fun ε => ∑ e, sg e * turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) e c
      * turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) e d) = fun _ => g c d := funext fun ε =>
    turned_keeps hQ (D.small ε x) (D.small ε _) _ _ _ (D.keeps ε _ _) c d
  rw [one] at h
  linarith [h.unique (hasDerivAt_const (0 : ℝ) (g c d))]

/-- Whoever is back is back, told by the turns and the steps. -/
theorem no_gap (x : Place) (a b c : Fin 4) : gap D.turns D.steps x a b c = 0 := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have st : ∀ y a c, HasDerivAt (fun ε => (pair W ((D.plain ε y).way c) (D.step ε y a)).re) (D.steps y a c) 0 :=
    fun y a c => (D.smooth_step y a c).hasDerivAt
  have far : ∀ a b, HasDerivAt (fun ε => (pair W ((D.plain ε x).way c) (carry (D.way ε (next x a) x) (D.step ε (next x a) b))).re)
      (D.turns x a c b + D.steps (next x a) b c) 0 := fun a b => by
    have e : (fun ε => (pair W ((D.plain ε x).way c) (carry (D.way ε (next x a) x) (D.step ε (next x a) b))).re) = fun ε =>
        ∑ e, sg e * turned (D.plain ε x) (D.plain ε (next x a)) (D.way ε (next x a) x) c e
        * (pair W ((D.plain ε (next x a)).way e) (D.step ε (next x a) b)).re := funext fun ε =>
      told_by_frame hQ (D.small ε _) _ _ _ (D.step_echo ε _ _) c
    rw [e]
    exact joined_turns_add (c := c) (d := b) (fun e => D.rest_way x (next x a) c e) (fun e => D.rest_step (next x a) b e)
      (fun e => (D.smooth_way x (next x a) c e).hasDerivAt) fun e => st (next x a) b e
  have h := (((st x a c).add (far a b)).sub ((st x b c).add (far b a))).unique (D.back x a b c)
  simp only [gap]
  linarith

end Loops

/-! ## What I hold, and what the rest can be -/

/-- **As unsure as one can be.** Let `ways i` count the ways that the rest can be, if I hold `i`. Reckon with any chances `q`. My own doubt and the doubt of the rest,
taken together, are never more than the doubt of someone who knows nothing at all, and they are as much only if each thing weighs as much as it has ways. -/
theorem nothing_known_is_most_unsure {k : ℕ} (ways q : Fin k → ℝ) (hw : ∀ i, 0 < ways i) (hq : ∀ i, 0 ≤ q i) (one : ∑ i, q i = 1) :
    ∑ i, Real.negMulLog (q i) + ∑ i, q i * Real.log (ways i) ≤ Real.log (∑ i, ways i) := by
  have hne : (Finset.univ : Finset (Fin k)).Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    rw [h, Finset.sum_empty] at one
    exact zero_ne_one one
  have all : 0 < ∑ i, ways i := Finset.sum_pos (fun i _ => hw i) hne
  have each : ∀ i, Real.negMulLog (q i) + q i * Real.log (ways i) ≤ q i * Real.log (∑ i, ways i) + (ways i / (∑ i, ways i) - q i) := fun i => by
    rcases (hq i).eq_or_lt with h | h
    · rw [← h]
      simp only [Real.negMulLog_zero, zero_mul, zero_add, sub_zero]
      exact (div_pos (hw i) all).le
    · have l := Real.log_le_sub_one_of_pos (div_pos (hw i) (mul_pos h all))
      rw [Real.log_div (hw i).ne' (mul_pos h all).ne', Real.log_mul h.ne' all.ne'] at l
      have m := mul_le_mul_of_nonneg_left l h.le
      have e : q i * (ways i / (q i * ∑ i, ways i) - 1) = ways i / (∑ i, ways i) - q i := by field_simp
      rw [e] at m
      rw [Real.negMulLog]
      linarith
  have sum := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => each i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_div, one, div_self all.ne', one_mul, sub_self,
    add_zero] at sum
  exact sum

/-! ## Once I know what I hold, the rest is a whole -/

section Rest

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

/-- **Once a question is answered, what gets along with it is a whole of its own.** Let `e` be a yes-or-no question, and take any family of ways that get along with it. Told together with the *yes*, they leave what
a whole leaves: the law holds for crowds of every size. Its room is what `e` leaves. If the family is all that the rest can do, this says that the share of `e` counts the ways that the rest can be. -/
theorem the_rest_is_a_whole (law : Law W) {e : M} (he : star e * e = e) {N : Type*} [Monoid N] [StarMul N] (f : N →* M)
    (echo : ∀ b, f (star b) = star (f b)) (along : ∀ b, f b * e = e * f b) : Law fun b => W (e * f b) := by
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have again : e * e = e := by rwa [self] at he
  intro k m σ a c
  have h := law k m σ (fun i t => e * f (a i t)) c
  convert h using 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  congr 1
  have one : ∀ b b', star (e * f b) * (e * f b') = e * f (star b * b') := fun b b' => by
    rw [star_mul, self, ← echo, map_mul]
    calc f (star b) * e * (e * f b') = f (star b) * (e * e) * f b' := by simp only [mul_assoc]
      _ = e * (f (star b) * f b') := by rw [again, along, mul_assoc]
  simp only [one]
  generalize σ j * (σ i)⁻¹ = π
  let b : Fin k → N := fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)
  change side (fun b => W (e * f b)) π b = side W π fun t => e * f (b t)
  unfold side
  refine Finset.prod_congr rfl fun t _ => ?_
  split_ifs with ht
  · have list : ∀ (l : List N), l ≠ [] → (l.map fun b => e * f b).prod = e * f l.prod := by
      intro l hl
      induction l with
      | nil => exact absurd rfl hl
      | cons b l ih =>
        rcases eq_or_ne l [] with h0 | h0
        · subst h0; simp
        · rw [List.map_cons, List.prod_cons, ih h0, List.prod_cons, map_mul]
          calc e * f b * (e * f l.prod) = e * (f b * e) * f l.prod := by simp only [mul_assoc]
            _ = e * (f b * f l.prod) := by rw [along, ← mul_assoc e e, again]; simp only [mul_assoc]
    have pos : Function.minimalPeriod π t ≠ 0 :=
      (Function.minimalPeriod_pos_of_mem_periodicPts (Function.Injective.mem_periodicPts π.injective t)).ne'
    have l := list ((List.range (Function.minimalPeriod π t)).map fun m => b (π^[m] t)) (by simpa using pos)
    rw [List.map_map] at l
    exact (congrArg W l).symm
  · rfl

end Rest

/-! ## Ten are enough, and they may err -/

/-- What ten movers see of a table: one at rest, six at three fifths of the speed of light, back and forth along each direction, and three along two directions at once, at `√8 / 3`. -/
noncomputable def ten : Fin 10 → Fin 4 → ℝ :=
  ![![1, 0, 0, 0], ![5/4, 3/4, 0, 0], ![5/4, -3/4, 0, 0], ![5/4, 0, 3/4, 0], ![5/4, 0, -3/4, 0], ![5/4, 0, 0, 3/4], ![5/4, 0, 0, -3/4],
    ![3, 2, 2, 0], ![3, 2, 0, 2], ![3, 0, 2, 2]]

/-- **Ten are enough, and what they see may err.** A table is told by what ten movers see of it. If what each of the ten sees is off by no more than `ε`, no entry of the table is off by more than `8 ε`. -/
theorem ten_are_enough {S : Matrix (Fin 4) (Fin 4) ℝ} (sym : ∀ i j, S i j = S j i) {ε : ℝ} (near : ∀ m, |seen S (ten m)| ≤ ε) (i j : Fin 4) :
    |S i j| ≤ 8 * ε := by
  have key : ∀ m, seen S (ten m) = ten m 0 ^ 2 * S 0 0 + ten m 1 ^ 2 * S 1 1 + ten m 2 ^ 2 * S 2 2 + ten m 3 ^ 2 * S 3 3
      + 2 * ten m 0 * ten m 1 * S 0 1 + 2 * ten m 0 * ten m 2 * S 0 2 + 2 * ten m 0 * ten m 3 * S 0 3
      + 2 * ten m 1 * ten m 2 * S 1 2 + 2 * ten m 1 * ten m 3 * S 1 3 + 2 * ten m 2 * ten m 3 * S 2 3 := fun m => by
    simp only [seen, Fin.sum_univ_four, sym 1 0, sym 2 0, sym 3 0, sym 2 1, sym 3 1, sym 3 2]
    ring
  simp only [key] at near
  clear key
  have h0 := abs_le.mp (near 0); have h1 := abs_le.mp (near 1); have h2 := abs_le.mp (near 2); have h3 := abs_le.mp (near 3)
  have h4 := abs_le.mp (near 4); have h5 := abs_le.mp (near 5); have h6 := abs_le.mp (near 6); have h7 := abs_le.mp (near 7)
  have h8 := abs_le.mp (near 8); have h9 := abs_le.mp (near 9)
  clear near
  norm_num [ten] at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9
  have s10 := sym 1 0; have s20 := sym 2 0; have s30 := sym 3 0; have s21 := sym 2 1; have s31 := sym 3 1; have s32 := sym 3 2
  have b00 : |S 0 0| ≤ 8 * ε := abs_le.mpr ⟨by linarith [h0.1, h0.2], by linarith [h0.1, h0.2]⟩
  have d1 : |S 1 1| ≤ 41 / 9 * ε := abs_le.mpr ⟨by linarith [h0.1, h0.2, h1.1, h2.1], by linarith [h0.1, h0.2, h1.2, h2.2]⟩
  have d2 : |S 2 2| ≤ 41 / 9 * ε := abs_le.mpr ⟨by linarith [h0.1, h0.2, h3.1, h4.1], by linarith [h0.1, h0.2, h3.2, h4.2]⟩
  have d3 : |S 3 3| ≤ 41 / 9 * ε := abs_le.mpr ⟨by linarith [h0.1, h0.2, h5.1, h6.1], by linarith [h0.1, h0.2, h5.2, h6.2]⟩
  have o1 : |S 0 1| ≤ 8 / 15 * ε := abs_le.mpr ⟨by linarith [h1.1, h2.2], by linarith [h1.2, h2.1]⟩
  have o2 : |S 0 2| ≤ 8 / 15 * ε := abs_le.mpr ⟨by linarith [h3.1, h4.2], by linarith [h3.2, h4.1]⟩
  have o3 : |S 0 3| ≤ 8 / 15 * ε := abs_le.mpr ⟨by linarith [h5.1, h6.2], by linarith [h5.2, h6.1]⟩
  have pos : 0 ≤ ε := by linarith [h0.1, h0.2]
  have D1 := abs_le.mp d1; have D2 := abs_le.mp d2; have D3 := abs_le.mp d3
  have O1 := abs_le.mp o1; have O2 := abs_le.mp o2; have O3 := abs_le.mp o3
  have b12 : |S 1 2| ≤ 8 * ε := abs_le.mpr ⟨by linarith [h7.1, h7.2, h0.1, h0.2, D1.1, D1.2, D2.1, D2.2, O1.1, O1.2, O2.1, O2.2],
    by linarith [h7.1, h7.2, h0.1, h0.2, D1.1, D1.2, D2.1, D2.2, O1.1, O1.2, O2.1, O2.2]⟩
  have b13 : |S 1 3| ≤ 8 * ε := abs_le.mpr ⟨by linarith [h8.1, h8.2, h0.1, h0.2, D1.1, D1.2, D3.1, D3.2, O1.1, O1.2, O3.1, O3.2],
    by linarith [h8.1, h8.2, h0.1, h0.2, D1.1, D1.2, D3.1, D3.2, O1.1, O1.2, O3.1, O3.2]⟩
  have b23 : |S 2 3| ≤ 8 * ε := abs_le.mpr ⟨by linarith [h9.1, h9.2, h0.1, h0.2, D3.1, D3.2, D2.1, D2.2, O3.1, O3.2, O2.1, O2.2],
    by linarith [h9.1, h9.2, h0.1, h0.2, D3.1, D3.2, D2.1, D2.2, O3.1, O3.2, O2.1, O2.2]⟩
  have big : ∀ {z : ℝ}, |z| ≤ 41 / 9 * ε → |z| ≤ 8 * ε := fun h => h.trans (by linarith)
  have low : ∀ {z : ℝ}, |z| ≤ 8 / 15 * ε → |z| ≤ 8 * ε := fun h => h.trans (by linarith)
  fin_cases i <;> fin_cases j
  · exact b00
  · exact low o1
  · exact low o2
  · exact low o3
  · exact s10 ▸ low o1
  · exact big d1
  · exact b12
  · exact b13
  · exact s20 ▸ low o2
  · exact s21 ▸ b12
  · exact big d2
  · exact b23
  · exact s30 ▸ low o3
  · exact s31 ▸ b13
  · exact s32 ▸ b23
  · exact big d3

/-- There are ten who move like that, each with own directions. -/
theorem ten_there_are : ∃ Λ : Fin 10 → Matrix (Fin 4) (Fin 4) ℝ, ∀ m, Own (Λ m) ∧ ∀ a, Λ m a 0 = ten m a := by
  have one : ∀ t x y z : ℝ, 0 < t → t ^ 2 = 1 + x ^ 2 + y ^ 2 + z ^ 2 →
      ∃ L : Matrix (Fin 4) (Fin 4) ℝ, Own L ∧ ∀ a, L a 0 = ![t, x, y, z] a := fun t x y z ht h =>
    ⟨_, own_of_unit t x y z (1 + t)⁻¹ h (inv_mul_cancel₀ (by positivity)), fun a => by fin_cases a <;> rfl⟩
  have all : ∀ m, ∃ L : Matrix (Fin 4) (Fin 4) ℝ, Own L ∧ ∀ a, L a 0 = ten m a := fun m => by
    fin_cases m <;> exact one _ _ _ _ (by norm_num) (by norm_num)
  choose Λ h using all
  exact ⟨Λ, h⟩
section Kept

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- **What goes in comes out**, in every lawful web in which the edge pays. It need not be put in that content is kept. -/
theorem content_is_kept_by_the_law (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W) {η : ℝ} (hη : 0 < η)
    {T : Place → Matrix (Fin 4) (Fin 4) ℝ} (e : ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • T x) (x : Place) (d : Fin 4) :
    ∑ a, sg a * T (next x a) a d = ∑ a, sg a * T x a d :=
  what_goes_in_comes_out (fun y a c d => turns_keep law D y a c d) (no_gap law D) (κ := 8 * Real.pi * (1 / (4 * η))) (by positivity)
    (fun y b d => by rw [← loops_from_links law D y]; simpa using congr_fun (congr_fun (e y) b) d) x d

/-- Einstein's table of what small loops leave is told alike both ways. -/
theorem ein_alike (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W) (x : Place) (i j : Fin 4) :
    ein (D.leaves x) i j = ein (D.leaves x) j i := by
  have pair : ∀ a b c d, D.leaves x c d a b = D.leaves x a b c d := by
    rw [loops_from_links law D x]
    exact pairs_alike (leaves_of_links (fun y a c d => turns_keep law D y a c d) x) (round_of_no_gap (no_gap law D) x)
  have r : ric (D.leaves x) i j = ric (D.leaves x) j i := Finset.sum_congr rfl fun a _ => by rw [pair a j a i]
  have k : g i j = g j i := by
    unfold g
    by_cases h : i = j
    · subst h; rfl
    · simp [h, Ne.symm h]
  simp only [ein, r, k]

/-- The trace of a table that is its own square is its rank. -/
theorem trace_is_rank {n : ℕ} {P : Matrix (Fin n) (Fin n) ℂ} (h : P * P = P) : trace P = P.rank := by
  have hf : IsIdempotentElem P.mulVecLin := by
    rw [IsIdempotentElem, Module.End.mul_eq_comp, ← Matrix.mulVecLin_mul, h]
  have p := LinearMap.IsProj.trace (LinearMap.IsIdempotentElem.isProj_range _ hf)
  rw [Matrix.trace_mulVecLin_eq] at p
  rw [p, Matrix.finrank_range_mulVecLin]

/-- **No more doubt than the edge can hold.** Let a question `e` about a ball with its surroundings be told over an edge: out over `b` to the place `z`, and back over `a`. Then what `e` leaves is no
more than the room of the edge. So the ways in which the rest can be, if I hold a thing, are bounded by the edge over which the rest can tell of it. Nothing goes in but the law. -/
theorem the_edge_holds_the_doubt (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) {x z : V} {e : L.Hom x x} (he : L.comp e e = e)
    (b : L.Hom x z) (a : L.Hom z x) (told : L.comp a b = e) : (W x e).re ≤ (W z (L.id z)).re := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have P : Q.act e * Q.act e = Q.act e := by rw [← Q.act_comp, he]
  have r : (Q.act e).rank ≤ n z := by
    rw [← told, Q.act_comp]
    exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_le_width _)
  rw [← hQ, ← hQ, Q.act_id, trace_is_rank P, trace_one, Fintype.card_fin, Complex.natCast_re, Complex.natCast_re]
  exact_mod_cast r

/-- **A full edge.** If going back from the edge and out again is as good as staying there, the edge is full: the rest has exactly as many ways as the edge has room. -/
theorem a_full_edge (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) {x z : V} {e : L.Hom x x}
    (b : L.Hom x z) (a : L.Hom z x) (told : L.comp a b = e) (full : L.comp b a = L.id z) : W x e = W z (L.id z) := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  rw [← hQ, ← hQ, ← told, ← full, Q.act_comp, Q.act_comp, trace_mul_comm]

end Kept

/-! ## Movers, balls and edges: ways of the same web -/

section Content

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- **Someone who moves**, at the place `x`: a way from the place to itself, in the world at rest, over which two alike travellers who go out and back leave what two leave who stay. -/
structure Mover (D : Directions L W) (x : Place) where
  go : L.Hom (D.spot 0 x) (D.spot 0 x)
  keeps : pair W (L.comp (L.echo go) go) (L.comp (L.echo go) go) = pair W (L.id (D.spot 0 x)) (L.id (D.spot 0 x))

/-- The own directions of the mover, as two alike travellers tell them. The first column is the motion. -/
noncomputable def Mover.motion {D : Directions L W} {x : Place} (m : Mover D x) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun a b => sg a * turned (D.plain 0 x) (D.plain 0 x) m.go a b

/-- Whoever stays is a mover too. -/
def Mover.stay (D : Directions L W) (x : Place) : Mover D x := ⟨L.id _, by rw [L.echo_id, L.id_comp]⟩

/-- **Balls with their surroundings, and what is done there.** Everything here is a place or a way of the same web, for every place `x` and everyone who moves there.

* `ball`: the ball together with all the ways in which the rest can be,
* `out i`: if I hold the thing `i`, the rest can tell of it over an edge, `rim i`. This is the way out to it,
* `full`: the edge is full. To go back from it and out again is as good as staying there,
* `apart`: who comes from the edge of one thing never comes out at the edge of another,
* `no_more`: the edges have as much room, taken together, as there is. So there is nothing else that I could hold,
* `bring ε`: what is done in the ball. `ε` says how far the world is from rest, and at rest nothing is done. It is chosen, for each mover by itself. It has to sort, so that one knows more than before: what can be
  undone by its echo changes no chance (`undone_brings_nothing`),
* `wide`: how wide a ball is. It is one number, the same for all balls, and which one only sets the unit of the rate `η`. `draw` is the rule by which a ball is drawn. It can be any rule. -/
structure Edges (D : Directions L W) where
  ball : ∀ x, Mover D x → V
  kinds : ℕ
  rim : ∀ x, Mover D x → Fin kinds → V
  out : ∀ x m i, L.Hom (ball x m) (rim x m i)
  full : ∀ x m i, L.comp (out x m i) (L.echo (out x m i)) = L.id (rim x m i)
  can_be : ∀ x m i, W _ (L.id (rim x m i)) ≠ 0
  apart : ∀ x m i j, i ≠ j →
    W _ (L.comp (L.echo (L.comp (out x m j) (L.echo (out x m i)))) (L.comp (out x m j) (L.echo (out x m i)))) = 0
  no_more : ∀ x m, ∑ i, W _ (L.id (rim x m i)) = W _ (L.id (ball x m))
  bring : ℝ → ∀ x m, L.Hom (ball x m) (ball x m)
  at_rest : ∀ x m, bring 0 x m = L.id (ball x m)
  still_there : ∀ ε x m, W _ (L.comp (L.echo (bring ε x m)) (bring ε x m)) ≠ 0
  wide : ℝ
  wide_pos : 0 < wide
  draw : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ
  draw_smooth : ∀ x m, Continuous (draw x m)

namespace Edges

variable {D : Directions L W} (B : Edges D)

/-- The question whether I hold the thing `i`: out to its edge, and back. -/
def thing (x : Place) (m : Mover D x) (i : Fin B.kinds) : L.Hom (B.ball x m) (B.ball x m) := L.comp (L.echo (B.out x m i)) (B.out x m i)

/-- The room of the edge over which the rest can tell of the thing `i`. -/
noncomputable def ways (x : Place) (m : Mover D x) (i : Fin B.kinds) : ℝ := (W _ (L.id (B.rim x m i))).re

/-- All the room there is. -/
noncomputable def whole (x : Place) (m : Mover D x) : ℝ := (W _ (L.id (B.ball x m))).re

/-- **The chance of a thing** after content was brought in, if one knew nothing before: bring it in, ask, and go back by the echo. Divide by what is left if nothing is asked. -/
noncomputable def chance (ε : ℝ) (x : Place) (m : Mover D x) (i : Fin B.kinds) : ℝ :=
  (W _ (L.comp (L.echo (B.bring ε x m)) (L.comp (B.thing x m i) (B.bring ε x m)))).re / (W _ (L.comp (L.echo (B.bring ε x m)) (B.bring ε x m))).re

/-- **How much doubt the edge has room for**, on the average over what I may hold. -/
noncomputable def doubt (ε : ℝ) (x : Place) (m : Mover D x) : ℝ := ∑ i, B.chance ε x m i * Real.log (B.ways x m i)

/-- **What the clock inside the ball reads**, on the average. It reads each thing by its evidence when the ball was empty, the logarithm of its chance. -/
noncomputable def reads (ε : ℝ) (x : Place) (m : Mover D x) : ℝ := ∑ i, B.chance ε x m i * -Real.log (B.chance 0 x m i)

end Edges

variable (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) {D : Directions L W}
include law

theorem motion_is_own {x : Place} (m : Mover D x) : Own m.motion := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  intro i j
  rw [← turned_keeps hQ (D.small 0 x) (D.small 0 x) (D.plain 0 x) (D.plain 0 x) m.go m.keeps i j]
  refine Finset.sum_congr rfl fun a _ => ?_
  simp only [Mover.motion, Matrix.of_apply]
  linear_combination sg a * turned (D.plain 0 x) (D.plain 0 x) m.go a i * turned (D.plain 0 x) (D.plain 0 x) m.go a j * sg_sq a

variable (B : Edges D)

/-- **Asked of everything at once, the things are all there is**, whatever is done in the ball. This is where the law does its work. -/
theorem things_are_all (x : Place) (m : Mover D x) (s : L.Hom (B.ball x m) (B.ball x m)) : ∑ i, W _ (L.comp (B.thing x m i) s) = W _ s := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  let O := fun i => Q.act (B.out x m i)
  let P := fun i => (O i)ᴴ * O i
  have full : ∀ i, O i * (O i)ᴴ = 1 := fun i => by simp only [O, ← Q.act_echo, ← Q.act_comp, B.full, Q.act_id]
  have ap : ∀ i j, i ≠ j → O j * (O i)ᴴ = 0 := fun i j hij => by
    refine trace_conjTranspose_mul_self_eq_zero_iff.mp ?_
    simp only [O, ← Q.act_echo, ← Q.act_comp, hQ, B.apart x m i j hij]
  have sq : (∑ i, P i) * ∑ i, P i = ∑ i, P i := by
    rw [Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_eq_single i (fun j _ h => ?_) (fun h => absurd (Finset.mem_univ _) h)]
    · calc P i * P i = (O i)ᴴ * (O i * (O i)ᴴ) * O i := by simp only [P, Matrix.mul_assoc]
        _ = P i := by rw [full, Matrix.mul_one]
    · calc P i * P j = (O i)ᴴ * (O i * (O j)ᴴ) * O j := by simp only [P, Matrix.mul_assoc]
        _ = 0 := by rw [ap j i h, Matrix.mul_zero, Matrix.zero_mul]
  have hs : (∑ i, P i)ᴴ = ∑ i, P i := by
    rw [conjTranspose_sum]
    exact Finset.sum_congr rfl fun i _ => by simp only [P, conjTranspose_mul, conjTranspose_conjTranspose]
  have tr : trace (∑ i, P i) = trace (1 : Matrix (Fin (n (B.ball x m))) (Fin (n (B.ball x m))) ℂ) := by
    rw [trace_sum, ← Q.act_id, hQ, ← B.no_more x m]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [P]
    rw [trace_mul_comm, full, ← Q.act_id, hQ]
  have one : ∑ i, P i = 1 := by
    have z : trace ((1 - ∑ i, P i)ᴴ * (1 - ∑ i, P i)) = 0 := by
      rw [conjTranspose_sub, conjTranspose_one, hs, sub_mul, mul_sub, mul_sub, sq, Matrix.one_mul, Matrix.mul_one, Matrix.one_mul, sub_self, sub_zero,
        trace_sub, tr, sub_self]
    exact (sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp z)).symm
  have e : W _ s = trace ((∑ i, P i) * Q.act s) := by rw [one, Matrix.one_mul, hQ]
  rw [e, Matrix.sum_mul, trace_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [← hQ, Q.act_comp, Edges.thing, Q.act_comp, Q.act_echo]

/-- What a way and its echo leave, with or without a question between them, is never less than nothing. -/
theorem left_is_never_less {x y : V} (b : L.Hom x y) : 0 ≤ (W _ (L.comp (L.echo b) b)).re ∧ (W _ (L.comp (L.echo b) b)).im = 0 := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have h := (Matrix.posSemidef_conjTranspose_mul_self (Q.act b)).trace_nonneg
  rw [← Q.act_echo, ← Q.act_comp, hQ] at h
  exact ⟨(Complex.le_def.mp h).1, (Complex.le_def.mp h).2.symm⟩

theorem still_pos (ε : ℝ) (x : Place) (m : Mover D x) : 0 < (W _ (L.comp (L.echo (B.bring ε x m)) (B.bring ε x m))).re := by
  have h := left_is_never_less law (B.bring ε x m)
  refine h.1.lt_of_ne fun h0 => B.still_there ε x m (Complex.ext h0.symm h.2)

theorem chance_nonneg (ε : ℝ) (x : Place) (m : Mover D x) (i : Fin B.kinds) : 0 ≤ B.chance ε x m i := by
  have e : L.comp (L.echo (B.bring ε x m)) (L.comp (B.thing x m i) (B.bring ε x m))
      = L.comp (L.echo (L.comp (B.out x m i) (B.bring ε x m))) (L.comp (B.out x m i) (B.bring ε x m)) := by
    simp only [Edges.thing, L.echo_comp, L.assoc]
  rw [Edges.chance, e]
  exact div_nonneg (left_is_never_less law _).1 (still_pos law B ε x m).le

theorem chance_sum (ε : ℝ) (x : Place) (m : Mover D x) : ∑ i, B.chance ε x m i = 1 := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have flip : ∀ a : L.Hom (B.ball x m) (B.ball x m), W _ (L.comp (L.echo (B.bring ε x m)) (L.comp a (B.bring ε x m)))
      = W _ (L.comp a (L.comp (B.bring ε x m) (L.echo (B.bring ε x m)))) := fun a => by
    simp only [← hQ, Q.act_comp]
    rw [trace_mul_comm, Matrix.mul_assoc]
  have all : ∑ i, W _ (L.comp (L.echo (B.bring ε x m)) (L.comp (B.thing x m i) (B.bring ε x m))) = W _ (L.comp (L.echo (B.bring ε x m)) (B.bring ε x m)) := by
    simp only [flip]
    rw [things_are_all law B x m, ← L.id_comp (L.comp (B.bring ε x m) _), ← flip, L.id_comp]
  simp only [Edges.chance]
  rw [← Finset.sum_div, ← Complex.re_sum, all, div_self (still_pos law B ε x m).ne']

theorem ways_pos (x : Place) (m : Mover D x) (i : Fin B.kinds) : 0 < B.ways x m i := by
  have h := left_is_never_less law (L.id (B.rim x m i))
  rw [L.echo_id, L.id_comp] at h
  exact h.1.lt_of_ne fun h0 => B.can_be x m i (Complex.ext h0.symm h.2)

omit law in
theorem ways_sum (x : Place) (m : Mover D x) : ∑ i, B.ways x m i = B.whole x m := by
  simp only [Edges.ways, Edges.whole, ← B.no_more x m, Complex.re_sum]

theorem whole_pos (x : Place) (m : Mover D x) : 0 < B.whole x m := by
  have h := still_pos law B 0 x m
  rwa [B.at_rest, L.echo_id, L.id_comp] at h

/-- **In an empty ball the chance of a thing is the room of its edge**, as a share of all the room there is. -/
theorem chance_at_rest (x : Place) (m : Mover D x) (i : Fin B.kinds) : B.chance 0 x m i = B.ways x m i / B.whole x m := by
  have e := a_full_edge law (e := B.thing x m i) (B.out x m i) (L.echo (B.out x m i)) rfl (B.full x m i)
  rw [Edges.chance, B.at_rest, L.echo_id, L.comp_id, L.id_comp, L.id_comp, e]
  rfl

/-- **What the clock inside reads, and the doubt that the edge has room for, always make up the same whole.** Whatever is done in the ball, little or much. This is exact. -/
theorem the_edge_pays_exactly (ε : ℝ) (x : Place) (m : Mover D x) : B.reads ε x m + B.doubt ε x m = Real.log (B.whole x m) := by
  have e : ∀ i, B.chance ε x m i * -Real.log (B.chance 0 x m i) + B.chance ε x m i * Real.log (B.ways x m i) = B.chance ε x m i * Real.log (B.whole x m) := fun i => by
    rw [chance_at_rest law, Real.log_div (ways_pos law B x m i).ne' (whole_pos law B x m).ne']
    ring
  rw [Edges.reads, Edges.doubt, ← Finset.sum_add_distrib]
  simp only [e, ← Finset.sum_mul, chance_sum law B, one_mul]

/-- **An empty ball cannot be packed tighter.** Whatever is done in it, little or much: the doubt about what is inside, and the doubt that the edge has room for, are together never more than in the empty
ball. Here *empty* means that nothing is known but that the ball is there. -/
theorem empty_is_fullest (ε : ℝ) (x : Place) (m : Mover D x) :
    ∑ i, Real.negMulLog (B.chance ε x m i) + B.doubt ε x m ≤ ∑ i, Real.negMulLog (B.chance 0 x m i) + B.doubt 0 x m := by
  have top : ∑ i, Real.negMulLog (B.chance 0 x m i) + B.doubt 0 x m = Real.log (B.whole x m) := by
    rw [← the_edge_pays_exactly law B 0 x m, Edges.reads]
    congr 1
    exact Finset.sum_congr rfl fun i _ => by rw [Real.negMulLog]; ring
  rw [top, ← ways_sum B x m]
  exact nothing_known_is_most_unsure _ _ (ways_pos law B x m) (chance_nonneg law B ε x m) (chance_sum law B ε x m)

end Content

/-! ## Gravity in a lawful web -/

section Gravity

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ} {D : Directions L W}

/-- **The bet: two rulers agree.** The one ruler counts room: how much room the edge has, over which the rest can tell of what I hold, as a logarithm and on the average over what I may hold. The other times echoes: how
large the edge of a small ball is by what loops leave. If the world is taken a little away from rest and the room inside is kept, the first changes by `η` for each unit by which the second does. `η` is one number, for every
place and for everyone who moves. Nothing else ties edges to steps. -/def TwoRulersAgree (B : Edges D) (η : ℝ) : Prop :=
  ∀ x m, HasDerivAt (fun ε => B.doubt ε x m)
    (η * (B.wide ^ 4 * (edge (B.draw x m) (seenBy m.motion (D.leaves x)) - 2 * room (B.draw x m) (seenBy m.motion (D.leaves x))))) 0

/-- The clocks in small balls read the table `T`: one table for everyone who moves. If the world is taken a little away from rest, each reads `2 π` times `4 π / 15` for each unit that the mover sees of `T`,
in a ball as wide as one. This is how the unit of `T` is chosen. -/
def ClocksRead (B : Edges D) (T : Place → Matrix (Fin 4) (Fin 4) ℝ) : Prop :=
  (∀ x i j, T x i j = T x j i) ∧
    ∀ x m, HasDerivAt (fun ε => B.reads ε x m) (2 * Real.pi * (B.wide ^ 4 * (4 * Real.pi / 15 * seen (T x) fun a => m.motion a 0))) 0

/-- At every place there are ten who move as they should. -/
def Enough (D : Directions L W) : Prop := ∀ x, ∃ m : Fin 10 → Mover D x, ∀ k a, (m k).motion a 0 = ten k a

variable (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (B : Edges D)
include law

theorem reads_turns (x : Place) (m : Mover D x) : (fun ε => B.reads ε x m) = fun ε => Real.log (B.whole x m) - B.doubt ε x m :=
  funext fun ε => eq_sub_of_add_eq (the_edge_pays_exactly law B ε x m)

theorem doubt_turns (x : Place) (m : Mover D x) : (fun ε => B.doubt ε x m) = fun ε => Real.log (B.whole x m) - B.reads ε x m :=
  funext fun ε => eq_sub_of_add_eq' (the_edge_pays_exactly law B ε x m)

omit law in
theorem seen_smul (c : ℝ) (S : Matrix (Fin 4) (Fin 4) ℝ) (u : Fin 4 → ℝ) : seen (c • S) u = c * seen S u := by
  simp only [seen, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

theorem leaves_is_leaves (x : Place) : Leaves (D.leaves x) := by
  rw [loops_from_links law D x]
  exact leaves_of_links (fun y a c d => turns_keep law D y a c d) x

omit law in
/-- With enough who move there is at most one table that the clocks read. -/
theorem clocks_read_one_table {B : Edges D} (enough : Enough D) {T T' : Place → Matrix (Fin 4) (Fin 4) ℝ} (h : ClocksRead B T) (h' : ClocksRead B T') : T = T' := by
  funext x
  obtain ⟨m, hm⟩ := enough x
  have pos := pow_pos B.wide_pos 4
  have z : ∀ k, seen (T x - T' x) (ten k) = 0 := fun k => by
    have same := (h.2 x (m k)).unique (h'.2 x (m k))
    have c : 2 * Real.pi * (B.wide ^ 4 * (4 * Real.pi / 15)) ≠ 0 := by positivity
    have u : (fun a => (m k).motion a 0) = ten k := funext (hm k)
    rw [u] at same
    have e := mul_left_cancel₀ c (by linear_combination same :
      2 * Real.pi * (B.wide ^ 4 * (4 * Real.pi / 15)) * seen (T x) (ten k) = 2 * Real.pi * (B.wide ^ 4 * (4 * Real.pi / 15)) * seen (T' x) (ten k))
    have l : seen (T x - T' x) (ten k) = seen (T x) (ten k) - seen (T' x) (ten k) := by
      simp only [seen, Matrix.sub_apply, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [l, e, sub_self]
  ext i j
  have near := ten_are_enough (S := T x - T' x) (ε := 0) (fun i j => by simp [h.1 x i j, h'.1 x i j]) (fun k => by rw [z k, abs_zero]) i j
  rw [mul_zero] at near
  exact sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm near (abs_nonneg _)))

/-- **Gravity in a lawful web.** One web, and one account `W` of what its round trips leave. It obeys the law in every finite part, so every place has finite room. Steps, loops, movers, balls, edges and the
content that is brought in are all places and ways of this web. Then two things say the same, to first order beside rest:

* two rulers agree: the doubt that an edge has room for changes by `η` for each unit of the edge by echoes,
* the clocks in the balls read one table `T` for everyone who moves, and at every place Einstein's equation holds, with strength `1 / (4 η)`.

And then what goes into a small box comes out. It is not put in that the clocks read one table, that content is kept, that an empty ball cannot be packed tighter, or that any room is endless. What ties the edges
of the balls to the steps is the bet, and nothing else. -/
theorem gravity_in_a_lawful_web {η : ℝ} (hη : 0 < η) : TwoRulersAgree B η ↔
    ∃ T, ClocksRead B T ∧ (∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • T x) ∧
      ∀ x d, ∑ a, sg a * T (next x a) a d = ∑ a, sg a * T x a d := by
  have c0 : (8 * Real.pi * (1 / (4 * η))) ≠ 0 := by positivity
  have owns : ∀ x (u : Fin 4 → ℝ), seen (Matrix.of (ein (D.leaves x))) u = own (ein (D.leaves x)) u := fun _ _ => rfl
  constructor
  · intro pays
    have e : ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • (8 * Real.pi * (1 / (4 * η)))⁻¹ • Matrix.of (ein (D.leaves x)) := fun x => by
      rw [smul_smul, mul_inv_cancel₀ c0, one_smul]
    refine ⟨fun x => (8 * Real.pi * (1 / (4 * η)))⁻¹ • Matrix.of (ein (D.leaves x)), ⟨fun x i j => ?_, fun x m => ?_⟩, e, content_is_kept_by_the_law law D hη e⟩
    · simp only [Matrix.smul_apply, Matrix.of_apply, ein_alike law D x i j]
    · rw [reads_turns law B x m]
      refine ((pays x m).const_sub _).congr_deriv ?_
      rw [same_room (leaves_is_leaves law x) (motion_is_own law m) (B.draw_smooth x m), seen_smul, owns]
      field_simp
      ring
  · rintro ⟨T, ⟨-, hT⟩, e, -⟩ x m
    have k : own (ein (D.leaves x)) (fun a => m.motion a 0) = 8 * Real.pi * (1 / (4 * η)) * seen (T x) fun a => m.motion a 0 := by
      rw [← owns, e x, seen_smul]
    rw [doubt_turns law B x m]
    refine ((hT x m).const_sub _).congr_deriv ?_
    rw [same_room (leaves_is_leaves law x) (motion_is_own law m) (B.draw_smooth x m), k]
    field_simp
    ring

/-- **The same, for a table that is known already.** Let someone know by other means which table `T` the clocks read. If the two rulers agree, and there are enough who move,
Einstein's equation holds for this very `T`. -/
theorem gravity_for_a_known_table {η : ℝ} (hη : 0 < η) (enough : Enough D) (agree : TwoRulersAgree B η) {T : Place → Matrix (Fin 4) (Fin 4) ℝ} (h : ClocksRead B T) (x : Place) :
    Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • T x := by
  obtain ⟨T', h', e, -⟩ := (gravity_in_a_lawful_web law B hη).mp agree
  rw [clocks_read_one_table enough h h']
  exact e x

/-- **With enough who move, the table is one and only one.** -/
theorem gravity_and_one_table {η : ℝ} (hη : 0 < η) (enough : Enough D) : TwoRulersAgree B η ↔
    ∃! T, ClocksRead B T ∧ ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • T x := by
  constructor
  · intro h
    obtain ⟨T, hT, e, -⟩ := (gravity_in_a_lawful_web law B hη).mp h
    exact ⟨T, ⟨hT, e⟩, fun T' h' => clocks_read_one_table enough h'.1 hT⟩
  · rintro ⟨T, ⟨hT, e⟩, -⟩
    exact (gravity_in_a_lawful_web law B hη).mpr ⟨T, hT, e, content_is_kept_by_the_law law D hη e⟩

/-- **What can be undone brings in no content.** Let what is done in the ball be undone by its echo. Then no chance has changed. The ball was told with all its surroundings, so to move something from there into it
changes nothing either. Content is what one comes to know. -/
theorem undone_brings_nothing (undone : ∀ ε x m, L.comp (B.bring ε x m) (L.echo (B.bring ε x m)) = L.id (B.ball x m)) (ε : ℝ) (x : Place) (m : Mover D x)
    (i : Fin B.kinds) : B.chance ε x m i = B.chance 0 x m i := by
  obtain ⟨n, Q, hQ⟩ := (one_law_everywhere L W).mp law
  have r : Q.act (B.bring ε x m) * (Q.act (B.bring ε x m))ᴴ = 1 := by rw [← Q.act_echo, ← Q.act_comp, undone, Q.act_id]
  have c : ∀ a : L.Hom (B.ball x m) (B.ball x m), W _ (L.comp (L.echo (B.bring ε x m)) (L.comp a (B.bring ε x m))) = W _ a := fun a => by
    rw [← hQ, ← hQ, Q.act_comp, Q.act_comp, Q.act_echo, trace_mul_comm, Matrix.mul_assoc, r, Matrix.mul_one]
  have d := c (L.id _)
  rw [L.id_comp] at d
  rw [Edges.chance, Edges.chance, c, d, B.at_rest, L.echo_id, L.id_comp, L.comp_id, L.id_comp]

/-- So if all that is done can be undone, and the two rulers agree, Einstein's table is empty everywhere. -/
theorem undone_is_empty {η : ℝ} (hη : 0 < η) (enough : Enough D) (agree : TwoRulersAgree B η)
    (undone : ∀ ε x m, L.comp (B.bring ε x m) (L.echo (B.bring ε x m)) = L.id (B.ball x m)) (x : Place) : Matrix.of (ein (D.leaves x)) = 0 := by
  have z : ClocksRead B (fun _ => 0) := ⟨fun _ _ _ => rfl, fun x m => by
    have e : (fun ε => B.reads ε x m) = fun _ => B.reads 0 x m := funext fun ε => by simp only [Edges.reads, undone_brings_nothing law B undone ε x m]
    rw [e]
    simpa [seen] using hasDerivAt_const (0 : ℝ) (B.reads 0 x m)⟩
  rw [gravity_for_a_known_table law B hη enough agree z x, smul_zero]

/-- **Nearly is enough.** Take ten who move, at one place. Suppose that for each of them the two rulers agree up to an error `ε`, and the clock reads the table `T` up to an error `ε`, in a ball as wide as one. Then no entry of
Einstein's equation is off by more than `60 ε / (π η)`. What loops leave is told to first order beside rest, and the ten move exactly as they should. They can, in finite rooms: see `any_steps_are_lawful`. -/
theorem nearly_is_enough {η ε : ℝ} (hη : 0 < η) {T : Matrix (Fin 4) (Fin 4) ℝ} (sym : ∀ i j, T i j = T j i) (x : Place) {m : Fin 10 → Mover D x} (first : ∀ k a, (m k).motion a 0 = ten k a)
    (_smooth : ∀ k, DifferentiableAt ℝ (fun t => B.doubt t x (m k)) 0)
    (agree : ∀ k, |deriv (fun t => B.doubt t x (m k)) 0 - η * (B.wide ^ 4 * (edge (B.draw x (m k)) (seenBy (m k).motion (D.leaves x))
      - 2 * room (B.draw x (m k)) (seenBy (m k).motion (D.leaves x))))| ≤ ε * B.wide ^ 4)
    (reads : ∀ k, |deriv (fun t => B.reads t x (m k)) 0 - 2 * Real.pi * (B.wide ^ 4 * (4 * Real.pi / 15 * seen T (ten k)))| ≤ ε * B.wide ^ 4) (i j : Fin 4) :
    |ein (D.leaves x) i j - 8 * Real.pi * (1 / (4 * η)) * T i j| ≤ 60 / (Real.pi * η) * ε := by
  have pi := Real.pi_pos
  have h := ten_are_enough (S := Matrix.of (ein (D.leaves x)) - (8 * Real.pi * (1 / (4 * η))) • T) (ε := 15 / (2 * Real.pi * η) * ε)
    (fun i j => by simp [ein_alike law D x i j, sym i j]) (fun k => ?_) i j
  · refine (le_of_eq ?_).trans (h.trans (le_of_eq ?_))
    · simp
    · field_simp
      ring
  have s : 0 < B.wide ^ 4 := pow_pos B.wide_pos 4
  have p := agree k
  have r := reads k
  rw [same_room (leaves_is_leaves law x) (motion_is_own law (m k)) (B.draw_smooth x (m k))] at p
  have o : own (ein (D.leaves x)) (fun a => (m k).motion a 0) = own (ein (D.leaves x)) (ten k) := congrArg _ (funext (first k))
  have turn : deriv (fun t => B.reads t x (m k)) 0 = -deriv (fun t => B.doubt t x (m k)) 0 := by
    rw [reads_turns law B x (m k), deriv_const_sub]
  rw [o] at p
  rw [turn] at r
  have e : seen (Matrix.of (ein (D.leaves x)) - (8 * Real.pi * (1 / (4 * η))) • T) (ten k)
      = own (ein (D.leaves x)) (ten k) - 8 * Real.pi * (1 / (4 * η)) * seen T (ten k) := by
    simp only [seen, own, Matrix.sub_apply, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [e]
  generalize own (ein (D.leaves x)) (ten k) = G at *
  generalize seen T (ten k) = H at *
  generalize deriv (fun t => B.doubt t x (m k)) 0 = O at *
  generalize B.wide ^ 4 = z at *
  have t := (abs_add_le _ _).trans (add_le_add p r)
  have q : O - η * (z * (-(4 * Real.pi / 15) * G)) + (-O - 2 * Real.pi * (z * (4 * Real.pi / 15 * H)))
      = z * (4 * Real.pi / 15 * η * (G - 8 * Real.pi * (1 / (4 * η)) * H)) := by
    field_simp
    ring
  rw [q, abs_mul, abs_of_pos s, abs_mul, abs_of_pos (by positivity : 0 < 4 * Real.pi / 15 * η)] at t
  have t' : 4 * Real.pi / 15 * η * |G - 8 * Real.pi * (1 / (4 * η)) * H| ≤ 2 * ε := le_of_mul_le_mul_left (by linarith) s
  have c : |G - 8 * Real.pi * (1 / (4 * η)) * H| = 15 / (4 * Real.pi * η) * (4 * Real.pi / 15 * η * |G - 8 * Real.pi * (1 / (4 * η)) * H|) := by
    field_simp
  rw [c]
  refine (mul_le_mul_of_nonneg_left t' (by positivity)).trans (le_of_eq ?_)
  field_simp
  ring

omit law in
/-- **What the bet says, if edges are made of links.** Let the edge over which the rest tells of the thing `i` be made of `n i` links, each with room for `k`. Then the bet says no more than this: counted by links, and timed by echoes, the
edge changes by the same amount, `ρ` links for each unit. The strength of gravity is then `1 / (4 ρ log k)`. -/
theorem counting_links {k ρ : ℝ} (hk : 1 < k) {n : ∀ x, Mover D x → Fin B.kinds → ℕ} (links : ∀ x m i, B.ways x m i = k ^ n x m i) :
    TwoRulersAgree B (ρ * Real.log k) ↔ ∀ x m, HasDerivAt (fun ε => ∑ i, B.chance ε x m i * n x m i)
      (ρ * (B.wide ^ 4 * (edge (B.draw x m) (seenBy m.motion (D.leaves x)) - 2 * room (B.draw x m) (seenBy m.motion (D.leaves x))))) 0 := by
  have l := (Real.log_pos hk).ne'
  refine forall_congr' fun x => forall_congr' fun m => ?_
  have e : (fun ε => B.doubt ε x m) = fun ε => Real.log k * ∑ i, B.chance ε x m i * n x m i := funext fun ε => by
    simp only [Edges.doubt, links, Real.log_pow, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e]
  constructor
  · intro h
    have h' := h.const_mul (Real.log k)⁻¹
    simp only [inv_mul_cancel_left₀ l] at h'
    refine h'.congr_deriv ?_
    field_simp
  · intro h
    refine (h.const_mul (Real.log k)).congr_deriv ?_
    ring

end Gravity
/-! ## Something extra that is the same for everyone -/

/-- What does not change from any place to the next is the same everywhere. -/
theorem same_everywhere {X : Place → ℝ} (h : ∀ x d, X (next x d) = X x) (x y : Place) : X x = X y := by
  have one : ∀ (d : Fin 4) (k : ℤ) (x : Place), X (x + Pi.single d k) = X x := fun d k => by
    induction k using Int.induction_on with
    | zero => intro x; simp
    | succ k ih =>
      intro x
      rw [Pi.single_add, ← add_assoc]
      exact (h _ d).trans (ih x)
    | pred k ih =>
      intro x
      have := h (x + Pi.single d (-(k : ℤ) - 1)) d
      rw [← ih x, ← this, next, add_assoc, ← Pi.single_add]
      congr 3
      ring
  have e : y = x + Pi.single 0 (y 0 - x 0) + Pi.single 1 (y 1 - x 1) + Pi.single 2 (y 2 - x 2) + Pi.single 3 (y 3 - x 3) := by
    funext i
    fin_cases i <;> simp
  rw [e, one, one, one, one]

section Extra

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- **An extra that is the same for everyone can only be the constant.** Suppose that the clocks in small balls do not read the energy `E` alone, but `E` and something more, `X`, that is the same for
everyone who moves. If energy is kept, then `X` is the same at every place, and Einstein's equation holds for `E` with a constant `Λ`. -/
theorem an_extra_is_only_a_constant (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W) {η : ℝ} (hη : 0 < η)
    {E : Place → Matrix (Fin 4) (Fin 4) ℝ} {X : Place → ℝ}
    (eq : ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • (E x + X x • Matrix.of g))
    (kept : ∀ x d, ∑ a, sg a * E (next x a) a d = ∑ a, sg a * E x a d) :
    ∃ Λ : ℝ, ∀ x, Matrix.of (ein (D.leaves x)) + Λ • Matrix.of g = (8 * Real.pi * (1 / (4 * η))) • E x := by
  have all := content_is_kept_by_the_law law D hη eq
  have step : ∀ x d, X (next x d) = X x := fun x d => by
    have h := all x d
    simp only [Matrix.add_apply, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul, mul_add, Finset.sum_add_distrib, kept x d] at h
    have e : ∀ Y : Fin 4 → ℝ, ∑ a, sg a * (Y a * g a d) = Y d := fun Y => by
      rw [Finset.sum_eq_single d (fun b _ hb => by simp [g, hb]) fun hd => absurd (Finset.mem_univ _) hd]
      simp only [g, ite_true]
      linear_combination Y d * sg_sq d
    rw [e fun a => X (next x a), e fun _ => X x] at h
    linarith
  refine ⟨-(8 * Real.pi * (1 / (4 * η)) * X 0), fun x => ?_⟩
  rw [eq x, same_everywhere step x 0, smul_add, smul_smul, neg_smul]
  abel

end Extra

/-! ## One rate for everything -/

section Rate

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ}

/-- What comes out of the small cell at `x`, less what goes in. -/
def spill (T : Place → Matrix (Fin 4) (Fin 4) ℝ) (x : Place) (d : Fin 4) : ℝ := ∑ a, sg a * T (next x a) a d - ∑ a, sg a * T x a d

/-- Einstein's table never spills. This is not put in: it is how small loops are made. -/
theorem loops_never_spill (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W) (x : Place) (d : Fin 4) :
    spill (fun y => Matrix.of (ein (D.leaves y))) x d = 0 := by
  have h := what_goes_in_comes_out (T := fun y => Matrix.of (ein (D.leaves y))) (fun y a c d => turns_keep law D y a c d) (no_gap law D) (κ := 1) one_ne_zero
    (fun y b d => by rw [← loops_from_links law D y]; simp) x d
  exact sub_eq_zero.mpr h

/-- **One rate for all kinds.** Let there be many kinds of content, and suppose that each enters Einstein's equation with a strength `κ s` of its own. Suppose that energy is kept on the whole. If two kinds ever trade energy with each other, and no
other kind takes part just there, they have the same strength. So if all kinds are linked by trade, there is one strength for all. -/
theorem one_rate_for_all_kinds (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W) {S : Type*} [Fintype S] [DecidableEq S]
    {κ : S → ℝ} {E : S → Place → Matrix (Fin 4) (Fin 4) ℝ} (eq : ∀ x, Matrix.of (ein (D.leaves x)) = ∑ s, κ s • E s x)
    (kept : ∀ x d, ∑ s, spill (E s) x d = 0) {s r : S} (hsr : s ≠ r) {x : Place} {d : Fin 4} (trade : spill (E s) x d ≠ 0)
    (alone : ∀ t, t ≠ s → t ≠ r → spill (E t) x d = 0) : κ s = κ r := by
  have all : ∑ t, κ t * spill (E t) x d = 0 := by
    rw [← loops_never_spill law D x d]
    simp only [spill, eq, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, mul_sub, Finset.sum_sub_distrib]
    congr 1 <;> rw [Finset.sum_comm] <;> exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun t _ => by ring
  have two : ∀ f : S → ℝ, (∀ t, t ≠ s → t ≠ r → f t = 0) → ∑ t, f t = f s + f r := fun f hf => by
    rw [← Finset.sum_pair hsr]
    refine (Finset.sum_subset (Finset.subset_univ _) fun t _ ht => ?_).symm
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at ht
    exact hf t ht.1 ht.2
  rw [two _ fun t h1 h2 => by rw [alone t h1 h2, mul_zero]] at all
  have k := kept x d
  rw [two _ alone] at k
  have : (κ s - κ r) * spill (E s) x d = 0 := by linear_combination all - κ r * k
  exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right trade)

/-- **One rate at neighbouring places, where the content has push in every direction.** Let the strength differ from place to place, and suppose that energy is kept. Where the table of the content around a place is not
degenerate, the strength is the same as at the next places. This says nothing where it is empty, nor for dust at rest, which has no push: there the strength could differ from place to place. -/
theorem one_rate_at_all_places (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) (D : Directions L W)
    {κ : Place → ℝ} {E : Place → Matrix (Fin 4) (Fin 4) ℝ} (eq : ∀ x, Matrix.of (ein (D.leaves x)) = κ x • E x) (kept : ∀ x d, spill E x d = 0) {x : Place}
    (plenty : (Matrix.of fun a d => E (next x a) a d).det ≠ 0) (a : Fin 4) : κ (next x a) = κ x := by
  have h : vecMul (fun a => sg a * (κ (next x a) - κ x)) (Matrix.of fun a d => E (next x a) a d) = 0 := by
    funext d
    have e := loops_never_spill law D x d
    have k := kept x d
    simp only [spill, eq, Matrix.smul_apply, smul_eq_mul] at e
    simp only [spill] at k
    have l : ∑ a, sg a * (κ x * E x a d) = κ x * ∑ a, sg a * E x a d := by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun a _ => by ring
    have m : ∑ a, sg a * (κ (next x a) * E (next x a) a d) - κ x * ∑ a, sg a * E (next x a) a d
        = ∑ a, sg a * (κ (next x a) - κ x) * E (next x a) a d := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun a _ => by ring
    simp only [vecMul, dotProduct, Matrix.of_apply, Pi.zero_apply]
    rw [← m]
    rw [l] at e
    linear_combination e - κ x * k
  have z := congr_fun (Matrix.eq_zero_of_vecMul_eq_zero plenty h) a
  have s : sg a ≠ 0 := fun h0 => by simpa [h0] using sg_sq a
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left s)

end Rate

/-! ## There are such worlds -/

section World

/-- Finite rooms and every way between them. A room of capacity `n` goes over into a room of capacity `m` by any table of that shape. -/
def rooms {V : Type u} (n : V → ℕ) : Links.{u, 0} V where
  Hom x y := Matrix (Fin (n y)) (Fin (n x)) ℂ
  id _ := 1
  comp a b := a * b
  echo a := aᴴ
  id_comp _ := Matrix.one_mul _
  comp_id _ := Matrix.mul_one _
  assoc _ _ _ := Matrix.mul_assoc _ _ _
  echo_echo _ := conjTranspose_conjTranspose _
  echo_comp _ _ := conjTranspose_mul _ _

/-- What round trips leave there. -/
noncomputable def left {V : Type u} (n : V → ℕ) : ∀ x, (rooms n).Hom x x → ℂ := fun _ w => trace w

theorem rooms_are_lawful {V : Type u} (n : V → ℕ) (F : Finset V) : Law (anyStep (L := (rooms n).sub F) fun x w => left n x w) :=
  (one_law_everywhere (rooms n) (left n)).mpr ⟨n, ⟨fun w => w, fun _ => rfl, fun _ _ => rfl, fun _ => rfl⟩, fun _ _ => rfl⟩ F

/-- Who moves over a smallest record. -/
abbrev Go := Matrix (Fin 2) (Fin 2) ℂ

/-- Every place has a smallest record. For everyone who moves there is a ball of their own, named by how they move. With its surroundings it has room for three. It has two edges, one with room for one and one with room for two. -/
def cap : Place ⊕ (Place × Matrix (Fin 4) (Fin 4) ℝ) ⊕ (Place × Matrix (Fin 4) (Fin 4) ℝ × Fin 2) → ℕ := Sum.elim (fun _ => 2) (Sum.elim (fun _ => 3) fun r => (r.2.2 : ℕ) + 1)

/-- Four plain directions of a smallest record. -/
def four : Fin 4 → Matrix (Fin 2) (Fin 2) ℂ := ![1, !![0, 1; 1, 0], !![0, -Complex.I; Complex.I, 0], !![1, 0; 0, -1]]

theorem four_echo (c : Fin 4) : (four c)ᴴ = four c := by
  fin_cases c <;> ext i j <;> fin_cases i <;> fin_cases j <;> simp [four]

theorem four_interval (c d : Fin 4) : both (four c) (four d) = (g c d : ℂ) := by
  fin_cases c <;> fin_cases d <;> simp [four, both, g, sg, trace_fin_two] <;> norm_num

/-- The little change of a smallest record that turns directions by `u`. -/
noncomputable def little (u : Fin 4 → Fin 4 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(u 3 0 + Complex.I * u 1 2) / 2, (u 1 0 - Complex.I * u 2 0 + Complex.I * u 2 3 - u 1 3) / 2;
    (u 1 0 + Complex.I * u 2 0 + Complex.I * u 2 3 + u 1 3) / 2, -((u 3 0 + Complex.I * u 1 2) / 2)]

theorem little_trace (u : Fin 4 → Fin 4 → ℝ) : trace (little u) = 0 := by simp [little, trace_fin_two]

theorem little_star (u : Fin 4 → Fin 4 → ℝ) : (little u)ᴴ =
    !![(u 3 0 - Complex.I * u 1 2) / 2, (u 1 0 - Complex.I * u 2 0 - Complex.I * u 2 3 + u 1 3) / 2;
      (u 1 0 + Complex.I * u 2 0 - Complex.I * u 2 3 - u 1 3) / 2, -((u 3 0 - Complex.I * u 1 2) / 2)] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [little, conjTranspose_apply, sub_eq_add_neg]

theorem little_turns {u : Fin 4 → Fin 4 → ℝ} (turn : ∀ c d, u d c = -u c d) (c d : Fin 4) :
    (both (four c) (little u * four d + four d * (little u)ᴴ)).re = u c d := by
  have z : ∀ c, u c c = 0 := fun c => by linarith [turn c c]
  have t10 := turn 1 0; have t20 := turn 2 0; have t30 := turn 3 0; have t12 := turn 1 2; have t13 := turn 1 3; have t23 := turn 2 3
  rw [little_star]
  fin_cases c <;> fin_cases d <;>
    simp [four, both, little, trace_fin_two, z, t10, t20, t30, t12, t13, t23] <;> ring_nf
/-- A change without trace keeps the area: its exponential has determinant one. -/
theorem exp_det {M : Matrix (Fin 2) (Fin 2) ℂ} (h : trace M = 0) : (NormedSpace.exp M).det = 1 := by
  let J : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; -1, 0]
  have J1 : J * !![0, -1; 1, 0] = 1 := by ext i j; fin_cases i <;> fin_cases j <;> simp [J]
  have Ji : J⁻¹ = !![0, -1; 1, 0] := inv_eq_right_inv J1
  have Ju : IsUnit J := (isUnit_iff_isUnit_det _).mpr (by simp [J, det_fin_two])
  have adj : ∀ A : Matrix (Fin 2) (Fin 2) ℂ, J * Aᵀ * J⁻¹ = adjugate A := fun A => by
    rw [Ji, adjugate_fin_two, eta_fin_two Aᵀ]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [J]
  have e : -M = J * Mᵀ * J⁻¹ := by
    rw [adj, adjugate_fin_two]
    rw [trace_fin_two] at h
    ext i j
    fin_cases i <;> fin_cases j <;> simp
    · linear_combination -h
    · linear_combination -h
  have f : NormedSpace.exp (-M) = adjugate (NormedSpace.exp M) := by
    rw [e, Matrix.exp_conj _ _ Ju, Matrix.exp_transpose, adj]
  have one : NormedSpace.exp M * NormedSpace.exp (-M) = 1 := by
    rw [Matrix.exp_neg, Matrix.mul_nonsing_inv _ ((isUnit_iff_isUnit_det _).mp (Matrix.isUnit_exp M))]
  rw [f, mul_adjugate] at one
  have := congr_fun (congr_fun one 0) 0
  simpa using this

open scoped Matrix.Norms.Operator in
/-- How a carried way changes beside rest. -/
theorem carried (P M B H : Matrix (Fin 2) (Fin 2) ℂ) :
    HasDerivAt (fun ε : ℝ => (both P (NormedSpace.exp (ε • M) * (B + ε • H) * (NormedSpace.exp (ε • M))ᴴ)).re) (both P (M * B + H + B * Mᴴ)).re 0 := by
  have m := ((hasDerivAt_exp_smul_const (𝕂 := ℝ) M (0 : ℝ)).mul (((hasDerivAt_id (0 : ℝ)).smul_const H).const_add B)).mul
    (hasDerivAt_exp_smul_const (𝕂 := ℝ) Mᴴ (0 : ℝ))
  have star : ∀ ε : ℝ, (NormedSpace.exp (ε • M))ᴴ = NormedSpace.exp (ε • Mᴴ) := fun ε => by
    rw [← Matrix.exp_conjTranspose]
    congr 1
    ext i j
    simp
  let l : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℝ] ℝ :=
    { toFun := fun X => (both P X).re
      map_add' := fun X Y => by simp only [both, Matrix.mul_add, trace_add, ← Complex.add_re]; congr 1; ring
      map_smul' := fun r X => by
        have : both P (r • X) = (r : ℂ) * both P X := by
          simp only [both, Matrix.mul_smul, trace_smul, Complex.real_smul]; ring
        simp [this] }
  have d := (LinearMap.toContinuousLinearMap l).hasFDerivAt.comp_hasDerivAt (0 : ℝ) m
  simp only [star]
  refine d.congr_deriv ?_
  change (both P _).re = _
  simp [add_mul]

/-- Places that are next to each other are told apart by their step. -/
theorem next_inj {x : Place} {a b : Fin 4} : next x a = next x b ↔ a = b := by
  refine ⟨fun h => ?_, fun h => by rw [h]⟩
  have := congr_fun (add_left_cancel h) a
  by_contra hab
  simp [Pi.single_apply, hab] at this

theorem next_not_back {x : Place} {a b : Fin 4} : x ≠ next (next x a) b := fun h => by
  have := congrArg (fun y : Place => ∑ i, y i) h
  simp [next, Finset.sum_add_distrib] at this
  omega

/-- The little change on the way back from `y` to `x`: that of the link, if there is one. -/
noncomputable def between (u : Place → Turns) (x y : Place) : Matrix (Fin 2) (Fin 2) ℂ :=
  ∑ a, ((if y = next x a then little (u x a) else 0) - if x = next y a then little (u y a) else 0)

theorem between_flip (u : Place → Turns) (x y : Place) : between u y x = -between u x y := by
  simp only [between, ← Finset.sum_neg_distrib, neg_sub]

theorem between_next (u : Place → Turns) (x : Place) (a : Fin 4) : between u x (next x a) = little (u x a) := by
  simp only [between, next_inj, next_not_back, ite_false, sub_zero]
  simp

theorem between_trace (u : Place → Turns) (x y : Place) : trace (between u x y) = 0 := by
  rw [between, trace_sum]
  refine Finset.sum_eq_zero fun a _ => ?_
  split_ifs <;> simp [little_trace]

/-- The way from `x` to `y`. -/
noncomputable def wayOf (u : Place → Turns) (ε : ℝ) (x y : Place) : Matrix (Fin 2) (Fin 2) ℂ := NormedSpace.exp (ε • between u y x)

/-- By how much a step shall differ from a plain one. -/
noncomputable def extra (h : Fin 4 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ := ∑ c, ((sg c * h c : ℝ) : ℂ) • four c

/-- The step from `x` in the direction `a`. -/
noncomputable def markOf (h : Place → Fin 4 → Fin 4 → ℝ) (ε : ℝ) (x : Place) (a : Fin 4) : Matrix (Fin 2) (Fin 2) ℂ := four a + ε • extra (h x a)

theorem exp_back (M : Matrix (Fin 2) (Fin 2) ℂ) : NormedSpace.exp M * NormedSpace.exp (-M) = 1 := by
  rw [Matrix.exp_neg, Matrix.mul_nonsing_inv _ ((isUnit_iff_isUnit_det _).mp (Matrix.isUnit_exp M))]

theorem way_undone (u : Place → Turns) (ε : ℝ) (x y : Place) : wayOf u ε y x * wayOf u ε x y = 1 := by
  have e : ε • between u y x = -(ε • between u x y) := by rw [between_flip u x y, smul_neg]
  rw [wayOf, wayOf, e, exp_back]

theorem way_area (u : Place → Turns) (ε : ℝ) (x y : Place) : (wayOf u ε x y).det = 1 :=
  exp_det (by rw [trace_smul, between_trace, smul_zero])

theorem way_rest (u : Place → Turns) (x y : Place) : wayOf u 0 x y = 1 := by rw [wayOf, zero_smul, NormedSpace.exp_zero]

theorem extra_echo (h : Fin 4 → ℝ) : (extra h)ᴴ = extra h := by
  rw [extra, conjTranspose_sum]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [conjTranspose_smul, four_echo, Complex.star_def, Complex.conj_ofReal]

theorem extra_told (h : Fin 4 → ℝ) (c : Fin 4) : (both (four c) (extra h)).re = h c := by
  rw [extra, both_sum]
  simp only [four_interval, ← Complex.ofReal_mul, ← Complex.ofReal_sum, Complex.ofReal_re]
  rw [Finset.sum_eq_single c (fun b _ hb => by simp [g, Ne.symm hb]) fun hc => absurd (Finset.mem_univ _) hc]
  simp only [g, ite_true]
  linear_combination h c * sg_sq c

theorem both_add {n : ℕ} (X Y Z : Matrix (Fin n) (Fin n) ℂ) : both X (Y + Z) = both X Y + both X Z := by
  simp only [both, Matrix.mul_add, trace_add]
  ring

theorem step_smooth (h : Place → Fin 4 → Fin 4 → ℝ) (x : Place) (a c : Fin 4) :
    HasDerivAt (fun ε : ℝ => (both (four c) (markOf h ε x a)).re) (h x a c) 0 := by
  have e : (fun ε : ℝ => (both (four c) (markOf h ε x a)).re) = fun ε : ℝ => g c a + ε * h x a c := funext fun ε => by
    have s : both (four c) (ε • extra (h x a)) = (ε : ℂ) * both (four c) (extra (h x a)) := by
      simp only [both, Matrix.mul_smul, trace_smul, Complex.real_smul]
      ring
    rw [markOf, both_add, four_interval, s, Complex.add_re, Complex.ofReal_re, Complex.re_ofReal_mul, extra_told]
  rw [e]
  simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (h x a c)).const_add (g c a)

theorem far_smooth {h : Place → Fin 4 → Fin 4 → ℝ} {u : Place → Turns} (turn : ∀ x a c d, u x a d c = -u x a c d) (x : Place) (a b c : Fin 4) :
    HasDerivAt (fun ε : ℝ => (both (four c) (wayOf u ε (next x a) x * markOf h ε (next x a) b * (wayOf u ε (next x a) x)ᴴ)).re)
      (u x a c b + h (next x a) b c) 0 := by
  refine (carried (four c) (between u x (next x a)) (four b) (extra (h (next x a) b))).congr_deriv ?_
  rw [between_next, ← little_turns (turn x a) c b, ← extra_told (h (next x a) b) c, ← Complex.add_re, ← both_add]
  congr 2
  abel

theorem turn_smooth (u : Place → Turns) (x y : Place) (c d : Fin 4) :
    DifferentiableAt ℝ (fun ε : ℝ => (both (four c) (wayOf u ε y x * four d * (wayOf u ε y x)ᴴ)).re) 0 := by
  have d := carried (four c) (between u x y) (four d) 0
  simp only [smul_zero, add_zero] at d
  exact d.differentiableAt

theorem area_kept (u : Place → Turns) (ε : ℝ) (x y : Place) :
    both ((wayOf u ε x y)ᴴ * wayOf u ε x y) ((wayOf u ε x y)ᴴ * wayOf u ε x y) = both (1 : Matrix (Fin 2) (Fin 2) ℂ) 1 := by
  have area : ∀ A : Matrix (Fin 2) (Fin 2) ℂ, both A A = -A.det := fun A => by
    simp only [both, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, det_fin_two]
    ring
  rw [area, area, det_mul, det_conjTranspose, way_area, star_one, one_mul, det_one]

/-- Four plain directions at a place. -/
noncomputable def plainAt (x : Place) : Frame (L := rooms cap) (left cap) (Sum.inl x) where
  way c := four c
  echo c := four_echo c
  interval c d := four_interval c d

/-- A lawful web of finite rooms with ways that tell the steps `h`. -/
noncomputable def worldOf (h : Place → Fin 4 → Fin 4 → ℝ) (u : Place → Turns) (turn : ∀ x a c d, u x a d c = -u x a c d)
    (shut : ∀ x a b c, gap u h x a b c = 0) : Directions (rooms cap) (left cap) where
  spot _ x := Sum.inl x
  small _ _ := (trace_one (n := Fin 2) (R := ℂ)).trans (by simp)
  plain _ x := plainAt x
  way ε x y := wayOf u ε x y
  undone ε x y := way_undone u ε x y
  keeps ε x y := area_kept u ε x y
  step ε x a := markOf h ε x a
  step_echo ε x a := by
    change (four a + ε • extra (h x a))ᴴ = four a + ε • extra (h x a)
    rw [conjTranspose_add, conjTranspose_smul, extra_echo, four_echo, star_trivial]
  rest_way x y c d := by
    change (both (four c) (wayOf u 0 y x * four d * (wayOf u 0 y x)ᴴ)).re = g c d
    rw [way_rest, conjTranspose_one, Matrix.mul_one, Matrix.one_mul, four_interval, Complex.ofReal_re]
  rest_step x a c := by
    change (both (four c) (markOf h 0 x a)).re = g c a
    rw [markOf, zero_smul, add_zero, four_interval, Complex.ofReal_re]
  smooth_way x y c d := turn_smooth u x y c d
  smooth_step x a c := (step_smooth h x a c).differentiableAt
  back x a b c := by
    refine (((step_smooth h x a c).add (far_smooth turn x a b c)).sub ((step_smooth h x b c).add (far_smooth turn x b a c))).congr_deriv ?_
    have s := shut x a b c
    simp only [gap] at s
    linarith

/-- Over this way a smallest record sees what moves as `(t, x, y, z)`. -/
noncomputable def goOf (t x y z : ℝ) : Go :=
  !![(Real.sqrt (t + z) : ℂ), 0; (x + Complex.I * y) / (Real.sqrt (t + z) : ℂ), 1 / (Real.sqrt (t + z) : ℂ)]

theorem both_self (A : Matrix (Fin 2) (Fin 2) ℂ) : both A A = -A.det := by
  simp only [both, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, det_fin_two]
  ring

theorem goOf_det {t z : ℝ} (x y : ℝ) (h : 0 < t + z) : (goOf t x y z).det = 1 := by
  have r : (Real.sqrt (t + z) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr h).ne'
  rw [goOf, det_fin_two_of]
  field_simp
  ring

theorem goOf_square {t x y z : ℝ} (h : 0 < t + z) (unit : t ^ 2 = 1 + x ^ 2 + y ^ 2 + z ^ 2) :
    goOf t x y z * (goOf t x y z)ᴴ = !![(t : ℂ) + z, x - Complex.I * y; x + Complex.I * y, t - z] := by
  have r : (Real.sqrt (t + z) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr h).ne'
  have s : (Real.sqrt (t + z) : ℂ) * (Real.sqrt (t + z) : ℂ) = t + z := by exact_mod_cast Real.mul_self_sqrt h.le
  have c : ((t : ℂ) + z) ≠ 0 := by exact_mod_cast h.ne'
  have star : (goOf t x y z)ᴴ = !![(Real.sqrt (t + z) : ℂ), (x - Complex.I * y) / (Real.sqrt (t + z) : ℂ); 0, 1 / (Real.sqrt (t + z) : ℂ)] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [goOf, conjTranspose_apply, sub_eq_add_neg]
  have u : (t : ℂ) ^ 2 = 1 + x ^ 2 + y ^ 2 + z ^ 2 := by exact_mod_cast unit
  rw [star, goOf]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  · exact s
  · field_simp
  · field_simp
  · have e : (x + Complex.I * y) / (Real.sqrt (t + z) : ℂ) * ((x - Complex.I * y) / (Real.sqrt (t + z) : ℂ)) + (Real.sqrt (t + z) : ℂ)⁻¹ * (Real.sqrt (t + z) : ℂ)⁻¹
        = ((x + Complex.I * y) * (x - Complex.I * y) + 1) / ((Real.sqrt (t + z) : ℂ) * (Real.sqrt (t + z) : ℂ)) := by
      field_simp
    rw [e, s, div_eq_iff c]
    linear_combination (-(y : ℂ) ^ 2) * Complex.I_sq - u

/-- **Any steps at all.** Say how steps shall differ from place to place, beside rest, in any way whatever. There is a lawful web of finite rooms with ways that tell exactly these steps. And in it there are
enough who move: a smallest record can be carried over by a way that tells exact motion, though that way is not undone by its echo. -/
theorem any_steps_are_lawful (h : Place → Fin 4 → Fin 4 → ℝ) : ∃ D : Directions (rooms cap) (left cap), D.steps = h ∧ Enough D := by
  obtain ⟨u, ⟨turn, shut⟩, -⟩ := steps_tell_turns h
  refine ⟨worldOf h u turn shut, funext fun x => funext fun a => funext fun c => (step_smooth h x a c).deriv, fun x => ?_⟩
  have one : ∀ t x1 y z : ℝ, 0 < t + z → t ^ 2 = 1 + x1 ^ 2 + y ^ 2 + z ^ 2 →
      ∃ m : Mover (worldOf h u turn shut) x, ∀ a, m.motion a 0 = ![t, x1, y, z] a := fun t x1 y z pos unit => by
    refine ⟨⟨goOf t x1 y z, ?_⟩, fun a => ?_⟩
    · change both ((goOf t x1 y z)ᴴ * goOf t x1 y z) ((goOf t x1 y z)ᴴ * goOf t x1 y z) = both (1 : Go) 1
      rw [both_self, both_self, det_mul, det_conjTranspose, goOf_det x1 y pos, star_one, one_mul, det_one]
    · change sg a * (both (four a) (goOf t x1 y z * four 0 * (goOf t x1 y z)ᴴ)).re = _
      have f0 : four 0 = 1 := rfl
      rw [f0, Matrix.mul_one, goOf_square pos unit]
      fin_cases a <;> simp [four, both, sg, trace_fin_two] <;> ring
  have all : ∀ k, ∃ m : Mover (worldOf h u turn shut) x, ∀ a, m.motion a 0 = ten k a := fun k => by
    fin_cases k <;> exact one _ _ _ _ (by norm_num) (by norm_num)
  choose m hm using all
  exact ⟨m, hm⟩

/-- The way out to an edge. The first edge is told of one state, the second of the other two. -/
def outOf (i : Fin 2) : Matrix (Fin ((i : ℕ) + 1)) (Fin 3) ℂ := Matrix.of fun r c => if (r : ℕ) + i = c then 1 else 0

/-- Something is done in the ball: two of its three states are made stronger. -/
noncomputable def doneOf (s : ℝ) : Matrix (Fin 3) (Fin 3) ℂ := diagonal ![1, (Real.exp s : ℂ), (Real.exp s : ℂ)]

theorem doneOf_echo (s : ℝ) : (doneOf s)ᴴ * doneOf s = diagonal ![1, ((Real.exp s * Real.exp s : ℝ) : ℂ), ((Real.exp s * Real.exp s : ℝ) : ℂ)] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [doneOf, diagonal_conjTranspose, diagonal_mul_diagonal, ← Complex.exp_conj]

theorem outOf_thing (s : ℝ) (i : Fin 2) : (doneOf s)ᴴ * ((outOf i)ᴴ * outOf i * doneOf s)
    = diagonal (![![1, 0, 0], ![0, ((Real.exp s * Real.exp s : ℝ) : ℂ), ((Real.exp s * Real.exp s : ℝ) : ℂ)]] i) := by
  ext j k
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp [doneOf, outOf, Matrix.mul_apply, Fin.sum_univ_succ, diagonal_apply, conjTranspose_apply, ← Complex.exp_conj]

/-- Balls in which as much is done as `s` says, for every place and everyone who moves. -/
noncomputable def fill {D : Directions (rooms cap) (left cap)} (s : ∀ x, Mover D x → ℝ) : Edges D where
  ball x m := Sum.inr (Sum.inl (x, m.motion))
  kinds := 2
  rim x m i := Sum.inr (Sum.inr (x, m.motion, i))
  out _ _ i := outOf i
  full _ _ i := by
    change outOf i * (outOf i)ᴴ = 1
    fin_cases i <;> ext r c <;> fin_cases r <;> fin_cases c <;> simp [outOf, Matrix.mul_apply, Fin.sum_univ_succ, conjTranspose_apply]
  can_be _ _ i := by
    change trace (1 : Matrix (Fin ((i : ℕ) + 1)) (Fin ((i : ℕ) + 1)) ℂ) ≠ 0
    rw [trace_one, Fintype.card_fin]
    exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero (i : ℕ))
  apart _ _ i j hij := by
    change trace ((outOf j * (outOf i)ᴴ)ᴴ * (outOf j * (outOf i)ᴴ)) = 0
    have z : outOf j * (outOf i)ᴴ = 0 := by
      ext r c
      fin_cases i <;> fin_cases j <;> first | exact absurd rfl hij | (fin_cases r <;> fin_cases c <;> simp [outOf, Matrix.mul_apply, Fin.sum_univ_succ, conjTranspose_apply])
    rw [z, Matrix.mul_zero, trace_zero]
  no_more _ _ := by
    change ∑ i : Fin 2, trace (1 : Matrix (Fin ((i : ℕ) + 1)) (Fin ((i : ℕ) + 1)) ℂ) = trace (1 : Matrix (Fin 3) (Fin 3) ℂ)
    simp [Fin.sum_univ_two]
    norm_num
  bring ε x m := doneOf (ε * s x m)
  at_rest x m := by
    change doneOf (0 * s x m) = (1 : Matrix (Fin 3) (Fin 3) ℂ)
    ext i j
    fin_cases i <;> fin_cases j <;> simp [doneOf]
  still_there ε x m := by
    change trace ((doneOf (ε * s x m))ᴴ * doneOf (ε * s x m)) ≠ 0
    rw [doneOf_echo, trace_diagonal, Fin.sum_univ_three]
    have p := Real.exp_pos (ε * s x m)
    have q : (1 + Real.exp (ε * s x m) * Real.exp (ε * s x m) + Real.exp (ε * s x m) * Real.exp (ε * s x m) : ℝ) ≠ 0 := by positivity
    simpa using (by exact_mod_cast q :
      (1 : ℂ) + ((Real.exp (ε * s x m) * Real.exp (ε * s x m) : ℝ) : ℂ) + ((Real.exp (ε * s x m) * Real.exp (ε * s x m) : ℝ) : ℂ) ≠ 0)
  wide := 1
  wide_pos := one_pos
  draw _ _ _ := 0
  draw_smooth _ _ := continuous_const

/-- How much the doubt changes there that the edge has room for. -/
theorem fill_doubt {D : Directions (rooms cap) (left cap)} (s : ∀ x, Mover D x → ℝ) (x : Place) (m : Mover D x) :
    HasDerivAt (fun ε => (fill s).doubt ε x m) (4 / 9 * s x m * Real.log 2) 0 := by
  have w0 : (fill s).ways x m (0 : Fin 2) = 1 := by
    change (trace (1 : Matrix (Fin 1) (Fin 1) ℂ)).re = 1
    simp
  have w1 : (fill s).ways x m (1 : Fin 2) = 2 := by
    change (trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 2
    simp
  have c1 : ∀ ε, (fill s).chance ε x m (1 : Fin 2) = 2 * Real.exp (2 * (ε * s x m)) / (1 + 2 * Real.exp (2 * (ε * s x m))) := fun ε => by
    change (trace ((doneOf (ε * s x m))ᴴ * ((outOf 1)ᴴ * outOf 1 * doneOf (ε * s x m)))).re / (trace ((doneOf (ε * s x m))ᴴ * doneOf (ε * s x m))).re = _
    have q : Real.exp (2 * (ε * s x m)) = Real.exp (ε * s x m) * Real.exp (ε * s x m) := by rw [← Real.exp_add]; ring_nf
    rw [outOf_thing, doneOf_echo, trace_diagonal, trace_diagonal, Fin.sum_univ_three, Fin.sum_univ_three, q]
    generalize Real.exp (ε * s x m) * Real.exp (ε * s x m) = r
    have n : (![![1, 0, 0], ![0, (r : ℂ), (r : ℂ)]] 1 0 + ![![1, 0, 0], ![0, (r : ℂ), (r : ℂ)]] 1 1 + ![![1, 0, 0], ![0, (r : ℂ), (r : ℂ)]] 1 2).re = 2 * r := by
      simp; ring
    have d : (![1, (r : ℂ), (r : ℂ)] 0 + ![1, (r : ℂ), (r : ℂ)] 1 + ![1, (r : ℂ), (r : ℂ)] 2).re = 1 + 2 * r := by
      simp; ring
    rw [n, d]
  have e : (fun ε => (fill s).doubt ε x m) = fun ε => 2 * Real.exp (2 * (ε * s x m)) / (1 + 2 * Real.exp (2 * (ε * s x m))) * Real.log 2 := funext fun ε => by
    change ∑ i : Fin 2, (fill s).chance ε x m i * Real.log ((fill s).ways x m i) = _
    rw [Fin.sum_univ_two, w0, w1, Real.log_one, mul_zero, zero_add, c1]
  rw [e]
  have x1 : HasDerivAt (fun ε : ℝ => Real.exp (2 * (ε * s x m))) (2 * s x m) 0 := by
    have := ((((hasDerivAt_id (0 : ℝ)).mul_const (s x m)).const_mul 2)).exp
    simpa using this
  have n := x1.const_mul 2
  have d := (x1.const_mul 2).const_add 1
  have nz : 1 + 2 * Real.exp (2 * ((0 : ℝ) * s x m)) ≠ 0 := by positivity
  refine ((n.div d nz).mul_const (Real.log 2)).congr_deriv ?_
  simp only [zero_mul, mul_zero, Real.exp_zero]
  ring

/-- **The law leaves the bet open.** Take these rooms with any steps in them. Something can be done in the balls so that the two rulers agree, at any rate `η` one likes. And something else can be done in them so that they do not.
The law holds in both. So the law alone does not decide it, and that two rulers agree is a bet about nature. -/
theorem the_law_does_not_decide (D : Directions (rooms cap) (left cap)) (η : ℝ) :
    (∃ B : Edges D, TwoRulersAgree B η) ∧ ∃ B : Edges D, ¬ TwoRulersAgree B η := by
  have l : Real.log 2 ≠ 0 := (Real.log_pos one_lt_two).ne'
  let due : ∀ x, Mover D x → ℝ := fun x m =>
    η * (1 ^ 4 * (edge (fun _ => 0) (seenBy m.motion (D.leaves x)) - 2 * room (fun _ => 0) (seenBy m.motion (D.leaves x))))
  refine ⟨⟨fill fun x m => 9 / 4 * due x m / Real.log 2, fun x m => ?_⟩, ⟨fill fun x m => 9 / 4 * due x m / Real.log 2 + 1, fun h => ?_⟩⟩
  · refine (fill_doubt _ x m).congr_deriv ?_
    change _ = due x m
    field_simp
  · have e := (fill_doubt _ 0 (Mover.stay D 0)).unique (h 0 (Mover.stay D 0))
    change _ = due 0 (Mover.stay D 0) at e
    field_simp at e
    have p := Real.log_pos one_lt_two
    nlinarith
/-- Steps that grow shorter in every direction alike, the further out. -/
noncomputable def deep (x : Place) : ℝ := (x 1 : ℝ) ^ 2 + (x 2 : ℝ) ^ 2 + (x 3 : ℝ) ^ 2

/-- By how much `deep` grows with one step. -/
noncomputable def dig (x : Place) (c : Fin 4) : ℝ := if c = 0 then 0 else 2 * (x c : ℝ) + 1

theorem deep_next (x : Place) (a : Fin 4) : deep (x + Pi.single a 1) = deep x + dig x a := by
  fin_cases a <;> simp [deep, dig] <;> ring

theorem dig_next (x : Place) (a c : Fin 4) : dig (x + Pi.single a 1) c = dig x c + if a = c ∧ c ≠ 0 then 2 else 0 := by
  fin_cases a <;> fin_cases c <;> simp [dig] <;> ring

/-- **The bet stands free of the law.** Take any steps at all and any rate. There is a lawful web with these steps and with enough who move, and in it the bet can hold and can fail, while everything else that is put in stays as it is.
So no proof can ever draw the bet from the law and the other premises, nor refute it by them. -/
theorem the_bet_stands_free (h : Place → Fin 4 → Fin 4 → ℝ) (η : ℝ) : ∃ D : Directions (rooms cap) (left cap),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ D.steps = h ∧ Enough D ∧
      (∃ B : Edges D, TwoRulersAgree B η) ∧ ∃ B : Edges D, ¬ TwoRulersAgree B η := by
  obtain ⟨D, hD, enough⟩ := any_steps_are_lawful h
  exact ⟨D, rooms_are_lawful cap, hD, enough, the_law_does_not_decide D η⟩

/-- **A lawful world with matter and with gravity.** One web of finite rooms. Steps, movers, full edges and what is done in the balls are all ways in it, and it obeys the law. The two rulers agree, at the rate `η`. There are enough who move. What the
clocks read is one table: matter at rest, spread evenly, as much as `6 η / π`. And Einstein's equation holds. What is done in the balls was chosen to fit, so this shows that the premises can be met, and not that nature meets them. -/
theorem a_lawful_world_with_gravity {η : ℝ} (hη : 0 < η) : ∃ (D : Directions (rooms cap) (left cap)) (B : Edges D),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ Enough D ∧ TwoRulersAgree B η ∧
      ClocksRead B (fun _ => diagonal ![6 * η / Real.pi, 0, 0, 0]) ∧
      ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • diagonal ![6 * η / Real.pi, 0, 0, 0] := by
  have law := rooms_are_lawful cap
  let h : Place → Fin 4 → Fin 4 → ℝ := fun x a c => -(deep x * if a = c then 1 else 0)
  obtain ⟨D, hD, enough⟩ := any_steps_are_lawful h
  obtain ⟨B, hB⟩ := (the_law_does_not_decide D η).1
  have table : ∀ x, Matrix.of (ein (D.leaves x)) = diagonal ![12, 0, 0, 0] := fun x => by
    let u : Place → Turns := fun x a c d => (if a = d then 1 else 0) * dig x c - (if a = c then 1 else 0) * dig x d
    have only : D.turns = u := by
      refine (steps_tell_turns h).unique ⟨fun y a c d => turns_keep law D y a c d, fun y a b c => hD ▸ no_gap law D y a b c⟩
        ⟨fun y a c d => by simp only [u]; ring, fun y a b c => ?_⟩
      have e : (if b = a then (1 : ℝ) else 0) = if a = b then 1 else 0 := by simp only [eq_comm]
      simp only [gap, h, u, deep_next, e]
      ring
    have K : D.leaves x = fun a b c d => (if b = d then 1 else 0) * (if a = c ∧ c ≠ 0 then (2 : ℝ) else 0) - (if b = c then 1 else 0) * (if a = d ∧ d ≠ 0 then 2 else 0)
        - (if a = d then 1 else 0) * (if b = c ∧ c ≠ 0 then 2 else 0) + (if a = c then 1 else 0) * (if b = d ∧ d ≠ 0 then 2 else 0) := by
      rw [loops_from_links law D x, only]
      funext a b c d
      simp only [face, u, dig_next]
      ring
    ext i j
    rw [Matrix.of_apply, K]
    fin_cases i <;> fin_cases j <;> simp [ein, ric, all, g, sg, Fin.sum_univ_four] <;> norm_num
  have pi := Real.pi_pos
  have c0 : (8 * Real.pi * (1 / (4 * η))) ≠ 0 := by positivity
  have fit : ∀ x, Matrix.of (ein (D.leaves x)) = (8 * Real.pi * (1 / (4 * η))) • diagonal ![6 * η / Real.pi, 0, 0, 0] := fun x => by
    rw [table x, ← diagonal_smul]
    congr 1
    ext i
    fin_cases i <;> simp
    field_simp
    norm_num
  obtain ⟨T, hT, e, -⟩ := (gravity_in_a_lawful_web law B hη).mp hB
  have same : T = fun _ => diagonal ![6 * η / Real.pi, 0, 0, 0] := funext fun x => by
    have := (e x).symm.trans (fit x)
    exact smul_right_injective _ c0 this
  exact ⟨D, B, law, enough, hB, same ▸ hT, fit⟩

end World

end InsideKernel.FromTheLaw
