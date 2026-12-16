import Mathlib

/-!
# Which balls to compare

`gravity_from_two_rulers` says that two tables are one. The first tells by how much the edge of a small ball falls short of what
it would be if loops left nothing. Short, compared with which ball? Nobody inside has a yardstick, so this has to be settled
from inside as well.

A ball is drawn by some rule. *Everything whose echo is back within a given time* is one rule, and there are others. Let the rule
put the edge at the distance `1 + δ n` in the direction `n`, to first order. No formula for a ball is taken from anywhere. There is
only this: two neighbours who go the same way have a ladder of small loops between them, and the gap bends by what each rung
leaves. The edge, the room inside and the way of an echo are three such ladders, added up.

* `ladder_bends`, `ladder_rays`, `ladder_moments`: what a ladder of small loops does to a gap.
* `same_echo_time`: compare balls with the same echo time. Their edges differ by one number, the same for everyone, however they
  move. That is no table, and it cannot say what anybody holds. (Gibbons and Solodukhin found this in 2007.)
* `same_room`: compare balls with the same room inside. Their edges differ by Einstein's table, as each mover sees it, by
  whatever rule the balls were drawn.
* `the_rule_does_not_matter_iff`: charge a ball `c` for each unit of its room. The rule by which it was drawn stops to matter
  exactly if `c = 2`, and `c = 2` says: compare at the same room.
* `the_account_is_kept_iff`: draw the balls by echoes, and ask that what goes in comes out, in every world. That holds exactly if `c = 2`.
* `one_price`: so the two demands ask for one price. And at any other price nothing that is at rest could be gathered anywhere:
  `no_stars_at_another_price`.
* `drawn_by_helpers`: whoever has helpers all along the rays can draw by their short echoes, one after the other. Then the table is
  Einstein's at every price, but the number in front of it is another one for each price. Only at `2` it is the number that echoes give.
* `content_is_kept`: where the edge pays for content, content cannot come from nothing, because round a box every side is walked
  there and back (`round_a_box`).

The clock has no choice either. It has to take light to light and stand still at the edge, and `only_one_clock_for_a_ball` does. What it reads
of one unit of content everywhere is the number that the edge pays (`weight_of_a_ball`).

And what small loops leave is worked out as well, from steps alone. *Whoever is back is back*: a small loop leaves a turn and no gap.

* `steps_tell_turns`: say how steps differ from place to place. Then there is exactly one way to carry directions along.
* `pairs_alike`: what small loops leave treats its two pairs alike. That is no premise any more.
* `where_is_a_name`: move every place by a little. Steps change, and no loop notices.
* `what_goes_in_comes_out`: the account, place by place. `gravity_from_steps` puts it all together.
-/

open Finset Real

namespace InsideKernel.Balls

/-! ## What small loops leave -/

/-- A table with three places: a direction to go in, and a plane to turn in. -/
abbrev Turns := Fin 4 → Fin 4 → Fin 4 → ℝ

/-- A table with four places. -/
abbrev Loops := Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ

/-- The signs of the interval: one minus and three plus. They come from the smallest record. -/
def sg : Fin 4 → ℝ := ![-1, 1, 1, 1]

/-- The table of the interval. -/
def g (a b : Fin 4) : ℝ := if a = b then sg a else 0

/-- What small loops leave. `K a b c d`: walk a small loop with the sides `a` and `b`, along `b` first, and the direction `d` comes back
turned towards `c`. Walked the other way the loop leaves the opposite, and what turns keeps every interval. -/
structure Leaves (K : Loops) : Prop where
  back : ∀ a b c d, K b a c d = -K a b c d
  turn : ∀ a b c d, K a b d c = -K a b c d

/-- One pair of places added up: Ricci's table. -/
def ric (K : Loops) (b d : Fin 4) : ℝ := ∑ a, sg a * K a b a d

/-- Everything added up: one number. -/
def all (K : Loops) : ℝ := ∑ b, sg b * ric K b b

/-- Einstein's table. -/
noncomputable def ein (K : Loops) (b d : Fin 4) : ℝ := ric K b d - all K / 2 * g b d

/-- What someone who moves as `u` sees of a table. -/
def own (S : Fin 4 → Fin 4 → ℝ) (u : Fin 4 → ℝ) : ℝ := ∑ i, ∑ j, S i j * u i * u j

theorem sg_sq (a : Fin 4) : sg a * sg a = 1 := by fin_cases a <;> simp [sg]

/-! ## Looking all round -/

/-- The direction at the height `θ` and the turn `φ`. -/
noncomputable def look (θ φ : ℝ) : Fin 3 → ℝ := ![sin θ * cos φ, sin θ * sin φ, cos θ]

/-- Look in every direction and add up what you see. -/
noncomputable def allRound (f : (Fin 3 → ℝ) → ℝ) : ℝ :=
  ∫ θ in (0 : ℝ)..π, ∫ φ in (0 : ℝ)..(2 * π), f (look θ φ) * sin θ

theorem continuous_look : Continuous fun p : ℝ × ℝ => look p.1 p.2 := by
  refine continuous_pi fun i => ?_
  fin_cases i <;> simp [look] <;> fun_prop

theorem continuous_seen {f : (Fin 3 → ℝ) → ℝ} (hf : Continuous f) :
    Continuous fun p : ℝ × ℝ => f (look p.1 p.2) * sin p.1 :=
  (hf.comp continuous_look).mul (continuous_sin.comp continuous_fst)

