import FromInside.FromTheLaw
import InsideKernel.Empty

/-!
# What was still open

The law of round trips leaves some things open. This file does three things with them.

**It proves what can be proved.**
* Nobody anywhere has a record from which a sure thing's answer could have been told (`nothing_anywhere_foretold_it`).
* What has come out of a closed box is no more unsure than what is left inside allows (`what_came_out_is_held_by_what_is_left`), and two separate things cannot both answer for a quarrel (`two_cannot_both_answer_for_a_quarrel`).
* The law of light, and of the two other forces, where there is no source (`forces_obey_their_law`), and the push on what is charged (`what_spills_is_what_pushes`).
* The inner clock and the clock on the wall differ by ways of one's own (`two_clocks_differ_by_a_way_of_ones_own`).

**It says what the bet under gravity comes to:** echoes count links (`alike_links_make_the_rulers_agree`, `only_links_alike_in_this_do`, `pieces_are_two_rulers`). That links are alike is not enough (`alike_links_and_no_gravity`). If both are so, edges grow in whole steps (`edges_grow_in_whole_steps`).

**It shows what no reason from the law can ever give,** because there are lawful worlds in which it fails (last section).-/
namespace InsideKernel.Closed


universe u v

section rulers
open Reconstruction Balls Matrix Finset FromTheLaw Filter Topology Asymptotics

/-! ## Why two rulers agree: one rule for every piece -/

/-- What adds, and is never less than nothing, counts. -/
theorem what_adds_counts {f : ℝ → ℝ} (adds : ∀ a b, 0 ≤ a → 0 ≤ b → f (a + b) = f a + f b) (never_less : ∀ a, 0 ≤ a → 0 ≤ f a) {a : ℝ} (ha : 0 ≤ a) :
    f a = a * f 1 := by
  have up : ∀ a b, 0 ≤ a → a ≤ b → f a ≤ f b := fun a b h0 h => by
    have := adds a (b - a) h0 (sub_nonneg.mpr h)
    rw [add_sub_cancel] at this
    linarith [never_less (b - a) (sub_nonneg.mpr h)]
  have zero : f 0 = 0 := by have := adds 0 0 le_rfl le_rfl; rw [add_zero] at this; linarith
  have many : ∀ (n : ℕ) (a : ℝ), 0 ≤ a → f (n * a) = n * f a := fun n a h0 => by
    induction n with
    | zero => simp [zero]
    | succ n ih =>
      have : ((n + 1 : ℕ) : ℝ) * a = n * a + a := by push_cast; ring
      rw [this, adds _ _ (by positivity) h0, ih]
      push_cast
      ring
  have f1 := never_less 1 zero_le_one
  have near : ∀ n : ℕ, |(n : ℝ) * (f a - a * f 1)| ≤ f 1 := fun n => by
    have l := Nat.floor_le (show 0 ≤ (n : ℝ) * a by positivity)
    have r := (Nat.lt_floor_add_one ((n : ℝ) * a)).le
    have l' := up _ _ (by positivity) l
    have r' := up _ _ (by positivity) r
    have one : ∀ k : ℕ, f k = k * f 1 := fun k => by have := many k 1 zero_le_one; rwa [mul_one] at this
    have k1 := one (⌊(n : ℝ) * a⌋₊ + 1)
    push_cast at k1
    rw [one, many n a ha] at l'
    rw [k1, many n a ha] at r'
    rw [abs_le]
    constructor <;> nlinarith [mul_le_mul_of_nonneg_right l f1, mul_le_mul_of_nonneg_right r f1]
  by_contra h
  have p : 0 < |f a - a * f 1| := abs_pos.mpr (sub_ne_zero.mpr h)
  obtain ⟨n, hn⟩ := exists_nat_gt (f 1 / |f a - a * f 1|)
  rw [div_lt_iff₀ p] at hn
  have := near n
  rw [abs_mul, Nat.abs_cast] at this
  linarith

/-- What is little in every direction is little all round. -/
theorem allRound_le {f : (Fin 3 → ℝ) → ℝ} {M : ℝ} (h : ∀ θ ∈ Set.uIcc 0 Real.pi, ∀ φ ∈ Set.uIcc 0 (2 * Real.pi), |f (look θ φ)| ≤ M) : |allRound f| ≤ 2 * Real.pi ^ 2 * M := by
  have pi := Real.pi_pos
  have M0 : 0 ≤ M := (abs_nonneg _).trans (h 0 Set.left_mem_uIcc 0 Set.left_mem_uIcc)
  have inner : ∀ θ ∈ Set.uIoc 0 Real.pi, ‖∫ φ in (0 : ℝ)..(2 * Real.pi), f (look θ φ) * Real.sin θ‖ ≤ M * |2 * Real.pi - 0| := fun θ hθ =>
    intervalIntegral.norm_integral_le_of_norm_le_const fun φ hφ => by
      rw [Real.norm_eq_abs, abs_mul]
      exact (mul_le_mul (h θ (Set.uIoc_subset_uIcc hθ) φ (Set.uIoc_subset_uIcc hφ)) (Real.abs_sin_le_one θ) (abs_nonneg _) M0).trans (mul_one M).le
  have outer := intervalIntegral.norm_integral_le_of_norm_le_const inner
  rw [Real.norm_eq_abs] at outer
  refine outer.trans (le_of_eq ?_)
  rw [sub_zero, sub_zero, abs_of_pos pi, abs_of_pos (by positivity)]
  ring

theorem allRound_congr {f h : (Fin 3 → ℝ) → ℝ} (e : ∀ θ ∈ Set.uIcc 0 Real.pi, ∀ φ ∈ Set.uIcc 0 (2 * Real.pi), f (look θ φ) = h (look θ φ)) : allRound f = allRound h :=
  intervalIntegral.integral_congr fun θ hθ => intervalIntegral.integral_congr fun φ hφ => by rw [e θ hθ φ hφ]

/-- **One rule for every piece of every edge.** How much doubt does a piece of an edge have room for? Nobody stands outside who could say that this piece is special, or that place, or that mover. So the answer can depend on two things only: how large
the piece is by echoes, and what is found there. `E` is whatever can be found: what small loops leave, content, anything.