/-- Adding up all round keeps sums and multiples. -/
theorem allRound_lin {f h : (Fin 3 → ℝ) → ℝ} (hf : Continuous f) (hh : Continuous h) (a b : ℝ) :
    allRound (fun n => a * f n + b * h n) = a * allRound f + b * allRound h := by
  have cf := continuous_seen hf
  have ch := continuous_seen hh
  have inner : ∀ θ : ℝ, (∫ φ in (0 : ℝ)..(2 * π), (a * f (look θ φ) + b * h (look θ φ)) * sin θ)
      = a * (∫ φ in (0 : ℝ)..(2 * π), f (look θ φ) * sin θ) + b * ∫ φ in (0 : ℝ)..(2 * π), h (look θ φ) * sin θ := by
    intro θ
    rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_add]
    · exact intervalIntegral.integral_congr fun φ _ => by ring
    · exact (continuous_const.mul (cf.comp (Continuous.prodMk_right θ))).intervalIntegrable _ _
    · exact (continuous_const.mul (ch.comp (Continuous.prodMk_right θ))).intervalIntegrable _ _
  have of : Continuous fun θ : ℝ => ∫ φ in (0 : ℝ)..(2 * π), f (look θ φ) * sin θ :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous' (by exact cf) _ _
  have oh : Continuous fun θ : ℝ => ∫ φ in (0 : ℝ)..(2 * π), h (look θ φ) * sin θ :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous' (by exact ch) _ _
  unfold allRound
  simp_rw [inner]
  have af : Continuous fun θ : ℝ => a * ∫ φ in (0 : ℝ)..(2 * π), f (look θ φ) * sin θ := continuous_const.mul of
  have bh : Continuous fun θ : ℝ => b * ∫ φ in (0 : ℝ)..(2 * π), h (look θ φ) * sin θ := continuous_const.mul oh
  rw [intervalIntegral.integral_add (af.intervalIntegrable _ _) (bh.intervalIntegrable _ _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]

/-- Something that depends on the direction through pairs of its parts. -/
def pairs (Q : Fin 3 → Fin 3 → ℝ) (n : Fin 3 → ℝ) : ℝ := ∑ i, ∑ j, Q i j * n i * n j

theorem continuous_pairs (Q : Fin 3 → Fin 3 → ℝ) : Continuous (pairs Q) := by
  unfold pairs
  fun_prop

/-- All round, only the part that treats all directions alike is left. Three looks at right angles would have told as much. -/
theorem allRound_pairs (Q : Fin 3 → Fin 3 → ℝ) : allRound (pairs Q) = 4 * π / 3 * ∑ i, Q i i := by
  have inner : ∀ θ : ℝ, (∫ φ in (0 : ℝ)..(2 * π), pairs Q (look θ φ) * sin θ)
      = sin θ * (π * (Q 0 0 + Q 1 1) * sin θ ^ 2 + 2 * π * Q 2 2 * cos θ ^ 2) := by
    intro θ
    have h : ∀ φ : ℝ, HasDerivAt (fun x : ℝ => sin θ * (Q 0 0 * sin θ ^ 2 * ((x + sin x * cos x) / 2)
        + Q 1 1 * sin θ ^ 2 * ((x - sin x * cos x) / 2) + Q 2 2 * cos θ ^ 2 * x
        + (Q 0 1 + Q 1 0) * sin θ ^ 2 * (sin x ^ 2 / 2) + (Q 0 2 + Q 2 0) * (sin θ * cos θ) * sin x
        - (Q 1 2 + Q 2 1) * (sin θ * cos θ) * cos x)) (pairs Q (look θ φ) * sin θ) φ := by
      intro φ
      have s := hasDerivAt_sin φ
      have c := hasDerivAt_cos φ
      have x := hasDerivAt_id' φ
      have sc := s.mul c
      have one := ((x.add sc).div_const 2).const_mul (Q 0 0 * sin θ ^ 2)
      have two := ((x.sub sc).div_const 2).const_mul (Q 1 1 * sin θ ^ 2)
      have three := x.const_mul (Q 2 2 * cos θ ^ 2)
      have four := ((s.pow 2).div_const 2).const_mul ((Q 0 1 + Q 1 0) * sin θ ^ 2)
      have five := s.const_mul ((Q 0 2 + Q 2 0) * (sin θ * cos θ))
      have six := c.const_mul ((Q 1 2 + Q 2 1) * (sin θ * cos θ))
      refine (((((one.add two).add three).add four).add five).sub six |>.const_mul (sin θ)).congr_deriv ?_
      have e := sin_sq_add_cos_sq φ
      simp only [pairs, look, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons]
      push_cast
      linear_combination (-(sin θ * sin θ ^ 2 * (Q 0 0 + Q 1 1) / 2)) * e
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun φ _ => h φ)
      (((continuous_seen (continuous_pairs Q)).comp (Continuous.prodMk_right θ)).intervalIntegrable _ _)]
    simp only [sin_two_pi, cos_two_pi, sin_zero, cos_zero]
    ring
  unfold allRound
  simp_rw [inner]
  have h : ∀ θ : ℝ, HasDerivAt (fun x : ℝ => π * (Q 0 0 + Q 1 1) * (-cos x + cos x ^ 3 / 3) - 2 * π * Q 2 2 * (cos x ^ 3 / 3))
      (sin θ * (π * (Q 0 0 + Q 1 1) * sin θ ^ 2 + 2 * π * Q 2 2 * cos θ ^ 2)) θ := by
    intro θ
    have c := hasDerivAt_cos θ
    have all := ((c.neg.add ((c.pow 3).div_const 3)).const_mul (π * (Q 0 0 + Q 1 1))).sub
      (((c.pow 3).div_const 3).const_mul (2 * π * Q 2 2))
    refine all.congr_deriv ?_
    have e := sin_sq_add_cos_sq θ
    push_cast
    linear_combination (-(sin θ * π * (Q 0 0 + Q 1 1))) * e
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun θ _ => h θ)
    ((by fun_prop : Continuous fun θ : ℝ =>
      sin θ * (π * (Q 0 0 + Q 1 1) * sin θ ^ 2 + 2 * π * Q 2 2 * cos θ ^ 2)).intervalIntegrable _ _)]
  simp only [cos_pi, cos_zero, Fin.sum_univ_three]
  ring

/-! ## A ladder of small loops -/

/-- **A ladder of small loops.** Two neighbours go the same way, and `y` is the gap between them. Between them lies a ladder. Each rung is a
small loop: along, across, back, and across again. What it leaves is `k` for each unit of its size, so `k * y x` for a rung at `x`, and it
turns the neighbour's heading by that much. To first order the turns add up along the way. This is how much the gap has changed at `s`. -/
noncomputable def ladder (k : ℝ) (y : ℝ → ℝ) (s : ℝ) : ℝ := ∫ x in (0 : ℝ)..s, (s - x) * (k * y x)