* `adds`: two pieces side by side, where the same is found, have room for as much as both,
* `never_less`: nobody has less room than none,
* `little`: where next to nothing is found, the rule is nearly the one for what is empty. -/
structure OneRule (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  rule : ℝ → E → ℝ
  adds : ∀ a b e, 0 ≤ a → 0 ≤ b → rule (a + b) e = rule a e + rule b e
  never_less : ∀ a e, 0 ≤ a → 0 ≤ rule a e
  smooth : Continuous (rule 1)
  feels : ℝ
  feels_pos : 0 ≤ feels
  little : ∀ e, ‖e‖ ≤ 1 → |rule 1 e - rule 1 0| ≤ feels * ‖e‖

variable {V : Type u} {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ} {D : Directions L W} {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- **The edges of these balls are made of pieces, and all pieces follow the rule `R`.** The balls are drawn so that they keep their room. The piece in the direction `n` is as large as echoes tell, when the world is `ε` away from rest. A link is as
long as `link`, so it notices of what is found only as much as fits into a loop of its own size. -/
def MadeOfPieces (R : OneRule E) (B : Edges D) (link : ℝ) (finds : ∀ x, Mover D x → (Fin 3 → ℝ) → E) : Prop :=
  ∀ x m, room (B.draw x m) (seenBy m.motion (D.leaves x)) = 0 ∧ Continuous (finds x m) ∧
    (fun ε => B.doubt ε x m - allRound fun n =>
      R.rule (B.wide ^ 2 * (1 + ε * (B.wide ^ 2 * (2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6)))) ((ε * link ^ 2) • finds x m n)) =o[𝓝 0] fun ε : ℝ => ε

/-- **Why two rulers agree.** If all pieces of edges follow one rule, the doubt that the edge of a ball has room for changes as its size by echoes does. The rate is what the rule gives to a piece of size one where nothing is found. What is missing is
small as the square of a link is small beside the square of the ball. -/
theorem why_two_rulers_agree {R : OneRule E} {B : Edges D} {link : ℝ} {finds : ∀ x, Mover D x → (Fin 3 → ℝ) → E} (made : MadeOfPieces R B link finds) (x : Place) (m : Mover D x)
    {d M : ℝ} (hd : HasDerivAt (fun ε => B.doubt ε x m) d 0) (hM : ∀ n, ‖finds x m n‖ ≤ M) :
    |d - R.rule 1 0 * (B.wide ^ 4 * (edge (B.draw x m) (seenBy m.motion (D.leaves x)) - 2 * room (B.draw x m) (seenBy m.motion (D.leaves x))))|
      ≤ 2 * Real.pi ^ 2 * (R.feels * M * link ^ 2 * B.wide ^ 2) := by
  obtain ⟨kept, cont, near⟩ := made x m
  set K := seenBy m.motion (D.leaves x)
  set w := B.wide
  have w0 : 0 < w := B.wide_pos
  have M0 : 0 ≤ M := (norm_nonneg _).trans (hM 0)
  let α : (Fin 3 → ℝ) → ℝ := fun n => w ^ 2 * (2 * B.draw x m n - bend K n / 6)
  have cα : Continuous α := by
    have h1 := B.draw_smooth x m
    have h2 := continuous_bend K
    fun_prop
  obtain ⟨A, hA⟩ := (isCompact_uIcc.prod isCompact_uIcc : IsCompact (Set.uIcc (0 : ℝ) Real.pi ×ˢ Set.uIcc (0 : ℝ) (2 * Real.pi))).exists_bound_of_continuousOn
    (cα.comp continuous_look).continuousOn
  have bound : ∀ θ ∈ Set.uIcc 0 Real.pi, ∀ φ ∈ Set.uIcc 0 (2 * Real.pi), |α (look θ φ)| ≤ A := fun θ hθ φ hφ => hA (θ, φ) ⟨hθ, hφ⟩
  have A0 : 0 ≤ A := (abs_nonneg _).trans (bound 0 Set.left_mem_uIcc 0 Set.left_mem_uIcc)
  have edge_is : w ^ 4 * edge (B.draw x m) K = w ^ 2 * allRound α := by
    have e : allRound α = w ^ 2 * edge (B.draw x m) K := by
      rw [edge_eq]
      have c : Continuous fun n => 2 * B.draw x m n - bend K n / 6 := by
        have h1 := B.draw_smooth x m
        have h2 := continuous_bend K
        fun_prop
      have := allRound_lin c c (w ^ 2) 0
      simpa [α] using this
    rw [e]
    ring
  have small : ∀ᶠ ε in 𝓝 (0 : ℝ), |ε| * A ≤ 1 ∧ |ε| * link ^ 2 * M ≤ 1 := by
    have c1 : Continuous fun ε : ℝ => |ε| * A := by fun_prop
    have c2 : Continuous fun ε : ℝ => |ε| * link ^ 2 * M := by fun_prop
    exact ((c1.tendsto 0).eventually (ge_mem_nhds (by simp))).and ((c2.tendsto 0).eventually (ge_mem_nhds (by simp)))
  have told : ∀ ε, |ε| * A ≤ 1 → |ε| * link ^ 2 * M ≤ 1 →
      |(allRound fun n => R.rule (w ^ 2 * (1 + ε * α n)) ((ε * link ^ 2) • finds x m n)) - R.rule 1 0 * (w ^ 2 * allRound (fun _ => 1) + ε * (w ^ 2 * allRound α))|
        ≤ 2 * Real.pi ^ 2 * (w ^ 2 * (1 + |ε| * A) * (R.feels * (|ε| * link ^ 2 * M))) := fun ε h1 h2 => by
    have pos : ∀ θ ∈ Set.uIcc 0 Real.pi, ∀ φ ∈ Set.uIcc 0 (2 * Real.pi), 0 ≤ 1 + ε * α (look θ φ) ∧ 1 + ε * α (look θ φ) ≤ 1 + |ε| * A := fun θ hθ φ hφ => by
      have b : |ε * α (look θ φ)| ≤ |ε| * A := by rw [abs_mul]; exact mul_le_mul_of_nonneg_left (bound θ hθ φ hφ) (abs_nonneg _)
      have := abs_le.mp b
      constructor <;> linarith
    have split : (allRound fun n => R.rule (w ^ 2 * (1 + ε * α n)) ((ε * link ^ 2) • finds x m n))
        = allRound fun n => 1 * (R.rule 1 0 * (w ^ 2 * (1 + ε * α n))) + 1 * (w ^ 2 * (1 + ε * α n) * (R.rule 1 ((ε * link ^ 2) • finds x m n) - R.rule 1 0)) :=
      allRound_congr fun θ hθ φ hφ => by
        rw [what_adds_counts (f := fun a => R.rule a ((ε * link ^ 2) • finds x m (look θ φ))) (fun a b => R.adds a b _) (fun a => R.never_less a _)
          (mul_nonneg (by positivity) (pos θ hθ φ hφ).1)]
        ring
    have c1 : Continuous fun n => R.rule 1 0 * (w ^ 2 * (1 + ε * α n)) := by fun_prop
    have c2 : Continuous fun n => w ^ 2 * (1 + ε * α n) * (R.rule 1 ((ε * link ^ 2) • finds x m n) - R.rule 1 0) := by
      have := R.smooth.comp (cont.const_smul (ε * link ^ 2))
      fun_prop
    have first : allRound (fun n => R.rule 1 0 * (w ^ 2 * (1 + ε * α n))) = R.rule 1 0 * (w ^ 2 * allRound (fun _ => 1) + ε * (w ^ 2 * allRound α)) := by
      have := allRound_lin (f := fun _ => 1) (h := α) continuous_const cα (R.rule 1 0 * w ^ 2) (R.rule 1 0 * w ^ 2 * ε)
      rw [show (fun n => R.rule 1 0 * (w ^ 2 * (1 + ε * α n))) = fun n => R.rule 1 0 * w ^ 2 * 1 + R.rule 1 0 * w ^ 2 * ε * α n from funext fun n => by ring, this]
      ring
    rw [split, allRound_lin c1 c2, first, one_mul, one_mul, add_sub_cancel_left]
    refine allRound_le fun θ hθ φ hφ => ?_
    have p := pos θ hθ φ hφ
    have n1 : ‖(ε * link ^ 2) • finds x m (look θ φ)‖ ≤ |ε| * link ^ 2 * M := by
      rw [norm_smul, Real.norm_eq_abs, abs_mul, abs_of_nonneg (sq_nonneg link)]
      exact mul_le_mul_of_nonneg_left (hM _) (by positivity)
    rw [abs_mul, abs_of_nonneg (mul_nonneg (by positivity) p.1)]
    exact mul_le_mul (mul_le_mul_of_nonneg_left p.2 (by positivity)) ((R.little _ (n1.trans h2)).trans (mul_le_mul_of_nonneg_left n1 R.feels_pos)) (abs_nonneg _)
      (by positivity)
  have start : B.doubt 0 x m = R.rule 1 0 * (w ^ 2 * allRound fun _ => 1) := by
    have h0 := (near.bound one_pos).self_of_nhds
    rw [norm_zero, mul_zero, norm_le_zero_iff, sub_eq_zero] at h0
    have t := told 0 (by simp) (by simp)
    simp only [abs_zero, zero_mul, mul_zero, add_zero, abs_nonpos_iff, sub_eq_zero] at t
    rw [h0, ← t]
    simp [α]
  have slope := hd.tendsto_slope_zero
  rw [kept, mul_zero, sub_zero, edge_is]
  have left : Tendsto (fun t : ℝ => |t⁻¹ • (B.doubt (0 + t) x m - B.doubt 0 x m) - R.rule 1 0 * (w ^ 2 * allRound α)|) (𝓝[≠] 0) (𝓝 |d - R.rule 1 0 * (w ^ 2 * allRound α)|) :=
    (slope.sub_const _).abs
  have miss := (near.tendsto_div_nhds_zero.mono_left (nhdsWithin_le_nhds (s := {0}ᶜ))).abs
  have right : Tendsto (fun t : ℝ => 2 * Real.pi ^ 2 * (w ^ 2 * (1 + |t| * A) * (R.feels * (link ^ 2 * M)))) (𝓝[≠] 0) (𝓝 (2 * Real.pi ^ 2 * (w ^ 2 * (1 + |(0 : ℝ)| * A) * (R.feels * (link ^ 2 * M))))) := by
    have c : Continuous fun t : ℝ => 2 * Real.pi ^ 2 * (w ^ 2 * (1 + |t| * A) * (R.feels * (link ^ 2 * M))) := by fun_prop
    exact (c.tendsto 0).mono_left nhdsWithin_le_nhds
  refine (le_of_tendsto_of_tendsto left (right.add miss) ?_).trans (le_of_eq (by simp only [abs_zero, zero_mul, add_zero, mul_one]; ring))
  filter_upwards [small.filter_mono nhdsWithin_le_nhds, self_mem_nhdsWithin] with t h2 h3
  have t0 : 0 < |t| := abs_pos.mpr h3
  have b := told t h2.1 h2.2
  have e : t⁻¹ • (B.doubt (0 + t) x m - B.doubt 0 x m) - R.rule 1 0 * (w ^ 2 * allRound α)
      = t⁻¹ * (B.doubt t x m - R.rule 1 0 * (w ^ 2 * allRound (fun _ => 1) + t * (w ^ 2 * allRound α))) := by
    have : t ≠ 0 := h3
    rw [zero_add, start, smul_eq_mul]
    field_simp
    ring
  have back : ∀ z : ℝ, |t| * |z / t| = |z| := fun z => by rw [abs_div, mul_div_assoc', mul_div_cancel_left₀ _ t0.ne']
  rw [e, abs_mul, abs_inv, inv_mul_le_iff₀ t0, mul_add |t|]
  refine le_of_le_of_eq ?_ (congrArg (fun z => |t| * (2 * Real.pi ^ 2 * (w ^ 2 * (1 + |t| * A) * (R.feels * (link ^ 2 * M)))) + z) (back _).symm)
  change _ ≤ _ + |B.doubt t x m - allRound fun n => R.rule (w ^ 2 * (1 + t * α n)) ((t * link ^ 2) • finds x m n)|
  generalize B.doubt t x m = O at *
  generalize (allRound fun n => R.rule (w ^ 2 * (1 + t * α n)) ((t * link ^ 2) • finds x m n)) = P at *
  rw [show O - R.rule 1 0 * (w ^ 2 * allRound (fun _ => 1) + t * (w ^ 2 * allRound α)) = (P - R.rule 1 0 * (w ^ 2 * allRound (fun _ => 1) + t * (w ^ 2 * allRound α))) + (O - P) by ring]
  refine (abs_add_le _ _).trans (add_le_add (b.trans (le_of_eq ?_)) le_rfl)
  ring

/-- **Gravity from one rule.** Let the pieces of all edges follow one rule, let there be ten who move as they should, and let `T` be what the clocks read. Then Einstein's equation holds, with the strength `1 / (4 η)`, where `η` is what the rule gives to a piece of size one where nothing is found. What
is missing is told by `M`, the most that the ten find, and by the square of a link beside a ball. So the rule alone says nothing (`one_rule_alone_says_nothing`): the weight lies on *a link notices little of what is found*. And if nothing is found, the rule is the bet itself, piece by piece (`pieces_are_two_rulers`). -/
theorem gravity_from_one_rule (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w)) {R : OneRule E} {B : Edges D} {link : ℝ} {finds : ∀ x, Mover D x → (Fin 3 → ℝ) → E}
    (made : MadeOfPieces R B link finds) (pos : 0 < R.rule 1 0) {T : Place → Matrix (Fin 4) (Fin 4) ℝ} (reads : ClocksRead B T) (x : Place) {M : ℝ}
    {m : Fin 10 → Mover D x} (hm : ∀ k a, (m k).motion a 0 = ten k a) (hM : ∀ k n, ‖finds x (m k) n‖ ≤ M) (i j : Fin 4) :
    |ein (D.leaves x) i j - 8 * Real.pi * (1 / (4 * R.rule 1 0)) * T x i j| ≤ 120 * Real.pi * (R.feels * M / R.rule 1 0) * (link / B.wide) ^ 2 := by
  have pi := Real.pi_pos
  have w0 := B.wide_pos
  have M0 : 0 ≤ M := (norm_nonneg _).trans (hM 0 0)
  have F0 := R.feels_pos
  have sm : ∀ k, DifferentiableAt ℝ (fun t => B.doubt t x (m k)) 0 := fun k => by
    rw [doubt_turns law B x (m k)]
    exact ((reads.2 x (m k)).const_sub _).differentiableAt
  have h := nearly_is_enough law B (ε := 2 * Real.pi ^ 2 * (R.feels * M) * (link / B.wide) ^ 2) pos (reads.1 x) x hm sm (fun k => ?_) (fun k => ?_) i j
  · refine h.trans (le_of_eq ?_)
    field_simp
    ring
  · refine (why_two_rulers_agree made x (m k) (sm k).hasDerivAt (hM k)).trans (le_of_eq ?_)
    field_simp
  · have e : seen (T x) (ten k) = seen (T x) fun a => (m k).motion a 0 := congrArg _ (funext fun a => (hm k a).symm)
    rw [(reads.2 x (m k)).deriv, e, sub_self, abs_zero]
    positivity

theorem look_unit (θ φ : ℝ) : ∑ i, look θ φ i * look θ φ i = 1 := by
  have a := Real.sin_sq_add_cos_sq θ
  have b := Real.sin_sq_add_cos_sq φ
  simp only [Balls.look, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  linear_combination a + Real.sin θ ^ 2 * b

theorem allRound_one : allRound (fun _ => 1) = 4 * Real.pi := by
  have h := allRound_pairs fun i j => if i = j then 1 else 0
  rw [show allRound (fun _ => 1) = allRound (pairs fun i j => if i = j then 1 else 0) from allRound_congr fun θ _ φ _ => ?_, h]
  · simp
  · simp only [pairs, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    exact (look_unit θ φ).symm

/-- **One rule can hold.** Take any steps at all and any rate. There is a lawful web with these steps and with enough who move, in which all pieces of edges follow one rule with this rate. -/
theorem one_rule_can_hold (h : Place → Fin 4 → Fin 4 → ℝ) {η : ℝ} (hη : 0 < η) : ∃ D : Directions (rooms cap) (left cap),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ D.steps = h ∧ Enough D ∧
      ∃ (R : OneRule ℝ) (B : Edges D), R.rule 1 0 = η ∧ ∀ link, MadeOfPieces R B link fun _ _ _ => 0 := by
  obtain ⟨D, hD, enough⟩ := any_steps_are_lawful h
  have l := Real.log_pos one_lt_two
  have pi := Real.pi_pos
  let w : ℝ := Real.sqrt (2 / 3 * Real.log 2 / (4 * Real.pi * η))
  have w0 : 0 < w := Real.sqrt_pos.mpr (by positivity)
  have w2 : w ^ 2 = 2 / 3 * Real.log 2 / (4 * Real.pi * η) := Real.sq_sqrt (by positivity)
  let δ : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ := fun x m n => bend (seenBy m.motion (D.leaves x)) n / 30
  have cδ : ∀ x m, Continuous (δ x m) := fun x m => (continuous_bend _).div_const _
  let α : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ := fun x m n => w ^ 2 * (2 * δ x m n - bend (seenBy m.motion (D.leaves x)) n / 6)
  have cα : ∀ x m, Continuous (α x m) := fun x m => by
    have h1 := cδ x m
    have h2 := continuous_bend (seenBy m.motion (D.leaves x))
    fun_prop
  let s : ∀ x, Mover D x → ℝ := fun x m => 9 / 4 * (η * (w ^ 2 * allRound (α x m))) / Real.log 2
  let B : Edges D := { fill s with wide := w, wide_pos := w0, draw := δ, draw_smooth := cδ }
  let R : OneRule ℝ := ⟨fun a _ => a * η, fun a b _ _ _ => by ring, fun a _ ha => mul_nonneg ha hη.le, continuous_const, 0, le_rfl, fun e _ => by simp⟩
  refine ⟨D, rooms_are_lawful cap, hD, enough, R, B, one_mul η, fun link x m => ⟨?_, continuous_const, ?_⟩⟩
  · change room (δ x m) (seenBy m.motion (D.leaves x)) = 0
    rw [room_eq]
    have : (fun n => δ x m n - bend (seenBy m.motion (D.leaves x)) n / 30) = fun _ => 0 := funext fun n => sub_self _
    rw [this]
    simp [allRound]
  · have d : HasDerivAt (fun ε => B.doubt ε x m) (η * (w ^ 2 * allRound (α x m))) 0 := (fill_doubt s x m).congr_deriv (by simp only [s]; field_simp)
    have all : ∀ ε : ℝ, (allRound fun n => w ^ 2 * (1 + ε * α x m n) * η) = η * w ^ 2 * (4 * Real.pi) + ε * (η * (w ^ 2 * allRound (α x m))) := fun ε => by
      have := allRound_lin (f := fun _ => 1) (h := α x m) continuous_const (cα x m) (η * w ^ 2) (η * w ^ 2 * ε)
      rw [show (fun n => w ^ 2 * (1 + ε * α x m n) * η) = fun n => η * w ^ 2 * 1 + η * w ^ 2 * ε * α x m n from funext fun n => by ring, this, allRound_one]
      ring
    have start : B.doubt 0 x m = η * w ^ 2 * (4 * Real.pi) := by
      have w0' : (fill s).ways x m (0 : Fin 2) = 1 := by
        change (trace (1 : Matrix (Fin 1) (Fin 1) ℂ)).re = 1
        simp
      have w1' : (fill s).ways x m (1 : Fin 2) = 2 := by
        change (trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 2
        simp
      have wh : (fill s).whole x m = 3 := by
        change (trace (1 : Matrix (Fin 3) (Fin 3) ℂ)).re = 3
        simp
      have c1 := chance_at_rest (rooms_are_lawful cap) (fill s) x m (1 : Fin 2)
      rw [w1', wh] at c1
      change ∑ i : Fin 2, (fill s).chance 0 x m i * Real.log ((fill s).ways x m i) = _
      rw [Fin.sum_univ_two, w0', w1', Real.log_one, mul_zero, zero_add, c1, w2]
      field_simp
    have o := d.isLittleO
    simp only [sub_zero, smul_eq_mul] at o
    refine o.congr_left fun ε => ?_
    change _ = B.doubt ε x m - allRound fun n => w ^ 2 * (1 + ε * α x m n) * η
    rw [all, start]
    ring

/-! ## What the bet comes to -/

/-- **The one rule alone says nothing.** Take any steps and any rate, and let the doubt of the edges change in any way one likes. It is made of pieces that follow one rule, if what is found may be anything. -/
theorem one_rule_alone_says_nothing (h : Place → Fin 4 → Fin 4 → ℝ) {η link : ℝ} (hη : 0 < η) (hl : link ≠ 0) : ∃ D : Directions (rooms cap) (left cap),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ D.steps = h ∧ Enough D ∧
      ∃ w : ℝ, 0 < w ∧ ∀ d : ∀ x, Mover D x → ℝ, ∃ (R : OneRule ℝ) (B : Edges D) (finds : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ), B.wide = w ∧ R.rule 1 0 = η ∧ MadeOfPieces R B link finds ∧
        ∀ x m, HasDerivAt (fun ε => B.doubt ε x m) (d x m) 0 := by
  obtain ⟨D, hD, enough⟩ := any_steps_are_lawful h
  have l := Real.log_pos one_lt_two
  have pi := Real.pi_pos
  let w : ℝ := Real.sqrt (2 / 3 * Real.log 2 / (4 * Real.pi * η))
  have w0 : 0 < w := Real.sqrt_pos.mpr (by positivity)
  have w2 : w ^ 2 = 2 / 3 * Real.log 2 / (4 * Real.pi * η) := Real.sq_sqrt (by positivity)
  refine ⟨D, rooms_are_lawful cap, hD, enough, w, w0, fun d => ?_⟩
  let δ : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ := fun x m n => bend (seenBy m.motion (D.leaves x)) n / 30
  have cδ : ∀ x m, Continuous (δ x m) := fun x m => (continuous_bend _).div_const _
  let α : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ := fun x m n => w ^ 2 * (2 * δ x m n - bend (seenBy m.motion (D.leaves x)) n / 6)
  have cα : ∀ x m, Continuous (α x m) := fun x m => by
    have h1 := cδ x m
    have h2 := continuous_bend (seenBy m.motion (D.leaves x))
    fun_prop
  let s : ∀ x, Mover D x → ℝ := fun x m => 9 / 4 * d x m / Real.log 2
  let B : Edges D := { fill s with wide := w, wide_pos := w0, draw := δ, draw_smooth := cδ }
  let R : OneRule ℝ := ⟨fun a e => a * max 0 (η + e), fun a b _ _ _ => by ring, fun a _ ha => mul_nonneg ha (le_max_left _ _), by fun_prop, 1, zero_le_one, fun e _ => by
    simp only [one_mul, add_zero, max_eq_right hη.le, Real.norm_eq_abs]
    have := abs_max_sub_max_le_abs (η + e) η (0 : ℝ)
    rw [max_comm 0 (η + e)]
    rw [max_eq_left hη.le] at this
    simpa using this⟩
  let c : ∀ x, Mover D x → ℝ := fun x m => (d x m - η * (w ^ 2 * allRound (α x m))) / (w ^ 2 * (4 * Real.pi) * link ^ 2)
  have der : ∀ x m, HasDerivAt (fun ε => B.doubt ε x m) (d x m) 0 := fun x m => (fill_doubt s x m).congr_deriv (by simp only [s]; field_simp)
  refine ⟨R, B, fun x m _ => c x m, rfl, by simp [R, hη.le], fun x m => ⟨?_, continuous_const, ?_⟩, der⟩
  · change room (δ x m) (seenBy m.motion (D.leaves x)) = 0
    rw [room_eq]
    have : (fun n => δ x m n - bend (seenBy m.motion (D.leaves x)) n / 30) = fun _ => 0 := funext fun n => sub_self _
    rw [this]
    simp [allRound]
  · have start : B.doubt 0 x m = η * w ^ 2 * (4 * Real.pi) := by
      have w0' : (fill s).ways x m (0 : Fin 2) = 1 := by
        change (trace (1 : Matrix (Fin 1) (Fin 1) ℂ)).re = 1
        simp
      have w1' : (fill s).ways x m (1 : Fin 2) = 2 := by
        change (trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 2
        simp
      have wh : (fill s).whole x m = 3 := by
        change (trace (1 : Matrix (Fin 3) (Fin 3) ℂ)).re = 3
        simp
      have c1 := chance_at_rest (rooms_are_lawful cap) (fill s) x m (1 : Fin 2)
      rw [w1', wh] at c1
      change ∑ i : Fin 2, (fill s).chance 0 x m i * Real.log ((fill s).ways x m i) = _
      rw [Fin.sum_univ_two, w0', w1', Real.log_one, mul_zero, zero_add, c1, w2]
      field_simp
    have model : HasDerivAt (fun ε : ℝ => w ^ 2 * (η + ε * link ^ 2 * c x m) * (4 * Real.pi + ε * allRound (α x m))) (d x m) 0 := by
      have h1 : HasDerivAt (fun ε : ℝ => w ^ 2 * (η + ε * link ^ 2 * c x m)) (w ^ 2 * (link ^ 2 * c x m)) 0 := by
        have := ((((hasDerivAt_id (0 : ℝ)).mul_const (link ^ 2)).mul_const (c x m)).const_add η).const_mul (w ^ 2)
        simpa using this
      have h2 : HasDerivAt (fun ε : ℝ => 4 * Real.pi + ε * allRound (α x m)) (allRound (α x m)) 0 := by
        have := ((hasDerivAt_id (0 : ℝ)).mul_const (allRound (α x m))).const_add (4 * Real.pi)
        simpa using this
      refine (h1.mul h2).congr_deriv ?_
      simp only [c]
      field_simp
      ring
    have o := ((der x m).sub model).isLittleO
    simp only [sub_zero, smul_eq_mul, sub_self, mul_zero] at o
    refine o.congr' ?_ Filter.EventuallyEq.rfl
    have ev : ∀ᶠ ε in 𝓝 (0 : ℝ), 0 ≤ η + ε * link ^ 2 * c x m := by
      have ct : Continuous fun ε : ℝ => η + ε * link ^ 2 * c x m := by fun_prop
      exact (ct.tendsto 0).eventually (lt_mem_nhds (by simpa using hη)) |>.mono fun _ h => le_of_lt h
    filter_upwards [ev] with ε hε
    have all : (allRound fun n => w ^ 2 * (1 + ε * α x m n) * max 0 (η + (ε * link ^ 2) • c x m)) = w ^ 2 * (η + ε * link ^ 2 * c x m) * (4 * Real.pi + ε * allRound (α x m)) := by
      rw [smul_eq_mul, max_eq_right hε]
      have := allRound_lin (f := fun _ => 1) (h := α x m) continuous_const (cα x m) (w ^ 2 * (η + ε * link ^ 2 * c x m)) (w ^ 2 * (η + ε * link ^ 2 * c x m) * ε)
      rw [show (fun n => w ^ 2 * (1 + ε * α x m n) * (η + ε * link ^ 2 * c x m)) = fun n => w ^ 2 * (η + ε * link ^ 2 * c x m) * 1 + w ^ 2 * (η + ε * link ^ 2 * c x m) * ε * α x m n from funext fun n => by ring, this, allRound_one]
      ring
    change (B.doubt ε x m - _) - (B.doubt 0 x m - _) = B.doubt ε x m - allRound fun n => w ^ 2 * (1 + ε * α x m n) * max 0 (η + (ε * link ^ 2) • c x m)
    rw [all, start]
    ring

/-- **So any table at all can be read**, whatever the steps are. The weight of `gravity_from_one_rule` lies on its bound `M`. -/
theorem any_table_at_all (h : Place → Fin 4 → Fin 4 → ℝ) (T : Place → Matrix (Fin 4) (Fin 4) ℝ) (sym : ∀ x i j, T x i j = T x j i) {η link : ℝ} (hη : 0 < η) (hl : link ≠ 0) :
    ∃ D : Directions (rooms cap) (left cap), (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ D.steps = h ∧ Enough D ∧
      ∃ (R : OneRule ℝ) (B : Edges D) (finds : ∀ x, Mover D x → (Fin 3 → ℝ) → ℝ), R.rule 1 0 = η ∧ MadeOfPieces R B link finds ∧ ClocksRead B T := by
  obtain ⟨D, law, hD, enough, w, w0, all⟩ := one_rule_alone_says_nothing h hη hl
  obtain ⟨R, B, finds, hw, hR, made, der⟩ := all fun x m => -(2 * Real.pi * (w ^ 4 * (4 * Real.pi / 15 * seen (T x) fun a => m.motion a 0)))
  refine ⟨D, law, hD, enough, R, B, finds, hR, made, sym, fun x m => ?_⟩
  rw [reads_turns law B x m, hw]
  exact ((der x m).const_sub _).congr_deriv (by ring)

/-- **Where nothing is found, the rule is the bet, piece by piece.** Then *made of pieces that follow one rule* and *two rulers agree* are the same sentence, once balls keep their room and the edge of an empty ball has room for `η` on each unit. So the rule is the bet in a plainer form, and not a weaker one. -/
theorem pieces_are_two_rulers {D : Directions L W} (B : Edges D) {η : ℝ} (R : OneRule ℝ) (hR : ∀ a e, R.rule a e = a * η) (link : ℝ)
    (kept : ∀ x m, room (B.draw x m) (seenBy m.motion (D.leaves x)) = 0) (start : ∀ x m, B.doubt 0 x m = η * B.wide ^ 2 * (4 * Real.pi)) :
    MadeOfPieces R B link (fun _ _ _ => 0) ↔ TwoRulersAgree B η := by
  have key : ∀ x m, ((fun ε => B.doubt ε x m - allRound fun n =>
      R.rule (B.wide ^ 2 * (1 + ε * (B.wide ^ 2 * (2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6)))) ((ε * link ^ 2) • (0 : ℝ))) =o[𝓝 0] fun ε : ℝ => ε) ↔
      HasDerivAt (fun ε => B.doubt ε x m) (η * (B.wide ^ 4 * (edge (B.draw x m) (seenBy m.motion (D.leaves x)) - 2 * room (B.draw x m) (seenBy m.motion (D.leaves x))))) 0 := fun x m => by
    rw [kept, mul_zero, sub_zero, hasDerivAt_iff_isLittleO, edge_eq]
    have c : Continuous fun n => 2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6 := by
      have h1 := B.draw_smooth x m
      have h2 := continuous_bend (seenBy m.motion (D.leaves x))
      fun_prop
    have e : ∀ ε : ℝ, (B.doubt ε x m - allRound fun n =>
        R.rule (B.wide ^ 2 * (1 + ε * (B.wide ^ 2 * (2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6)))) ((ε * link ^ 2) • (0 : ℝ)))
        = B.doubt ε x m - B.doubt 0 x m - (ε - 0) • (η * (B.wide ^ 4 * allRound fun n => 2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6)) := fun ε => by
      have := allRound_lin (f := fun _ => 1) continuous_const c (η * B.wide ^ 2) (η * B.wide ^ 4 * ε)
      simp only [hR]
      rw [start, show (fun n => B.wide ^ 2 * (1 + ε * (B.wide ^ 2 * (2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6))) * η) = fun n => η * B.wide ^ 2 * 1 + η * B.wide ^ 4 * ε * (2 * B.draw x m n - bend (seenBy m.motion (D.leaves x)) n / 6) from funext fun n => by ring, this, allRound_one, smul_eq_mul]
      ring
    simp only [e, sub_zero]
  exact ⟨fun h x m => (key x m).mp (h x m).2.2, fun h x m => ⟨kept x m, continuous_const, (key x m).mpr (h x m)⟩⟩

/-- **Alike links make the rulers agree.** Two things can be read off a link: how much doubt it has room for, and how large it is by echoes. If links are alike, no reading tells one from another. Both readings add along an edge. Then, for all edges made of such links, the one ruler is a fixed multiple of
the other. So *two rulers agree* says no more than that links are alike, as two electrons are. -/
theorem alike_links_make_the_rulers_agree {Link Reading : Type*} (reads : Link → Reading) (alike : ∀ l l', reads l = reads l') (doubt size : Reading → ℝ) (some_size : ∀ l, size (reads l) ≠ 0) :
    ∃ η : ℝ, ∀ edge : Multiset Link, (edge.map fun l => doubt (reads l)).sum = η * (edge.map fun l => size (reads l)).sum := by
  rcases isEmpty_or_nonempty Link with h | ⟨⟨o⟩⟩
  · exact ⟨0, fun e => by rw [Multiset.eq_zero_of_forall_notMem (s := e) fun l => h.elim l]; simp⟩
  · refine ⟨doubt (reads o) / size (reads o), fun e => ?_⟩
    rw [← Multiset.sum_map_mul_left]
    refine congrArg _ (Multiset.map_congr rfl fun l _ => ?_)
    rw [alike l o, div_mul_cancel₀ _ (some_size o)]

/-- **And only alike links do.** If the one ruler is a fixed multiple of the other on every edge, then every link gives as much doubt for its size as any other. -/
theorem only_links_alike_in_this_do {Link : Type*} {doubt size : Link → ℝ} {η : ℝ} (agree : ∀ edge : Multiset Link, (edge.map doubt).sum = η * (edge.map size).sum) (l : Link) : doubt l = η * size l := by
  simpa using agree {l}

/-- **That links are alike is not enough.** Here is a lawful web with enough who move and with all links alike: each has two ways to be, and an edge of `n` links has `2 ^ n`. And the two rulers agree at no rate. So the bet under gravity says more: *echoes count links*. When content changes a ball, the size by
echoes grows and shrinks as the number of links does. -/
theorem alike_links_and_no_gravity : ∃ D : Directions (rooms cap) (left cap), (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧ Enough D ∧
    (∀ x, D.leaves x = fun _ _ _ _ => 0) ∧ ∃ B : Edges D, (∃ n : Fin B.kinds → ℕ, ∀ x m i, B.ways x m i = (2 : ℝ) ^ n i) ∧ ∀ η, ¬ TwoRulersAgree B η := by
  have law := rooms_are_lawful cap
  obtain ⟨D, hD, enough⟩ := any_steps_are_lawful fun _ _ _ => 0
  have only : D.turns = fun _ _ _ _ => 0 := by
    refine (steps_tell_turns fun _ _ _ => 0).unique ⟨fun y a c d => turns_keep law D y a c d, fun y a b c => hD ▸ no_gap law D y a b c⟩
      ⟨fun y a c d => by simp, fun y a b c => by simp [gap]⟩
  have flat : ∀ x, D.leaves x = fun _ _ _ _ => 0 := fun x => by
    rw [loops_from_links law D x, only]
    funext a b c d
    simp [face]
  refine ⟨D, law, enough, flat, fill fun _ _ => 1, ⟨fun i => i, fun x m i => ?_⟩, fun η h => ?_⟩
  · change Fin 2 at i
    change (trace (1 : Matrix (Fin ((i : ℕ) + 1)) (Fin ((i : ℕ) + 1)) ℂ)).re = 2 ^ (i : ℕ)
    fin_cases i <;> simp
  · have e := (fill_doubt (fun _ _ => 1) 0 (Mover.stay D 0)).unique (h 0 (Mover.stay D 0))
    rw [same_room (leaves_is_leaves law 0) (motion_is_own law _) ((fill fun _ _ => 1).draw_smooth 0 _), flat] at e
    have z : ∀ u, own (ein fun _ _ _ _ => 0) u = 0 := fun u => by simp [own, ein, ric, all]
    rw [z, mul_zero, mul_zero, mul_zero] at e
    have l := Real.log_pos one_lt_two
    linarith

/-- **Edges grow in whole steps,** if links are alike, with `k` ways to be each, and echoes count them. Then two edges are equally large, or they differ by at least `log 2 / η`. With `η = 1 / 4`, as gravity has it, that is `4 log 2` of the smallest areas. Einstein's equation knows no such step.
(Bekenstein and Mukhanov told it of black holes in 1995.) -/
theorem edges_grow_in_whole_steps {E : Type*} {size : E → ℝ} {links : E → ℕ} {k : ℕ} (hk : 2 ≤ k) {η : ℝ} (hη : 0 < η) (count : ∀ e, η * size e = links e * Real.log k) {e e' : E} (differ : size e ≠ size e') : Real.log 2 / η ≤ |size e - size e'| := by
  have l2 := Real.log_pos one_lt_two
  have lk : Real.log 2 ≤ Real.log k := Real.log_le_log two_pos (by exact_mod_cast hk)
  have n : (links e : ℤ) - links e' ≠ 0 := fun h => differ (mul_left_cancel₀ hη.ne' (by
    rw [count, count, show links e = links e' by omega]))
  have one : (1 : ℝ) ≤ |(links e : ℝ) - links e'| := by exact_mod_cast Int.one_le_abs n
  have d : η * (size e - size e') = ((links e : ℝ) - links e') * Real.log k := by rw [mul_sub, count, count]; ring
  rw [div_le_iff₀ hη, mul_comm, ← abs_of_pos hη, ← abs_mul, d, abs_mul, abs_of_pos (l2.trans_le lk), ← one_mul (Real.log 2)]
  exact mul_le_mul one lk l2.le (abs_nonneg _)
/-- **A finite room has a largest edge.** If nobody can be more unsure than the room allows, no edge where nothing is found can be larger than this. -/
theorem a_finite_room_has_a_largest_edge (R : OneRule E) (pos : 0 < R.rule 1 0) {a N : ℝ} (ha : 0 ≤ a) (fits : R.rule a 0 ≤ Real.log N) : a ≤ Real.log N / R.rule 1 0 := by
  rw [what_adds_counts (f := fun a => R.rule a 0) (fun a b => R.adds a b 0) (fun a => R.never_less a 0) ha] at fits
  exact (le_div_iff₀ pos).mpr fits

end rulers

open Reconstruction Balls Matrix FromTheLaw Kronecker
open scoped ComplexOrder MatrixOrder Matrix.Norms.L2Operator

/-! ## What is empty is empty for all -/

section law
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

/-- **What is empty looks the same after every way that can be undone.** The account of round trips is itself the state in which nothing is known. This does not reach those who move at a speed: in finite rooms no way that moves can be undone by its echo (`empty_changes_for_movers`, `undone_does_not_move`). For them
it stays a bet. -/
theorem empty_for_one_is_empty_for_all (law : Law W) {g : M} (hg : star g * g = 1) (a : M) : W (g * a * star g) = W a := by
  obtain ⟨n, -, -, cyc, -⟩ := the_whole W law
  rw [mul_assoc, cyc, mul_assoc, hg, mul_one]

/-- What is left by a way is bounded by what is left by going it and coming back, and by the room. -/
theorem no_way_leaves_more_than_there_and_back (law : Law W) (g : M) : ‖W g‖ ^ 2 ≤ (W 1).re * (W (star g * g)).re := by
  obtain ⟨n, ⟨Q, hQ, -⟩, h1, -⟩ := the_whole W law
  have e : W (star g * g) = trace ((Q.act g)ᴴ * Q.act g) := by rw [← hQ, map_mul, Q.echo]
  rw [h1, e, ← hQ g]
  generalize Q.act g = A
  have d : (trace (Aᴴ * A)).re = ∑ i, ∑ j, ‖A j i‖ ^ 2 := by
    simp only [trace, Matrix.diag, Complex.re_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Matrix.mul_apply, Complex.re_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [conjTranspose_apply]
    rw [← Complex.normSq_eq_norm_sq, Complex.star_def, ← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re]
  rw [d, Complex.natCast_re]
  calc ‖trace A‖ ^ 2 ≤ (∑ i, ‖A i i‖) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 2
    _ ≤ (Finset.univ.card : ℝ) * ∑ i, ‖A i i‖ ^ 2 := sq_sum_le_card_mul_sum_sq
    _ ≤ n * ∑ i, ∑ j, ‖A j i‖ ^ 2 := by
      rw [Finset.card_univ, Fintype.card_fin]
      exact mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ => Finset.single_le_sum (f := fun j => ‖A j i‖ ^ 2) (fun j _ => sq_nonneg _) (Finset.mem_univ i)) (Nat.cast_nonneg n)

/-- **What can be undone never leaves more than staying put.** So for such ways nothing is endless. (For ways that cannot be undone there is no such bound.) -/
theorem what_can_be_undone_leaves_no_more_than_staying (law : Law W) {g : M} (hg : star g * g = 1) : ‖W g‖ ≤ (W 1).re := by
  have h := no_way_leaves_more_than_there_and_back law g
  obtain ⟨n, -, h1, -⟩ := the_whole W law
  rw [hg, h1, Complex.natCast_re, ← sq] at h
  rw [h1, Complex.natCast_re]
  exact (pow_le_pow_iff_left₀ (norm_nonneg _) (Nat.cast_nonneg n) two_ne_zero).mp h
/-- **The mirrored account is lawful too.** Call every trip by the name of its echo. No crowd notices. So which way round is called *forwards* is a name. -/
theorem which_way_is_forwards_is_a_name (law : Law W) : Law fun g => star (W g) := by
  intro k m σ a c
  have h := law k m σ a fun i => star (c i)
  have e : ∀ (τ : Equiv.Perm (Fin k)) (x : Fin k → M), side (fun g => star (W g)) τ x = star (side W τ x) := fun τ x => by
    simp only [side, star_prod]
    exact Finset.prod_congr rfl fun t _ => by split <;> simp
  have := (star_nonneg_iff (x := _)).mpr h
  refine this.trans_eq ?_
  simp only [star_sum, star_mul', star_star, e]
end law

/-- **What looks alike to all who can go is what nobody knows anything about.** There is only one such account of a room. -/
theorem alike_for_all_is_nothing_known {n : ℕ} {ρ : Matrix (Fin n) (Fin n) ℂ} (alike : ∀ U : Matrix (Fin n) (Fin n) ℂ, Uᴴ * U = 1 → U * ρ * Uᴴ = ρ) : ∃ c : ℂ, ρ = c • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  have off : ∀ i j, i ≠ j → ρ i j = 0 := fun i j hij => by
    have h := congrFun (congrFun (alike (diagonal fun k => if k = i then -1 else 1) (by
      rw [diagonal_conjTranspose, diagonal_mul_diagonal, ← diagonal_one]
      congr 1; ext k; by_cases hk : k = i <;> simp [hk])) i) j
    rw [diagonal_conjTranspose, mul_diagonal, diagonal_mul] at h
    simp only [ite_true, Pi.star_apply, ite_eq_right hij.symm, star_one, mul_one] at h
    linear_combination (-1 / 2 : ℂ) * h
  have same : ∀ i j, ρ i i = ρ j j := fun i j => by
    let U : Matrix (Fin n) (Fin n) ℂ := Matrix.of fun a b => if Equiv.swap i j a = b then 1 else 0
    have h := congrFun (congrFun (alike U (by
      ext a b
      simp only [U, Matrix.mul_apply, conjTranspose_apply, of_apply, one_apply]
      rw [Finset.sum_eq_single (Equiv.swap i j a) (fun c _ hc => ?_) (fun h => absurd (Finset.mem_univ _) h)]
      · simp [Matrix.one_apply]
      · rw [ite_eq_right (fun e => hc (by rw [← e, Equiv.swap_apply_self])), star_zero, zero_mul])) i) i
    have r : ∀ c, (U * ρ) i c = ρ j c := fun c => by
      rw [Matrix.mul_apply, Finset.sum_eq_single j (fun b _ hb => by simp [U, hb.symm]) (fun h => absurd (Finset.mem_univ _) h)]
      simp [U]
    have s : (U * ρ * Uᴴ) i i = ρ j j := by
      rw [Matrix.mul_apply, Finset.sum_eq_single j (fun c _ hc => by simp [U, hc.symm]) (fun h => absurd (Finset.mem_univ _) h), r]
      simp [U]
    exact h.symm.trans s
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · exact ⟨0, by ext i; exact i.elim0⟩
  · refine ⟨ρ ⟨0, hn⟩ ⟨0, hn⟩, ?_⟩
    ext i j
    by_cases hij : i = j
    · subst hij; simp [same i ⟨0, hn⟩]
    · simp [off i j hij, one_apply, hij]

/-! ## Why nearly every place is almost empty -/

/-- **Nearly every small place is almost empty.** A whole is cut into a small part with room `d` and a rest with room `r`. Take a crowd of ways in which the whole can be, in which no way to look at two copies counts more than another (`fair`). Then, on the average over
the crowd, what the small part knows is as little as this: the square of what sets it off from knowing nothing is `(d² - 1) / (d (d r + 1))`. The more room the rest has, the less is left. (Lubkin, 1978.) -/
theorem nearly_every_small_place_is_almost_empty {ι : Type*} [Fintype ι] {d r : ℕ} (hd : 0 < d) (hr : 0 < r) (p : ι → ℝ) (one : ∑ i, p i = 1) (ψ : ι → Matrix (Fin d) (Fin r) ℂ)
    (unit : ∀ i, trace (ψ i * (ψ i)ᴴ) = 1)
    (fair : ∀ a b c e : Fin d × Fin r, ∑ i, (p i : ℂ) * (ψ i a.1 a.2 * star (ψ i b.1 b.2) * (ψ i c.1 c.2 * star (ψ i e.1 e.2)))
      = ((if a = b then 1 else 0) * (if c = e then 1 else 0) + (if a = e then 1 else 0) * (if c = b then 1 else 0)) / ((d * r : ℂ) * (d * r + 1))) :
    ∑ i, (p i : ℂ) * trace ((ψ i * (ψ i)ᴴ - (1 / d : ℂ) • 1) * (ψ i * (ψ i)ᴴ - (1 / d : ℂ) • 1)) = (d ^ 2 - 1) / (d * (d * r + 1)) := by
  have d0 : (d : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hd.ne'
  have r0 : (r : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hr.ne'
  have dr : (d * r + 1 : ℂ) ≠ 0 := by exact_mod_cast Nat.succ_ne_zero (d * r)
  have open' : ∀ i, trace ((ψ i * (ψ i)ᴴ - (1 / d : ℂ) • 1) * (ψ i * (ψ i)ᴴ - (1 / d : ℂ) • 1)) = trace (ψ i * (ψ i)ᴴ * (ψ i * (ψ i)ᴴ)) - 1 / d := fun i => by
    rw [sub_mul, mul_sub, mul_sub, trace_sub, trace_sub, trace_sub]
    simp only [mul_smul_comm, smul_mul_assoc, mul_one, one_mul, trace_smul, unit, trace_one, Fintype.card_fin, smul_eq_mul]
    field_simp
    ring
  have two : ∑ i, (p i : ℂ) * trace (ψ i * (ψ i)ᴴ * (ψ i * (ψ i)ᴴ)) = (d + r) / (d * r + 1) := by
    have w : ∀ i, (p i : ℂ) * trace (ψ i * (ψ i)ᴴ * (ψ i * (ψ i)ᴴ))
        = ∑ a : Fin d, ∑ b : Fin d, ∑ k : Fin r, ∑ l : Fin r, (p i : ℂ) * (ψ i a k * star (ψ i b k) * (ψ i b l * star (ψ i a l))) := fun i => by
      simp only [trace, Matrix.diag, Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Matrix.mul_apply, Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [Matrix.mul_apply, Matrix.mul_apply, Finset.sum_mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun l _ => by simp only [conjTranspose_apply]
    simp only [w]
    rw [Finset.sum_comm]
    simp_rw [Finset.sum_comm (s := (Finset.univ : Finset ι))]
    have f : ∀ (a b : Fin d) (k l : Fin r), ∑ i, (p i : ℂ) * (ψ i a k * star (ψ i b k) * (ψ i b l * star (ψ i a l)))
        = ((if a = b then 1 else 0) + (if k = l then 1 else 0)) / ((d * r : ℂ) * (d * r + 1)) := fun a b k l => by
      have := fair (a, k) (b, k) (b, l) (a, l)
      simp only [Prod.mk.injEq, and_true, true_and] at this
      rw [this]
      by_cases h1 : a = b <;> by_cases h2 : k = l <;> simp [h1, h2, eq_comm]
    have c1 : ∑ a : Fin d, ∑ b : Fin d, ∑ k : Fin r, ∑ l : Fin r, ((if a = b then (1 : ℂ) else 0) + (if k = l then 1 else 0)) = d * r ^ 2 + d ^ 2 * r := by
      simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, ← Finset.mul_sum, mul_one]
      ring
    simp only [f, ← Finset.sum_div]
    rw [c1]
    field_simp
    ring
  simp_rw [open']
  simp only [mul_sub, Finset.sum_sub_distrib, two, ← Finset.sum_mul, ← Complex.ofReal_sum, one, Complex.ofReal_one, one_mul]
  field_simp
  ring

/-! ## What comes out of a black hole -/

/-- **What has come out can be no more unsure than what is left inside allows.** A whole is cut into what has come out, with room `r`, and what is left inside, with room `b`. Nothing else belongs to it (`ψ` is all there is). Then the doubt of what has come out is at most
`log b`, however large it is. So while a hole shrinks, doubt has to come down again, and when nothing is left inside, nothing is in doubt. (Page, 1993.) -/
theorem what_came_out_is_held_by_what_is_left {r b : ℕ} (ψ : Matrix (Fin r) (Fin b) ℂ) (unit : trace (ψ * ψᴴ) = 1) :
    ∑ i, Real.negMulLog ((isHermitian_mul_conjTranspose_self ψ).eigenvalues i) ≤ Real.log b := by
  set hA := isHermitian_mul_conjTranspose_self ψ
  set q := hA.eigenvalues
  have q0 : ∀ i, 0 ≤ q i := (posSemidef_self_mul_conjTranspose ψ).eigenvalues_nonneg
  have q1 : ∑ i, q i = 1 := by
    have h := hA.trace_eq_sum_eigenvalues
    rw [unit] at h
    exact Complex.ofReal_injective (by rw [Complex.ofReal_sum]; exact h.symm)
  set S := Finset.univ.filter fun i => q i ≠ 0
  have S1 : ∑ i ∈ S, q i = 1 := by rw [← q1]; exact Finset.sum_filter_ne_zero _
  have card : S.card ≤ b := by
    have h := hA.rank_eq_card_non_zero_eigs
    rw [Fintype.card_subtype] at h
    calc S.card = (ψ * ψᴴ).rank := h.symm
      _ ≤ ψ.rank := rank_mul_le_left _ _
      _ ≤ b := by simpa using rank_le_card_width ψ
  have k0 : 0 < S.card := Finset.card_pos.mpr (by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    rw [h, Finset.sum_empty] at S1
    exact zero_ne_one S1)
  have k0' : (0 : ℝ) < S.card := Nat.cast_pos.mpr k0
  calc ∑ i, Real.negMulLog (q i) = ∑ i ∈ S, Real.negMulLog (q i) := by
        refine (Finset.sum_subset (Finset.filter_subset _ _) fun i _ hi => ?_).symm
        have : q i = 0 := by simpa [S] using hi
        rw [this, Real.negMulLog_zero]
    _ ≤ ∑ i ∈ S, (q i * Real.log S.card + (1 / S.card - q i)) := Finset.sum_le_sum fun i hi => by
        have p : 0 < q i := lt_of_le_of_ne (q0 i) (Ne.symm (Finset.mem_filter.mp hi).2)
        have h := Real.log_le_sub_one_of_pos (show 0 < 1 / (S.card * q i) by positivity)
        rw [Real.log_div one_ne_zero (by positivity), Real.log_one, Real.log_mul k0'.ne' p.ne', zero_sub] at h
        have m := mul_le_mul_of_nonneg_left h p.le
        have e : q i * (1 / (S.card * q i) - 1) = 1 / S.card - q i := by field_simp
        rw [e] at m
        rw [Real.negMulLog]
        linarith
    _ = Real.log S.card := by
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, S1, Finset.sum_sub_distrib, S1, Finset.sum_const, nsmul_eq_mul, mul_one_div_cancel k0'.ne']
        ring
    _ ≤ Real.log b := Real.log_le_log k0' (Nat.cast_le.mpr card)

/-- **Whoever is sure is alone.** A pair is weighed by `ρ`. If one side is as sure as can be (one single way `v`), then the two sides share nothing at all. -/
theorem whoever_is_sure_is_alone {n m : ℕ} {ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ} (h : ρ.PosSemidef) {v : Fin n → ℂ} (sure : oneSide ρ = vecMulVec v (star v)) (unit : star v ⬝ᵥ v = 1) :
    ρ = oneSide ρ ⊗ₖ otherSide ρ := by
  obtain ⟨B, hB⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp (nonneg_iff_posSemidef.mpr h)
  have ent : ∀ i k j l, ρ (i, k) (j, l) = ∑ s, star (B s (i, k)) * B s (j, l) := fun i k j l => by rw [hB]; rfl
  have kill : ∀ w : Fin n → ℂ, star v ⬝ᵥ w = 0 → ∀ s k, ∑ j, B s (j, k) * w j = 0 := fun w hw => by
    have z : ∑ k, ∑ s, star (∑ j, B s (j, k) * w j) * (∑ j, B s (j, k) * w j) = 0 := by
      calc ∑ k, ∑ s, star (∑ j, B s (j, k) * w j) * (∑ j, B s (j, k) * w j)
          = ∑ i, ∑ j, star (w i) * oneSide ρ i j * w j := by
            simp only [oneSide, of_apply, ent, star_sum, star_mul', Finset.sum_mul_sum, Finset.mul_sum, Finset.sum_mul]
            rw [Finset.sum_comm' (t' := Finset.univ) (s' := fun _ => Finset.univ) (by simp)]
            rw [Finset.sum_comm]
            simp_rw [Finset.sum_comm (s := (Finset.univ : Finset (Fin n × Fin m)))]
            rw [Finset.sum_comm]
            refine Eq.trans ?_ Finset.sum_comm
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_comm]
            exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun s _ => by ring
        _ = star (star v ⬝ᵥ w) * (star v ⬝ᵥ w) := by
            simp only [sure, vecMulVec_apply, dotProduct, star_sum, star_mul', Finset.sum_mul_sum, Pi.star_apply, star_star]
            exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
        _ = 0 := by rw [hw, mul_zero]
    intro s k
    have pos : ∀ k s, 0 ≤ star (∑ j, B s (j, k) * w j) * (∑ j, B s (j, k) * w j) := fun k s => star_mul_self_nonneg _
    have z1 := (Finset.sum_eq_zero_iff_of_nonneg fun k _ => Finset.sum_nonneg fun s _ => pos k s).mp z k (Finset.mem_univ _)
    have z2 := (Finset.sum_eq_zero_iff_of_nonneg fun s _ => pos k s).mp z1 s (Finset.mem_univ _)
    exact star_mul_self_eq_zero.mp z2
  set β : (Fin n × Fin m) → Fin m → ℂ := fun s k => ∑ j, B s (j, k) * v j
  have form : ∀ s i k, B s (i, k) = β s k * star (v i) := fun s i k => by
    have := kill (fun j => (if j = i then 1 else 0) - v j * star (v i)) (by
      simp only [dotProduct, mul_sub, Finset.sum_sub_distrib, Pi.star_apply, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true, ← mul_assoc, ← Finset.sum_mul]
      have u : ∑ j, star (v j) * v j = 1 := unit
      rw [u, one_mul, sub_self]) s k
    simp only [mul_sub, Finset.sum_sub_distrib, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true, ← mul_assoc, ← Finset.sum_mul] at this
    exact sub_eq_zero.mp this
  have split : ∀ i k j l, ρ (i, k) (j, l) = v i * star (v j) * ∑ s, star (β s k) * β s l := fun i k j l => by
    rw [ent, Finset.mul_sum]
    exact Finset.sum_congr rfl fun s _ => by rw [form, form s j l, star_mul', star_star]; ring
  have other : ∀ k l, otherSide ρ k l = ∑ s, star (β s k) * β s l := fun k l => by
    have u : ∑ j, star (v j) * v j = 1 := unit
    simp only [otherSide, of_apply, split, ← Finset.sum_mul]
    rw [show ∑ i, v i * star (v i) = 1 from (Finset.sum_congr rfl fun i _ => mul_comm _ _).trans u, one_mul]
  ext ⟨i, k⟩ ⟨j, l⟩
  rw [kroneckerMap_apply, sure, vecMulVec_apply, Pi.star_apply, other, split]

/-- **Nothing anywhere foretold it.** Let a thing be as sure as can be of one way. Ask it any question `q`, and let anyone anywhere look at any mark `e`. The two have nothing to do with each other. So there is no record in any world of this law from which one could
have told better than by chance what the answer would be. Whoever asks why it was this answer asks for a record that does not exist. -/
theorem nothing_anywhere_foretold_it {n m : ℕ} {ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ} (h : ρ.PosSemidef) {v : Fin n → ℂ} (sure : oneSide ρ = vecMulVec v (star v)) (unit : star v ⬝ᵥ v = 1)
    (q : Matrix (Fin n) (Fin n) ℂ) (e : Matrix (Fin m) (Fin m) ℂ) : trace (ρ * (q ⊗ₖ e)) = trace (oneSide ρ * q) * trace (otherSide ρ * e) := by
  conv_lhs => rw [whoever_is_sure_is_alone h sure unit]
  rw [← mul_kronecker_mul, trace_kronecker]

/-- **Two cannot both answer for a quarrel.** At `b` there are two questions that quarrel: in the one order they leave the opposite of what they leave in the other. The inside answers for both (`a`), and so does the light that came out long ago (`e`). Suppose that the two were separate things: what is done at the one does not
matter at the other, nor at `b`. Then there is nothing there at all. So if both answer, they are not two separate things. (Plain notes can be kept twice, as often as one likes. They never quarrel.) -/
theorem two_cannot_both_answer_for_a_quarrel {V : Type*} [AddCommGroup V] [Module ℂ V] {ψ : V} {x z ax az ex ez : V →ₗ[ℂ] V} (quarrel : ∀ v, x (z v) = -z (x v)) (can_go_back : ∀ v, x (z v) = 0 → v = 0)
    (ax' : x ψ = ax ψ) (az' : z ψ = az ψ) (ex' : x ψ = ex ψ) (apart_ab : ∀ v, x (az v) = az (x v)) (apart_eb : ∀ v, z (ex v) = ex (z v)) (apart_ae : ∀ v, az (ex v) = ex (az v)) : ψ = 0 := by
  have h : x (z ψ) = z (x ψ) := by
    rw [az', apart_ab, ex', apart_ae, ← az', apart_eb]
  refine can_go_back ψ ?_
  have q := quarrel ψ
  rw [h] at q ⊢
  have two : (2 : ℂ) • z (x ψ) = 0 := by rw [two_smul]; nth_rewrite 1 [q]; exact neg_add_cancel _
  exact (smul_eq_zero.mp two).resolve_left two_ne_zero
/-! ## The inner clock and the clock on the wall -/

/-- **Two clocks differ by a way of one's own.** `u` carries things round by the inner clock of a part, `s` by the clock on the wall. Whether or not the part is in balance, the one is the other followed by a way `c t` in the part itself. And these ways fit together. (Connes, 1973.) -/
theorem two_clocks_differ_by_a_way_of_ones_own {R : Type*} [Monoid R] (u s : ℝ → Rˣ) (hu : ∀ t t', u (t + t') = u t * u t') (hs : ∀ t t', s (t + t') = s t * s t') :
    (∀ t (a : R), (u t : R) * a * ((u t)⁻¹ : Rˣ) = ((u t * (s t)⁻¹ : Rˣ) : R) * ((s t : R) * a * ((s t)⁻¹ : Rˣ)) * ((u t * (s t)⁻¹)⁻¹ : Rˣ)) ∧
      ∀ t t', u (t + t') * (s (t + t'))⁻¹ = u t * (s t)⁻¹ * (s t * (u t' * (s t')⁻¹) * (s t)⁻¹) := by
  refine ⟨fun t a => ?_, fun t t' => ?_⟩
  · simp [mul_assoc]
  · rw [hu, hs]; group

/-! ## Forces -/

/-- What loops in a name cost and carry, at a place: pairs of what they leave. `F b c` is what the small loop in the directions `b` and `c` leaves in a name. -/
noncomputable def carries (F : Fin 4 → Fin 4 → ℝ) (b d : Fin 4) : ℝ := ∑ c, sg c * F b c * F d c - g b d / 4 * ∑ a, ∑ c, sg a * sg c * F a c * F a c

/-- By how much the content of the loops spills, if `F` changes by `G a` in the direction `a`. -/
noncomputable def spills (F : Fin 4 → Fin 4 → ℝ) (G : Fin 4 → Fin 4 → Fin 4 → ℝ) (d : Fin 4) : ℝ :=
  ∑ a, sg a * (∑ c, sg c * (G a a c * F d c + F a c * G a d c)) - 1 / 2 * ∑ a, ∑ c, sg a * sg c * F a c * G d a c

/-- What flows: the source of the loops. -/
noncomputable def flows (G : Fin 4 → Fin 4 → Fin 4 → ℝ) (c : Fin 4) : ℝ := ∑ a, sg a * G a a c

/-- **What spills is what pushes.** Round a box, loops in a name close (`box`). Then what their content loses is what they push on their source. -/
theorem what_spills_is_what_pushes {F : Fin 4 → Fin 4 → ℝ} {G : Fin 4 → Fin 4 → Fin 4 → ℝ} (turnF : ∀ b c, F c b = -F b c) (turn : ∀ a b c, G a c b = -G a b c) (box : ∀ a b c, G a b c + G b c a + G c a b = 0) (d : Fin 4) :
    spills F G d = ∑ c, sg c * F d c * flows G c := by
  set X := ∑ a, ∑ c, sg a * sg c * F a c * G a d c with hX
  have s : ∑ a, ∑ c, sg a * sg c * F a c * G c d a = -X := by
    rw [hX, Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun c _ => by rw [turnF a c]; ring
  have y : ∑ a, ∑ c, sg a * sg c * F a c * G d a c = 2 * X := by
    have e : ∀ a c, sg a * sg c * F a c * G d a c = sg a * sg c * F a c * G a d c - sg a * sg c * F a c * G c d a := fun a c => by
      rw [show G d a c = G a d c - G c d a by linarith [box a c d, turn a c d, turn c d a, turn d a c]]
      ring
    simp only [e, Finset.sum_sub_distrib, s]
    rw [← hX]
    ring
  have first : ∑ a, sg a * (∑ c, sg c * (G a a c * F d c + F a c * G a d c)) = (∑ c, sg c * F d c * flows G c) + X := by
    simp only [flows, Finset.mul_sum, mul_add, Finset.sum_add_distrib]
    congr 1
    · rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun c _ => by ring
    · exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun c _ => by ring
  rw [spills, first, y]
  ring

/-- **That nothing spills is not enough.** Here is a wave of light: it leaves nothing in some directions (`det = 0`), its loops close, nothing spills, and yet something flows. -/
theorem that_nothing_spills_is_not_enough : ∃ (F : Matrix (Fin 4) (Fin 4) ℝ) (G : Fin 4 → Fin 4 → Fin 4 → ℝ), F.det = 0 ∧ (∀ b c, F c b = -F b c) ∧ (∀ a b c, G a c b = -G a b c) ∧
    (∀ a b c, G a b c + G b c a + G c a b = 0) ∧ (∀ d, spills F G d = 0) ∧ flows G 3 ≠ 0 := by
  refine ⟨!![0, 1, 0, 0; -1, 0, 0, -1; 0, 0, 0, 0; 0, 1, 0, 0],
    fun a b c => if (a = 3 ∨ a = 0) ∧ b = 0 ∧ c = 3 then 1 else if (a = 3 ∨ a = 0) ∧ b = 3 ∧ c = 0 then -1 else 0, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  · intro b c; fin_cases b <;> fin_cases c <;> simp
  · intro a b c; fin_cases a <;> fin_cases b <;> fin_cases c <;> simp
  · intro a b c; fin_cases a <;> fin_cases b <;> fin_cases c <;> simp
  · intro d; fin_cases d <;> simp [spills, sg, Fin.sum_univ_four]
  · simp [flows, sg, Fin.sum_univ_four]

/-- **Forces obey their law.** A name has several parts (`κ`; one for light, three for the weak force, eight for the strong one). What small loops leave in the part `k` is `F k`, and how that changes from place to place is `G k`. Round a box loops close. Their content is counted by squares. Let nothing spill, and
let nothing spill either if an even extra `E` is laid over one part at a time, one that leaves something in every direction. Then nothing flows, in no part. These are the equations of light, and of the two other forces, where there is no source. -/
theorem forces_obey_their_law {κ : Type*} [Fintype κ] [DecidableEq κ] {F : κ → Fin 4 → Fin 4 → ℝ} {G : κ → Fin 4 → Fin 4 → Fin 4 → ℝ} {E : Fin 4 → Fin 4 → ℝ} (turnF : ∀ k b c, F k c b = -F k b c) (turnE : ∀ b c, E c b = -E b c)
    (turn : ∀ k a b c, G k a c b = -G k a b c) (box : ∀ k a b c, G k a b c + G k b c a + G k c a b = 0) (no_blind_spot : (Matrix.of E).det ≠ 0) (kept : ∀ d, ∑ k, spills (F k) (G k) d = 0)
    (kept_with : ∀ o d, ∑ k, spills (fun b c => F k b c + if k = o then E b c else 0) (G k) d = 0) (o : κ) (c : Fin 4) : flows (G o) c = 0 := by
  have h : Matrix.of E *ᵥ (fun c => sg c * flows (G o) c) = 0 := funext fun d => by
    have k1 := kept d
    have k2 := kept_with o d
    have e1 : ∀ k, spills (fun b c => F k b c + if k = o then E b c else 0) (G k) d = spills (F k) (G k) d + if k = o then ∑ c, sg c * E d c * flows (G o) c else 0 := fun k => by
      rw [what_spills_is_what_pushes (fun b c => by rw [turnF k b c]; split <;> [rw [turnE b c]; skip] <;> ring) (turn k) (box k), what_spills_is_what_pushes (turnF k) (turn k) (box k)]
      split
      · rename_i hk
        rw [hk, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun c _ => by ring
      · simp
    simp only [e1, Finset.sum_add_distrib, k1, zero_add, Finset.sum_ite_eq', Finset.mem_univ, ite_true] at k2
    rw [Pi.zero_apply, ← k2]
    simp only [mulVec, dotProduct, of_apply]
    exact Finset.sum_congr rfl fun c _ => by ring
  have z := congrFun (eq_zero_of_mulVec_eq_zero no_blind_spot h) c
  rcases mul_eq_zero.mp z with h | h
  · fin_cases c <;> simp [sg] at h
  · exact h
/-- **What that premise is worth.** For light, an even extra can be laid over, because two lights cross without touching. For a name with several parts nothing like that is known from elsewhere, and there the two premises say the same as the conclusion. -/
theorem the_premise_is_the_law_itself {κ : Type*} [Fintype κ] [DecidableEq κ] {F : κ → Fin 4 → Fin 4 → ℝ} {G : κ → Fin 4 → Fin 4 → Fin 4 → ℝ} {E : Fin 4 → Fin 4 → ℝ} (turnF : ∀ k b c, F k c b = -F k b c) (turnE : ∀ b c, E c b = -E b c)
    (turn : ∀ k a b c, G k a c b = -G k a b c) (box : ∀ k a b c, G k a b c + G k b c a + G k c a b = 0) (no_blind_spot : (Matrix.of E).det ≠ 0) :
    ((∀ d, ∑ k, spills (F k) (G k) d = 0) ∧ ∀ o d, ∑ k, spills (fun b c => F k b c + if k = o then E b c else 0) (G k) d = 0) ↔ ∀ o c, flows (G o) c = 0 := by
  refine ⟨fun h o c => forces_obey_their_law turnF turnE turn box no_blind_spot h.1 h.2 o c, fun h => ⟨fun d => ?_, fun o d => ?_⟩⟩
  · exact Finset.sum_eq_zero fun k _ => by rw [what_spills_is_what_pushes (turnF k) (turn k) (box k)]; simp [h]
  · exact Finset.sum_eq_zero fun k _ => by
      rw [what_spills_is_what_pushes (fun b c => by rw [turnF k b c]; split <;> [rw [turnE b c]; skip] <;> ring) (turn k) (box k)]; simp [h]

/-! ## Why one light for all -/

/-- **One move, one light.** Two kinds of messages have each its own light, with the squares `α` and `β` of their speeds. Someone moves, and takes both kinds along in one and the same move `Λ`: for each kind the pair counts stay as they were. And they do move: what they call one step ahead takes time for us
(`Λ 0 1 ≠ 0`). Then the two lights are one. With two lights, whoever moves could tell that they do, with nothing from outside to compare with. -/
theorem one_move_one_light {Λ : Matrix (Fin 4) (Fin 4) ℝ} {α β : ℝ} (one : ∀ i j, ∑ k, (![-α, 1, 1, 1] : Fin 4 → ℝ) k * Λ k i * Λ k j = if i = j then (![-α, 1, 1, 1] : Fin 4 → ℝ) i else 0)
    (other : ∀ i j, ∑ k, (![-β, 1, 1, 1] : Fin 4 → ℝ) k * Λ k i * Λ k j = if i = j then (![-β, 1, 1, 1] : Fin 4 → ℝ) i else 0) {i : Fin 3} (moves : Λ 0 i.succ ≠ 0) : α = β := by
  have h1 := one i.succ i.succ
  have h2 := other i.succ i.succ
  rw [Fin.sum_univ_succ] at h1 h2
  have e : ∀ (γ : ℝ) (k : Fin 3), (![-γ, 1, 1, 1] : Fin 4 → ℝ) k.succ = 1 := fun γ k => by fin_cases k <;> rfl
  simp only [e, ite_true, Matrix.cons_val_zero] at h1 h2
  have h : (β - α) * Λ 0 i.succ ^ 2 = 0 := by linear_combination h1 - h2
  rcases mul_eq_zero.mp h with h | h
  · linarith
  · exact absurd (pow_eq_zero_iff two_ne_zero |>.mp h) moves

/-- **Where nothing is known, nothing can be won**, whatever things cost. -/
theorem nothing_known_gives_nothing {ι : Type*} [Fintype ι] (p : ℝ) (c : ι → ℝ) : InsideKernel.Bets.NoExchangeWins (fun _ => p) c := by
  intro k σ
  have e : ∀ x : Fin k → ι, InsideKernel.Bets.weigh (fun _ => p) x = p ^ k := fun x => by simp [InsideKernel.Bets.weigh]
  simp only [e, ← Finset.mul_sum]
  exact (congrArg _ (Equiv.sum_comp σ fun x => InsideKernel.Bets.bill c x)).ge

/-! ## What stands free of the law

Nobody can draw these from the law, because there are lawful worlds in which they fail. So nobody owes a reason for them *from the law*. They are bets about nature. (For the two rulers see `the_bet_stands_free`.) -/

/-- One lawful web, the same places, and any two sets of steps on them. -/
theorem any_two_sets_of_steps (h h' : Place → Fin 4 → Fin 4 → ℝ) : ∃ D D' : Directions (rooms cap) (left cap), D.spot = D'.spot ∧ D.steps = h ∧ D'.steps = h' := by
  obtain ⟨u, ⟨turn, shut⟩, -⟩ := steps_tell_turns h
  obtain ⟨u', ⟨turn', shut'⟩, -⟩ := steps_tell_turns h'
  exact ⟨worldOf h u turn shut, worldOf h' u' turn' shut', rfl, funext fun x => funext fun a => funext fun c => (step_smooth h x a c).deriv, funext fun x => funext fun a => funext fun c => (step_smooth h' x a c).deriv⟩

/-- **One light stands free.** In one lawful web there can be two sets of steps on the same places: for the one, time runs a little faster against space than for the other. So there are two lights. -/
theorem two_lights_are_lawful : (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧
    ∃ D D' : Directions (rooms cap) (left cap), D.spot = D'.spot ∧ D.steps = (fun _ _ _ => 0) ∧ D'.steps = fun _ a c => if a = 0 ∧ c = 0 then 1 else 0 :=
  ⟨rooms_are_lawful cap, any_two_sets_of_steps _ _⟩
/-- **And the law does not make ways keep what the bet says they keep.** In the same web there is a way that another way undoes, and that changes what light and time have in common for all. -/
theorem keeps_can_fail (x : Place) : ∃ w b : (rooms cap).Hom (Sum.inl x) (Sum.inl x), (rooms cap).comp b w = (rooms cap).id _ ∧
    pair (left cap) ((rooms cap).comp ((rooms cap).echo w) w) ((rooms cap).comp ((rooms cap).echo w) w) ≠ pair (left cap) ((rooms cap).id (Sum.inl x)) ((rooms cap).id (Sum.inl x)) := by
  refine ⟨((2 : ℂ) • (1 : Go) : Go), ((1 / 2 : ℂ) • (1 : Go) : Go), ?_, ?_⟩
  · change ((1 / 2 : ℂ) • (1 : Go)) * ((2 : ℂ) • (1 : Go)) = 1
    simp
  · change both (((2 : ℂ) • (1 : Go))ᴴ * ((2 : ℂ) • (1 : Go))) (((2 : ℂ) • (1 : Go))ᴴ * ((2 : ℂ) • (1 : Go))) ≠ both (1 : Go) 1
    rw [both_self, both_self]
    simp [det_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num

/-- **What can be undone does not move.** In the worlds of `any_steps_are_lawful`, whoever goes a way that its echo undoes stays at rest. They may turn round, and that is all. -/
theorem undone_does_not_move (h : Place → Fin 4 → Fin 4 → ℝ) (u : Place → Turns) (turn : ∀ x a c d, u x a d c = -u x a c d)
    (shut : ∀ x a b c, gap u h x a b c = 0) (x : Place) (G : Go) (k) (undone : Gᴴ * G = 1) (a : Fin 4) :
    (Mover.motion (⟨G, k⟩ : Mover (worldOf h u turn shut) x)) a 0 = if a = 0 then 1 else 0 := by
  have other : G * Gᴴ = 1 := mul_eq_one_comm.mp undone
  change sg a * (both (FromTheLaw.four a) (G * FromTheLaw.four 0 * Gᴴ)).re = _
  have f0 : FromTheLaw.four 0 = 1 := rfl
  rw [f0, Matrix.mul_one, other, ← f0, four_interval, Complex.ofReal_re]
  fin_cases a <;> simp [g, sg]

/-- **And for those who do move, what is empty does not look the same** in a finite room: staying put leaves `2 t` instead of `2`. -/
theorem empty_changes_for_movers {t x y z : ℝ} (h : 0 < t + z) (unit : t ^ 2 = 1 + x ^ 2 + y ^ 2 + z ^ 2) : trace (goOf t x y z * (goOf t x y z)ᴴ) = 2 * t := by
  rw [goOf_square h unit, trace_fin_two_of]
  ring

end InsideKernel.Closed