/-- **The gap bends at every rung by what that rung leaves.** -/
theorem ladder_bends (k : ℝ) {y : ℝ → ℝ} (hy : Continuous y) (s : ℝ) :
    HasDerivAt (ladder k y) (∫ x in (0 : ℝ)..s, k * y x) s ∧
      HasDerivAt (fun s => ∫ x in (0 : ℝ)..s, k * y x) (k * y s) s := by
  have c : Continuous fun x => k * y x := continuous_const.mul hy
  have cx : Continuous fun x => x * (k * y x) := continuous_id.mul c
  have d := (c.integral_hasStrictDerivAt 0 s).hasDerivAt
  have dx := (cx.integral_hasStrictDerivAt 0 s).hasDerivAt
  refine ⟨?_, d⟩
  have e : ladder k y = fun s => s * (∫ x in (0 : ℝ)..s, k * y x) - ∫ x in (0 : ℝ)..s, x * (k * y x) := by
    funext s
    have cs : Continuous fun x => s * (k * y x) := continuous_const.mul c
    rw [ladder, ← intervalIntegral.integral_const_mul,
      ← intervalIntegral.integral_sub (cs.intervalIntegrable _ _) (cx.intervalIntegrable _ _)]
    exact intervalIntegral.integral_congr fun x _ => by ring
  rw [e]
  refine (((hasDerivAt_id' s).mul d).sub dx).congr_deriv ?_
  ring

/-- Two rays from one place. The gap grows with the way, and the ladder changes it by `k s ^ 3 / 6`. -/
theorem ladder_rays (k s : ℝ) : ladder k (fun x => x) s = k * s ^ 3 / 6 := by
  have e : ∀ x : ℝ, (s - x) * (k * x) = k * s * x ^ 1 - k * x ^ 2 := fun x => by ring
  unfold ladder
  simp_rw [e]
  rw [intervalIntegral.integral_sub ((by fun_prop : Continuous fun x : ℝ => k * s * x ^ 1).intervalIntegrable _ _)
    ((by fun_prop : Continuous fun x : ℝ => k * x ^ 2).intervalIntegrable _ _), intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, integral_pow, integral_pow]
  norm_num
  ring

/-- Two moments of one clock, carried out along a ray. The gap starts as `1`, and the ladder changes it by `k s ^ 2 / 2`. So clocks out there
and the clock here do not keep step. -/
theorem ladder_moments (k s : ℝ) : ladder k (fun _ => 1) s = k * s ^ 2 / 2 := by
  have e : ∀ x : ℝ, (s - x) * (k * 1) = k * s * x ^ 0 - k * x ^ 1 := fun x => by ring
  unfold ladder
  simp_rw [e]
  rw [intervalIntegral.integral_sub ((by fun_prop : Continuous fun x : ℝ => k * s * x ^ 0).intervalIntegrable _ _)
    ((by fun_prop : Continuous fun x : ℝ => k * x ^ 1).intervalIntegrable _ _), intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, integral_pow, integral_pow]
  norm_num
  ring

/-! ## The edge and the room of a small ball -/

/-- What the rungs leave between rays in the direction `n` and their neighbours, added up over the three directions across one's own time.
(Along the ray itself there is no rung, and that term is zero.) -/
def bend (K : Loops) : (Fin 3 → ℝ) → ℝ := pairs fun i j => ∑ k : Fin 3, K k.succ i.succ k.succ j.succ

/-- What the rungs leave between two moments of one's own clock, along the ray `n`. -/
def tide (K : Loops) : (Fin 3 → ℝ) → ℝ := pairs fun i j => K i.succ 0 j.succ 0

/-- **The rule of echoes.** At the distance `s` clocks go faster than here by what the ladder between two moments leaves. Light keeps pace with
the clocks out there. So in half the time of an echo it gets further than `1` by all of this together. -/
noncomputable def echo (K : Loops) (n : Fin 3 → ℝ) : ℝ := ∫ s in (0 : ℝ)..1, ladder (tide K n) (fun _ => 1) s

/-- **How much the edge of a small ball is changed**, to first order, if it was drawn by the rule `δ`. A patch of the edge is one gap times
another, each of them `1 + δ` and what its ladder adds. The time is `1` each way. -/
noncomputable def edge (δ : (Fin 3 → ℝ) → ℝ) (K : Loops) : ℝ := allRound fun n => 2 * δ n + ladder (-bend K n) (fun x => x) 1

/-- **How much the room inside is changed**, to first order: the same patches, at every distance `s` up to the edge. -/
noncomputable def room (δ : (Fin 3 → ℝ) → ℝ) (K : Loops) : ℝ :=
  allRound fun n => δ n + ∫ s in (0 : ℝ)..1, s * ladder (-bend K n) (fun x => x) s

theorem echo_eq (K : Loops) (n : Fin 3 → ℝ) : echo K n = tide K n / 6 := by
  have e : ∀ s : ℝ, tide K n * s ^ 2 / 2 = tide K n / 2 * s ^ 2 := fun s => by ring
  simp_rw [echo, ladder_moments, e]
  rw [intervalIntegral.integral_const_mul, integral_pow]
  norm_num
  ring

theorem edge_eq (δ : (Fin 3 → ℝ) → ℝ) (K : Loops) : edge δ K = allRound fun n => 2 * δ n - bend K n / 6 := by
  simp_rw [edge, ladder_rays]
  exact congrArg allRound (funext fun n => by ring)

theorem room_eq (δ : (Fin 3 → ℝ) → ℝ) (K : Loops) : room δ K = allRound fun n => δ n - bend K n / 30 := by
  have e : ∀ (b s : ℝ), s * (-b * s ^ 3 / 6) = -b / 6 * s ^ 4 := fun b s => by ring
  simp_rw [room, ladder_rays, e]
  refine congrArg allRound (funext fun n => ?_)
  rw [intervalIntegral.integral_const_mul, integral_pow]
  norm_num
  ring

theorem continuous_bend (K : Loops) : Continuous (bend K) := continuous_pairs _

theorem continuous_echo (K : Loops) : Continuous (echo K) := by
  rw [show echo K = fun n => tide K n / 6 from funext (echo_eq K)]
  exact (continuous_pairs _).div_const 6

/-- Charge a ball `c` for each unit of its room. The rule by which it was drawn enters with the weight `2 - c`. -/
theorem priced {δ : (Fin 3 → ℝ) → ℝ} (hδ : Continuous δ) (K : Loops) (c : ℝ) :
    edge δ K - c * room δ K
      = (2 - c) * allRound δ - (5 - c) * (2 * π / 45) * ∑ i : Fin 3, ∑ k : Fin 3, K k.succ i.succ k.succ i.succ := by
  have e : edge δ K = 2 * allRound δ + (-1 / 6) * allRound (bend K) := by
    rw [edge_eq, ← allRound_lin hδ (continuous_bend K)]
    exact congrArg allRound (funext fun n => by ring)
  have r : room δ K = 1 * allRound δ + (-1 / 30) * allRound (bend K) := by
    rw [room_eq, ← allRound_lin hδ (continuous_bend K)]
    exact congrArg allRound (funext fun n => by ring)
  rw [e, r, bend, allRound_pairs]
  ring

/-- **What loops leave across one's own time is twice Einstein's table**, as the one at rest sees it. -/
theorem across {K : Loops} (h : Leaves K) : ∑ i : Fin 3, ∑ k : Fin 3, K k.succ i.succ k.succ i.succ = 2 * ein K 0 0 := by
  have z : K 0 0 0 0 = 0 := by linarith [h.back 0 0 0 0]
  have s : ∀ b, K 0 b 0 b = K b 0 b 0 := fun b => by rw [h.back b 0 0 b, h.turn b 0 b 0, neg_neg]
  simp only [ein, all, ric, g, Fin.sum_univ_succ, Fin.sum_univ_zero]
  simp only [sg, Matrix.cons_val_zero, Matrix.cons_val_succ, ite_true, s, z]
  ring

/-- All round, the rule of echoes adds up to what loops leave with one side along one's own time. -/
theorem allRound_echo {K : Loops} (h : Leaves K) : allRound (echo K) = 2 * π / 9 * ric K 0 0 := by
  have z : K 0 0 0 0 = 0 := by linarith [h.back 0 0 0 0]
  have e : allRound (echo K) = (1 / 6) * allRound (tide K) + 0 * allRound (tide K) := by
    rw [← allRound_lin (f := tide K) (h := tide K) (continuous_pairs _) (continuous_pairs _)]
    exact congrArg allRound (funext fun n => by rw [echo_eq]; ring)
  rw [e, tide, allRound_pairs]
  simp only [ric, Fin.sum_univ_succ, Fin.sum_univ_zero]
  simp only [sg, Matrix.cons_val_zero, Matrix.cons_val_succ, z]
  ring

/-! ## However one moves -/

/-- The own directions of someone who moves. Column `0` is the motion, and the others are at rest with it. Between them they keep
every interval. -/
def Own (L : Matrix (Fin 4) (Fin 4) ℝ) : Prop := ∀ i j, ∑ a, sg a * L a i * L a j = g i j

/-- What small loops leave, told in the own directions of the mover. -/
def seenBy (L : Matrix (Fin 4) (Fin 4) ℝ) (K : Loops) : Loops := fun i j k l =>
  ∑ a, ∑ b, ∑ c, ∑ d, L a i * L b j * L c k * L d l * K a b c d

theorem Own.complete {L : Matrix (Fin 4) (Fin 4) ℝ} (h : Own L) (a c : Fin 4) : ∑ i, sg i * L a i * L c i = g a c := by
  have one : (Matrix.diagonal sg * L.transpose * Matrix.diagonal sg) * L = 1 := by
    ext i j
    rw [Matrix.mul_apply]
    simp only [Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.transpose_apply]
    calc ∑ x, sg i * L x i * sg x * L x j = sg i * ∑ x, sg x * L x i * L x j := by
          rw [mul_sum]; exact sum_congr rfl fun x _ => by ring
      _ = _ := by
          rw [h i j, g]
          by_cases e : i = j
          · subst e
            simp [sg_sq]
          · simp [e]
  have other : L * (Matrix.diagonal sg * L.transpose * Matrix.diagonal sg) = 1 := mul_eq_one_comm.mp one
  have two := congr_fun (congr_fun other a) c
  rw [Matrix.mul_apply] at two
  simp only [Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.transpose_apply] at two
  calc ∑ i, sg i * L a i * L c i = sg c * ∑ i, L a i * (sg i * L c i * sg c) := by
        rw [mul_sum]
        exact sum_congr rfl fun i _ => by linear_combination (-(sg i * L a i * L c i)) * sg_sq c
    _ = _ := by
        rw [two, g]
        by_cases e : a = c
        · subst e
          simp
        · simp [e]

theorem Leaves.seenBy {K : Loops} (h : Leaves K) (L : Matrix (Fin 4) (Fin 4) ℝ) : Leaves (seenBy L K) where
  back i j k l := by
    simp only [Balls.seenBy, ← sum_neg_distrib]
    rw [sum_comm]
    refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => sum_congr rfl fun c _ => sum_congr rfl fun d _ => ?_
    rw [h.back a b c d]
    ring
  turn i j k l := by
    simp only [Balls.seenBy, ← sum_neg_distrib]
    refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun c _ => sum_congr rfl fun d _ => ?_
    rw [h.turn a b c d]
    ring

/-- Ricci's table is a table for everyone. -/
theorem ric_seenBy {L : Matrix (Fin 4) (Fin 4) ℝ} (h : Own L) (K : Loops) (j l : Fin 4) :
    ric (seenBy L K) j l = ∑ b, ∑ d, ric K b d * L b j * L d l := by
  calc ric (seenBy L K) j l
      = ∑ a, ∑ b, ∑ c, ∑ d, (∑ i, sg i * L a i * L c i) * (L b j * L d l * K a b c d) := by
        simp only [ric, seenBy, mul_sum, sum_mul]
        rw [sum_comm]; refine sum_congr rfl fun a _ => ?_
        rw [sum_comm]; refine sum_congr rfl fun b _ => ?_
        rw [sum_comm]; refine sum_congr rfl fun c _ => ?_
        rw [sum_comm]; refine sum_congr rfl fun d _ => sum_congr rfl fun i _ => by ring
    _ = ∑ a, ∑ b, ∑ d, sg a * (L b j * L d l * K a b a d) := by
        refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
        simp only [h.complete, g, ite_mul, zero_mul]
        rw [sum_comm]
        refine sum_congr rfl fun d _ => ?_
        simp
    _ = _ := by
        simp only [ric, sum_mul]
        rw [sum_comm]; refine sum_congr rfl fun b _ => ?_
        rw [sum_comm]; refine sum_congr rfl fun d _ => sum_congr rfl fun a _ => by ring

/-- The one number is the same for everyone. -/
theorem all_seenBy {L : Matrix (Fin 4) (Fin 4) ℝ} (h : Own L) (K : Loops) : all (seenBy L K) = all K := by
  calc all (seenBy L K) = ∑ b, ∑ d, (∑ j, sg j * L b j * L d j) * ric K b d := by
        simp only [all, ric_seenBy h, mul_sum, sum_mul]
        rw [sum_comm]; refine sum_congr rfl fun b _ => ?_
        rw [sum_comm]; refine sum_congr rfl fun d _ => sum_congr rfl fun j _ => by ring
    _ = _ := by
        simp only [h.complete, g, ite_mul, zero_mul, all]
        exact sum_congr rfl fun b _ => by simp

/-- What the mover finds at rest with themself is what anyone sees of Einstein's table along that motion. -/
theorem ein_seenBy {L : Matrix (Fin 4) (Fin 4) ℝ} (h : Own L) (K : Loops) :
    ein (seenBy L K) 0 0 = own (ein K) fun a => L a 0 := by
  have gg : ∑ b, ∑ d, g b d * L b 0 * L d 0 = g 0 0 := by
    rw [← h 0 0]
    refine sum_congr rfl fun b _ => ?_
    simp [g, ite_mul]
  simp only [ein, own, ric_seenBy h, all_seenBy h]
  rw [← gg, mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun b _ => ?_
  rw [mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun d _ => by ring

/-- **The same echo time tells one number.** Compare balls whose echoes are back within the same time. Their edges differ by one
number, and it is the same for everyone, however they move. So this comparison cannot say what anybody holds. -/
theorem same_echo_time {K : Loops} (hK : Leaves K) {L : Matrix (Fin 4) (Fin 4) ℝ} (hL : Own L) :
    edge (echo (seenBy L K)) (seenBy L K) = -(2 * π / 9) * all K := by
  have p := priced (continuous_echo (seenBy L K)) (seenBy L K) 0
  rw [across (hK.seenBy L), allRound_echo (hK.seenBy L)] at p
  rw [← all_seenBy hL K]
  have z : ein (seenBy L K) 0 0 = ric (seenBy L K) 0 0 + all (seenBy L K) / 2 := by simp [ein, g, sg]
  rw [z] at p
  linear_combination p

/-- **The same room tells Einstein's table.** Compare balls with the same room inside. Their edges differ by Einstein's table, as
the mover sees it, and it does not matter by which rule `δ` the balls were drawn. -/
theorem same_room {K : Loops} (hK : Leaves K) {L : Matrix (Fin 4) (Fin 4) ℝ} (hL : Own L) {δ : (Fin 3 → ℝ) → ℝ}
    (hδ : Continuous δ) :
    edge δ (seenBy L K) - 2 * room δ (seenBy L K) = -(4 * π / 15) * own (ein K) fun a => L a 0 := by
  rw [priced hδ, across (hK.seenBy L), ein_seenBy hL]
  ring

/-- **Drawn by helpers.** Helpers stand all along the rays. Each measures the short echo to the next, and all rays are made equally long. Then
the table is Einstein's at every price, and only the number in front of it depends on the price. -/
theorem drawn_by_helpers {K : Loops} (hK : Leaves K) {L : Matrix (Fin 4) (Fin 4) ℝ} (hL : Own L) (c : ℝ) :
    edge (fun _ => 0) (seenBy L K) - c * room (fun _ => 0) (seenBy L K) = -((5 - c) * (4 * π / 45)) * own (ein K) fun a => L a 0 := by
  have z : allRound (fun _ => 0) = 0 := by simp [allRound]
  rw [priced continuous_const, across (hK.seenBy L), ein_seenBy hL, z]
  ring

/-! ## The price of room -/

/-- The table that echoes fit if a ball is charged `c` for each unit of its room. -/
noncomputable def table (c : ℝ) (K : Loops) (b d : Fin 4) : ℝ := 3 * c * ric K b d - (5 - c) * all K * g b d

/-- Draw the balls by echoes and charge `c` for each unit of room. At `0` the table is one number. At `2` it is six times
Einstein's. -/
theorem priced_by_echo {K : Loops} (hK : Leaves K) {L : Matrix (Fin 4) (Fin 4) ℝ} (hL : Own L) (c : ℝ) :
    edge (echo (seenBy L K)) (seenBy L K) - c * room (echo (seenBy L K)) (seenBy L K)
      = -(2 * π / 45) * own (table c K) fun a => L a 0 := by
  have t : own (table c K) (fun a => L a 0) = 3 * c * ric (seenBy L K) 0 0 + (5 - c) * all K := by
    have gg : ∑ b, ∑ d, g b d * L b 0 * L d 0 = -1 := by
      have : g 0 0 = -1 := by simp [g, sg]
      rw [← this, ← hL 0 0]
      refine sum_congr rfl fun b _ => ?_
      simp [g, ite_mul]
    have : (5 - c) * all K = -((5 - c) * all K) * ∑ b, ∑ d, g b d * L b 0 * L d 0 := by rw [gg]; ring
    rw [this, ric_seenBy hL, own, mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun b _ => ?_
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun d _ => by simp only [table]; ring
  have z : ein (seenBy L K) 0 0 = ric (seenBy L K) 0 0 + all (seenBy L K) / 2 := by simp [ein, g, sg]
  rw [priced (continuous_echo _), across (hK.seenBy L), allRound_echo (hK.seenBy L), t, z, all_seenBy hL]
  ring

/-- At the price `2` the table is Einstein's. -/
theorem table_two (K : Loops) (b d : Fin 4) : table 2 K b d = 6 * ein K b d := by
  simp only [table, ein]
  ring

/-- **The rule does not matter.** Nobody can say by which rule a ball ought to be drawn. The answer is free of the rule exactly if
a ball is charged `2` for each unit of its room. -/
theorem the_rule_does_not_matter_iff (c : ℝ) :
    (∀ δ δ' : (Fin 3 → ℝ) → ℝ, Continuous δ → Continuous δ' → ∀ K : Loops,
      edge δ K - c * room δ K = edge δ' K - c * room δ' K) ↔ c = 2 := by
  constructor
  · intro h
    have one := h _ _ (continuous_pairs fun i j => if i = j then 1 else 0) (continuous_pairs fun _ _ => 0) 0
    rw [priced (continuous_pairs _), priced (continuous_pairs _), allRound_pairs, allRound_pairs] at one
    simp only [ite_true, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one, mul_zero] at one
    have : (2 - c) * (4 * π) = 0 := by push_cast at one; linarith
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · exact absurd h (by positivity)
  · rintro rfl δ δ' hδ hδ' K
    rw [priced hδ, priced hδ']
    ring

/-! ## The account is kept -/

/-- **Round a box.** A box has twelve links, and from one corner to the opposite one there are six ways. Two ways next to each other differ
by one face. So walk round the six faces one after the other, each time from the same corner. After the sixth you are back at the first
way, and nothing is left, whatever the links may be. (`y_x` is the link in the direction `y` that starts where `x` has led.) -/
theorem round_a_box {G : Type*} [Group G] (x y z x_y x_z y_x y_z z_x z_y x_yz y_xz z_xy : G) :
    (x * y_x * z_xy * y_xz⁻¹ * z_x⁻¹ * x⁻¹) * (x * z_x * x_z⁻¹ * z⁻¹) * (z * x_z * y_xz * x_yz⁻¹ * y_z⁻¹ * z⁻¹) *
      (z * y_z * z_y⁻¹ * y⁻¹) * (y * z_y * x_yz * z_xy⁻¹ * x_y⁻¹ * y⁻¹) * (y * x_y * y_x⁻¹ * x⁻¹) = 1 := by
  group

/-- How what small loops leave changes from place to place: `D e` is the change along `e`. Walk round all faces of a small box. Every
side is walked there and back, so nothing is left (`round_a_box`). For a very small box that is `box`. -/
structure Drift (D : Fin 4 → Loops) : Prop where
  leaves : ∀ e, Leaves (D e)
  pair : ∀ e a b c d, D e c d a b = D e a b c d
  box : ∀ e a b c d, D e a b c d + D a b e c d + D b e a c d = 0

/-- What leaks out of a small box if `S` tells what is inside, and `S e` how that changes along `e`. It is zero if what goes in
comes out. -/
def leak (S : Fin 4 → Fin 4 → Fin 4 → ℝ) (d : Fin 4) : ℝ := ∑ a, sg a * S a a d

/-- The change of the one number is twice what leaks out of Ricci's table. -/
theorem Drift.ric_leaks {D : Fin 4 → Loops} (h : Drift D) (d : Fin 4) : all (D d) = 2 * leak (fun e => ric (D e)) d := by
  have s : ∀ a b, D d a b a b = D a b a b d + D b a b a d := by
    intro a b
    have round := h.box d a b a b
    have p1 := h.pair a a b b d
    have p2 := h.pair b a b d a
    have q1 := (h.leaves a).back a b b d
    have q2 := (h.leaves b).turn a b a d
    linarith
  calc all (D d) = ∑ b, ∑ a, sg b * sg a * (D a b a b d + D b a b a d) := by
        simp only [all, ric, mul_sum]
        exact sum_congr rfl fun b _ => sum_congr rfl fun a _ => by rw [s a b]; ring
    _ = ∑ b, ∑ a, sg b * sg a * D a b a b d + ∑ b, ∑ a, sg b * sg a * D b a b a d := by
        rw [← sum_add_distrib]
        exact sum_congr rfl fun b _ => by rw [← sum_add_distrib]; exact sum_congr rfl fun a _ => by ring
    _ = _ := by
        rw [sum_comm (f := fun b a => sg b * sg a * D a b a b d), two_mul]
        congr 1
        · exact sum_congr rfl fun a _ => by
            simp only [ric, mul_sum]; exact sum_congr rfl fun b _ => by ring
        · exact sum_congr rfl fun b _ => by
            simp only [ric, mul_sum]; exact sum_congr rfl fun a _ => by ring

/-- What leaks out of a mixture of Ricci's table and the one number. -/
theorem Drift.mix_leaks {D : Fin 4 → Loops} (h : Drift D) (p q : ℝ) (d : Fin 4) :
    leak (fun e b d => p * ric (D e) b d + q * all (D e) * g b d) d = (p / 2 + q) * all (D d) := by
  have k : ∀ a, sg a * g a d = if a = d then 1 else 0 := by
    intro a
    unfold g
    by_cases e : a = d
    · simp [e, sg_sq]
    · simp [e]
  calc leak (fun e b d => p * ric (D e) b d + q * all (D e) * g b d) d
      = p * leak (fun e => ric (D e)) d + ∑ a, q * all (D a) * (sg a * g a d) := by
        simp only [leak, mul_sum, ← sum_add_distrib]
        exact sum_congr rfl fun a _ => by ring
    _ = p * leak (fun e => ric (D e)) d + q * all (D d) := by simp [k]
    _ = _ := by linear_combination (-(p / 2)) * h.ric_leaks d

/-- A world in which small loops leave more and more, the further one goes in the direction `1`. -/
def uneven (e a b c d : Fin 4) : ℝ :=
  (if e = 1 then 1 else 0) * (g a c * (if b = 1 then 1 else 0) * (if d = 1 then 1 else 0)
    + g b d * (if a = 1 then 1 else 0) * (if c = 1 then 1 else 0)
    - g a d * (if b = 1 then 1 else 0) * (if c = 1 then 1 else 0)
    - g b c * (if a = 1 then 1 else 0) * (if d = 1 then 1 else 0))

theorem uneven_drift : Drift uneven where
  leaves e := ⟨fun a b c d => by unfold uneven; ring, fun a b c d => by unfold uneven; ring⟩
  pair e a b c d := by
    have s : ∀ x y, g x y = g y x := fun x y => by
      unfold g
      by_cases h : x = y
      · simp [h]
      · simp [h, Ne.symm h]
    unfold uneven
    rw [s c a, s d b, s c b, s d a]
    ring
  box e a b c d := by unfold uneven; ring

theorem uneven_all : all (uneven 1) = 6 := by
  simp [all, ric, uneven, Fin.sum_univ_four, g, sg]
  norm_num

/-- **Only one table can be kept.** Mix Ricci's table with the one number in any way. What goes in comes out, in every world, exactly
for Einstein's mixture. -/
theorem kept_iff (p q : ℝ) :
    (∀ D, Drift D → ∀ d, leak (fun e b d => p * ric (D e) b d + q * all (D e) * g b d) d = 0) ↔ q = -p / 2 := by
  constructor
  · intro h
    have one := h uneven uneven_drift 1
    rw [uneven_drift.mix_leaks, uneven_all] at one
    linarith
  · rintro rfl D h d
    rw [h.mix_leaks]
    ring

/-- **The account can be kept.** Draw small balls by echoes. What goes in comes out, in every world, exactly if a ball is charged `2` for
each unit of its room. Balls with the same echo time are the price `0`, and there the account leaks wherever the one number changes. -/
theorem the_account_is_kept_iff (c : ℝ) : (∀ D, Drift D → ∀ d, leak (fun e => table c (D e)) d = 0) ↔ c = 2 := by
  have same : ∀ D : Fin 4 → Loops, (fun e => table c (D e))
      = fun e b d => 3 * c * ric (D e) b d + -(5 - c) * all (D e) * g b d := fun D => by
    funext e b d
    simp only [table]
    ring
  simp only [same]
  rw [kept_iff]
  constructor <;> intro h <;> linarith

/-- **Two demands, one price.** That it must not matter how a ball was drawn, and that an account can be kept by someone who has only echoes,
seem to have nothing to do with each other. They ask for the same price of room. -/
theorem one_price (c : ℝ) :
    (∀ δ δ' : (Fin 3 → ℝ) → ℝ, Continuous δ → Continuous δ' → ∀ K : Loops,
      edge δ K - c * room δ K = edge δ' K - c * room δ' K) ↔
    ∀ D, Drift D → ∀ d, leak (fun e => table c (D e)) d = 0 :=
  (the_rule_does_not_matter_iff c).trans (the_account_is_kept_iff c).symm

/-- **Content is kept.** Let the edge pay for content at every place, `κ` to one. Then no content can come from nothing, and none can
be lost. What goes into a small box comes out, because round the box every side is walked there and back. -/
theorem content_is_kept {D : Fin 4 → Loops} (h : Drift D) {κ : ℝ} (hκ : κ ≠ 0) {T : Fin 4 → Fin 4 → Fin 4 → ℝ}
    (paid : ∀ e b d, ein (D e) b d = κ * T e b d) (d : Fin 4) : leak T d = 0 := by
  have e := h.mix_leaks 1 (-1 / 2) d
  have k : leak (fun e b d => 1 * ric (D e) b d + -1 / 2 * all (D e) * g b d) d = κ * leak T d := by
    simp only [leak, mul_sum]
    refine sum_congr rfl fun a _ => ?_
    have := paid a a d
    simp only [ein] at this
    linear_combination sg a * this
  rw [k] at e
  have : κ * leak T d = 0 := by rw [e]; ring
  exact (mul_eq_zero.mp this).resolve_left hκ

/-! ## From links -/

/-- Four counts name a place, and on every link there is a small turn. `u x a c d` says how much the direction `d` is turned towards `c` on the
way back over the link that leaves `x` in the direction `a`. On the way out it is turned as much the other way. So this is what a small loop
with the sides `a` and `b` leaves at `x`, walked along `b` first. To first order the turns along its four sides add up. -/
def face (u : (Fin 4 → ℤ) → Turns) (x : Fin 4 → ℤ) : Loops := fun a b c d =>
  u x a c d + u (x + Pi.single a 1) b c d - u (x + Pi.single b 1) a c d - u x b c d

/-- What small loops leave has its two signs, whatever the turns on the links may be. -/
theorem leaves_of_links {u : (Fin 4 → ℤ) → Turns} (turn : ∀ x a c d, u x a d c = -u x a c d) (x : Fin 4 → ℤ) : Leaves (face u x) where
  back a b c d := by simp only [face]; ring
  turn a b c d := by
    simp only [face]
    linear_combination turn x a c d + turn (x + Pi.single a 1) b c d - turn (x + Pi.single b 1) a c d - turn x b c d

/-- Steps may differ a little from place to place: `h x a c` says by how much the step from `x` in the direction `a` is more than a plain step,
told along `c`. Walk round a small loop with the sides `a` and `b` and add up its four steps, each told in the directions one had at the start.
This is what is missing at the end. -/
def gap (u : (Fin 4 → ℤ) → Turns) (h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ) (x : Fin 4 → ℤ) (a b c : Fin 4) : ℝ :=
  h x a c + (h (x + Pi.single a 1) b c + u x a c b) - (h (x + Pi.single b 1) a c + u x b c a) - h x b c

/-- **Whoever is back is back.** No small loop leaves a gap, only a turn. Then the turns of the three small loops that three directions span
add up to nothing. -/
theorem round_of_no_gap {u : (Fin 4 → ℤ) → Turns} {h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ} (closed : ∀ x a b c, gap u h x a b c = 0)
    (x : Fin 4 → ℤ) (a b c d : Fin 4) : face u x a b c d + face u x b d c a + face u x d a c b = 0 := by
  have s : ∀ i j : Fin 4, x + Pi.single i 1 + Pi.single j 1 = x + Pi.single j 1 + Pi.single i 1 := fun i j => add_right_comm _ _ _
  have a1 := closed (x + Pi.single a 1) b d c
  have a0 := closed x b d c
  have b1 := closed (x + Pi.single b 1) d a c
  have b0 := closed x d a c
  have d1 := closed (x + Pi.single d 1) a b c
  have d0 := closed x a b c
  simp only [gap] at a1 a0 b1 b0 d1 d0
  rw [s a b, s a d] at a1
  rw [s b d] at b1
  simp only [face]
  linear_combination a1 - a0 + (b1 - b0) + (d1 - d0)

/-- Then what small loops leave treats its two pairs alike: the two sides, and the two directions of the turn. -/
theorem pairs_alike {K : Loops} (hK : Leaves K) (round : ∀ a b c d, K a b c d + K b d c a + K d a c b = 0) (a b c d : Fin 4) :
    K c d a b = K a b c d := by
  linarith [round a b c d, round a b d c, round b c a d, round a c b d, hK.turn a b c d, hK.turn c d a b, hK.turn b c a d, hK.turn d a c b,
    hK.back a c d b, hK.turn a c b d, hK.back b d a c, hK.turn b d c a, hK.back c a b d, hK.turn c a b d]

/-- **The steps tell the turns.** Say how steps differ from place to place, in any way at all. Then there is exactly one way to carry
directions along that keeps every interval and leaves no gap. So turns are no second thing beside the steps. -/
theorem steps_tell_turns (h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ) :
    ∃! u : (Fin 4 → ℤ) → Turns, (∀ x a c d, u x a d c = -u x a c d) ∧ ∀ x a b c, gap u h x a b c = 0 := by
  let q : (Fin 4 → ℤ) → Fin 4 → Fin 4 → Fin 4 → ℝ := fun x a b c =>
    h x a c + h (x + Pi.single a 1) b c - h (x + Pi.single b 1) a c - h x b c
  have flip : ∀ x a b c, q x b a c = -q x a b c := fun x a b c => by simp only [q]; ring
  refine ⟨fun x a c b => -(q x a b c - q x a c b + q x c b a) / 2, ⟨fun x a c d => ?_, fun x a b c => ?_⟩, fun v ⟨vt, vg⟩ => ?_⟩
  · linear_combination (-1 / 2 : ℝ) * flip x c d a
  · have e : gap (fun x a c b => -(q x a b c - q x a c b + q x c b a) / 2) h x a b c
        = q x a b c + -(q x a b c - q x a c b + q x c b a) / 2 - -(q x b a c - q x b c a + q x c a b) / 2 := by
      simp only [gap, q]
      ring
    rw [e, flip x a b c]
    linear_combination (-1 / 2 : ℝ) * flip x b c a + (1 / 2 : ℝ) * flip x a c b
  · funext x a c b
    have g1 := vg x a b c
    have g2 := vg x a c b
    have g3 := vg x c b a
    have t1 := vt x a c b
    have t2 := vt x b a c
    have t3 := vt x c a b
    simp only [gap] at g1 g2 g3
    simp only [q]
    linarith

/-- **Where a place is, is a name.** Move every place by a little, `ξ`. Then the steps change, and no loop notices. The same turns still leave
no gap. -/
theorem where_is_a_name (u : (Fin 4 → ℤ) → Turns) (h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ) (ξ : (Fin 4 → ℤ) → Fin 4 → ℝ) (x : Fin 4 → ℤ)
    (a b c : Fin 4) : gap u (fun x a c => h x a c + (ξ (x + Pi.single a 1) c - ξ x c)) x a b c = gap u h x a b c := by
  simp only [gap]
  rw [add_right_comm x (Pi.single b 1) (Pi.single a 1)]
  ring

/-- **Drift comes for nothing.** Let steps differ from place to place in any way at all, and let directions be carried so that every interval is
kept and no small loop leaves a gap. Then the change of what small loops leave, from each place to the next, is a `Drift`. Nothing has to be
assumed about a box: each of its twelve links is walked once there and once back. -/
theorem drift_of_links {u : (Fin 4 → ℤ) → Turns} {h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ} (turn : ∀ x a c d, u x a d c = -u x a c d)
    (closed : ∀ x a b c, gap u h x a b c = 0) (x : Fin 4 → ℤ) :
    Drift fun e a b c d => face u (x + Pi.single e 1) a b c d - face u x a b c d where
  leaves e :=
    have l1 := leaves_of_links turn (x + Pi.single e 1)
    have l0 := leaves_of_links turn x
    ⟨fun a b c d => by linear_combination l1.back a b c d - l0.back a b c d,
      fun a b c d => by linear_combination l1.turn a b c d - l0.turn a b c d⟩
  pair e a b c d := by
    rw [pairs_alike (leaves_of_links turn _) (round_of_no_gap closed _) a b c d,
      pairs_alike (leaves_of_links turn _) (round_of_no_gap closed _) a b c d]
  box e a b c d := by
    simp only [face]
    rw [add_right_comm x (Pi.single e 1) (Pi.single b 1), add_right_comm x (Pi.single a 1) (Pi.single e 1),
      add_right_comm x (Pi.single b 1) (Pi.single a 1)]
    ring

/-- **What goes in comes out.** Let the edge pay for content at every place. Then in each step what comes out of a small box on the far
sides is what went in on the near ones. No premise about content is needed for this. It is what loops are like. -/
theorem what_goes_in_comes_out {u : (Fin 4 → ℤ) → Turns} {h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ} (turn : ∀ x a c d, u x a d c = -u x a c d)
    (closed : ∀ x a b c, gap u h x a b c = 0) {κ : ℝ} (hκ : κ ≠ 0) {T : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ}
    (paid : ∀ x b d, ein (face u x) b d = κ * T x b d) (x : Fin 4 → ℤ) (d : Fin 4) :
    ∑ a, sg a * T (x + Pi.single a 1) a d = ∑ a, sg a * T x a d := by
  have e : ∀ e b d, ein (fun a b c d => face u (x + Pi.single e 1) a b c d - face u x a b c d) b d
      = κ * (T (x + Pi.single e 1) b d - T x b d) := by
    intro e b d
    rw [mul_sub, ← paid, ← paid]
    simp only [ein, all, ric, mul_sub, sum_sub_distrib]
    ring
  have k := content_is_kept (drift_of_links turn closed x) hκ e d
  simp only [leak, mul_sub, sum_sub_distrib] at k
  linarith

/-- **At any other price there are no stars.** Let the edge pay for content at every place, with balls that are charged something else than `2`
for each unit of room, and let what goes in come out. Then content, added up over its four rows, is the same everywhere. Light could still be
gathered, because its four rows add up to nothing. What is at rest could not. -/
theorem no_stars_at_another_price {D : Fin 4 → Loops} (h : Drift D) {c κ : ℝ} (hc : c ≠ 2) (hκ : κ ≠ 0)
    {T : Fin 4 → Fin 4 → Fin 4 → ℝ} (paid : ∀ e b d, table c (D e) b d = κ * T e b d) (kept : ∀ d, leak T d = 0)
    (e : Fin 4) : ∑ b, sg b * T e b b = 0 := by
  have l : leak (fun e b d => 3 * c * ric (D e) b d + -(5 - c) * all (D e) * g b d) e = κ * leak T e := by
    simp only [leak, mul_sum]
    refine sum_congr rfl fun a _ => ?_
    have := paid a a e
    simp only [table] at this
    linear_combination sg a * this
  rw [h.mix_leaks, kept e, mul_zero] at l
  have z : all (D e) = 0 := (mul_eq_zero.mp l).resolve_left fun h0 => hc (by linarith)
  have s : κ * ∑ b, sg b * T e b b = 3 * c * all (D e) - (5 - c) * all (D e) * ∑ b, sg b * g b b := by
    simp only [mul_sum]
    rw [show 3 * c * all (D e) = ∑ b, 3 * c * (sg b * ric (D e) b b) by rw [← mul_sum]; rfl, ← sum_sub_distrib]
    refine sum_congr rfl fun b _ => ?_
    have := paid e b b
    simp only [table] at this
    linear_combination (-(sg b)) * this
  rw [z] at s
  have : κ * ∑ b, sg b * T e b b = 0 := by rw [s]; ring
  exact (mul_eq_zero.mp this).resolve_left hκ

/-! ## Who moves has own directions -/

theorem own_of_unit (t x y z w : ℝ) (h : t ^ 2 = 1 + x ^ 2 + y ^ 2 + z ^ 2) (hw : w * (1 + t) = 1) :
    Own !![t, x, y, z; x, 1 + w * x * x, w * x * y, w * x * z; y, w * y * x, 1 + w * y * y, w * y * z;
      z, w * z * x, w * z * y, 1 + w * z * z] := by
  intro i j
  fin_cases i <;> fin_cases j <;> simp [Fin.sum_univ_four, g, sg] <;>
    first
      | linear_combination (-1) * h
      | linear_combination (-(w * x)) * h + x * (t - 1) * hw
      | linear_combination (-(w * y)) * h + y * (t - 1) * hw
      | linear_combination (-(w * z)) * h + z * (t - 1) * hw
      | linear_combination (-(x * x * w ^ 2)) * h + x * x * (w * (t - 1) + 1) * hw
      | linear_combination (-(y * y * w ^ 2)) * h + y * y * (w * (t - 1) + 1) * hw
      | linear_combination (-(z * z * w ^ 2)) * h + z * z * (w * (t - 1) + 1) * hw
      | linear_combination (-(x * y * w ^ 2)) * h + x * y * (w * (t - 1) + 1) * hw
      | linear_combination (-(x * z * w ^ 2)) * h + x * z * (w * (t - 1) + 1) * hw
      | linear_combination (-(y * z * w ^ 2)) * h + y * z * (w * (t - 1) + 1) * hw

/-- Whoever moves slower than light has own directions, and the first of them is the motion, up to a number. -/
theorem exists_own {u : Fin 4 → ℝ} (hu : u 1 ^ 2 + u 2 ^ 2 + u 3 ^ 2 < u 0 ^ 2) :
    ∃ (L : Matrix (Fin 4) (Fin 4) ℝ) (s : ℝ), Own L ∧ s ≠ 0 ∧ ∀ a, L a 0 = s * u a := by
  have hm : 0 < u 0 ^ 2 - (u 1 ^ 2 + u 2 ^ 2 + u 3 ^ 2) := by linarith
  have key : ∀ v : Fin 4 → ℝ, 0 < v 0 → v 1 ^ 2 + v 2 ^ 2 + v 3 ^ 2 < v 0 ^ 2 →
      ∃ (L : Matrix (Fin 4) (Fin 4) ℝ) (s : ℝ), Own L ∧ s ≠ 0 ∧ ∀ a, L a 0 = s * v a := by
    intro v h0 hv
    have hm : 0 < v 0 ^ 2 - (v 1 ^ 2 + v 2 ^ 2 + v 3 ^ 2) := by linarith
    set r := Real.sqrt (v 0 ^ 2 - (v 1 ^ 2 + v 2 ^ 2 + v 3 ^ 2)) with hr
    have r0 : 0 < r := Real.sqrt_pos.mpr hm
    have r2 : r ^ 2 = v 0 ^ 2 - (v 1 ^ 2 + v 2 ^ 2 + v 3 ^ 2) := Real.sq_sqrt hm.le
    have pos : 0 < 1 + r⁻¹ * v 0 := by positivity
    refine ⟨_, r⁻¹, own_of_unit (r⁻¹ * v 0) (r⁻¹ * v 1) (r⁻¹ * v 2) (r⁻¹ * v 3) (1 + r⁻¹ * v 0)⁻¹ ?_
      (inv_mul_cancel₀ pos.ne'), inv_ne_zero r0.ne', fun a => ?_⟩
    · field_simp
      linarith
    · fin_cases a <;> simp
  rcases lt_trichotomy (u 0) 0 with h | h | h
  · obtain ⟨L, s, hL, hs, e⟩ := key (fun a => -u a) (by simpa using h) (by simpa using hu)
    exact ⟨L, -s, hL, neg_ne_zero.mpr hs, fun a => by rw [e a]; ring⟩
  · rw [h] at hu
    nlinarith [sq_nonneg (u 1), sq_nonneg (u 2), sq_nonneg (u 3)]
  · exact key u h hu

/-! ## The clock of a small ball -/

/-- **The clock of a small ball has no choice.** Let it take light to light. So there is one rule `f` for both: what comes in at `t + r` moves on
by `f (t + r)`, and what goes out at `t - r` by `f (t - r)`. Let it treat all directions at a place alike: it stretches steps along the ray, by half
of `f' (t + r) + f' (t - r)`, as much as steps across it, by `f (t + r) - f (t - r)` for each `2 r`. And let it stand still at both ends of the
echo, where it turns round the edge at the rate `1`. Then there is exactly one such clock, and in the middle of the echo it counts what lies
at the distance `r` by the weight `(1 - r ^ 2) / 2`. -/
theorem only_one_clock_for_a_ball (f f' : ℝ → ℝ) :
    ((∀ u v, 2 * (f u - f v) = (u - v) * (f' u + f' v)) ∧ f (-1) = 0 ∧ f 1 = 0 ∧ f' 1 = -1) ↔
      (f = fun u => (1 - u ^ 2) / 2) ∧ f' = fun u => -u := by
  constructor
  · rintro ⟨alike, start, finish, rate⟩
    have other : f' (-1) = 1 := by
      have := alike 1 (-1)
      rw [start, finish, rate] at this
      linarith
    have slope : ∀ u, f' u = -u := fun u => by
      have a := alike u 1
      have b := alike u (-1)
      rw [finish, rate] at a
      rw [start, other] at b
      linarith
    refine ⟨funext fun u => ?_, funext slope⟩
    have a := alike u 1
    rw [finish, rate, slope u] at a
    linarith
  · rintro ⟨rfl, rfl⟩
    refine ⟨fun u v => by ring, by norm_num, by norm_num, rfl⟩

/-- **The same number on both sides.** What lies at the distance `r` inside a small ball counts `(1 - r ^ 2) / 2` on its clock, because there is
no other clock for it (`only_one_clock_for_a_ball`). Added up over the ball, one unit of content everywhere counts `4 π / 15`. That is the number
in `same_room`. -/
theorem weight_of_a_ball : ∫ r in (0 : ℝ)..1, 4 * π * r ^ 2 * ((1 - r ^ 2) / 2) = 4 * π / 15 := by
  have e : ∀ r : ℝ, 4 * π * r ^ 2 * ((1 - r ^ 2) / 2) = 2 * π * r ^ 2 - 2 * π * r ^ 4 := fun r => by ring
  simp_rw [e]
  rw [intervalIntegral.integral_sub ((by fun_prop : Continuous fun r : ℝ => 2 * π * r ^ 2).intervalIntegrable _ _)
    ((by fun_prop : Continuous fun r : ℝ => 2 * π * r ^ 4).intervalIntegrable _ _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, integral_pow, integral_pow]
  norm_num
  ring
end InsideKernel.Balls
