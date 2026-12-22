import InsideKernel.Islands

/-!
# What a loop leaves over

Go round a loop and come back. What is left over? There are three answers, and they put the Universal Hyperbolic Law,
the Singularity Inversion Hypothesis and the web of records in one place.

**The keystone.** `what_a_loop_leaves`: what is left over is one complex number. Its size is the evidence gathered on the
way, its angle the turn, and both simply add along the loop. `nothing_is_no_arrow_and_no_turn`: nothing is left over exactly
if neither of the two is. `part_of_the_leftover`: whichever part one looks at, it vanishes exactly if that part has a view
from outside. `no_arrow_iff_units`: if no loop leaves an arrow, every place can choose its unit so that all links only turn.

**Nothing.** Then there is a view from outside. `outside_view_iff`: places can be put on one common map exactly if every
loop closes. `outside_is_a_choice`: that map is never the only one. `one_table_one_view`: whoever shares one table has
one.

**A turn.** `only_a_turn`. This is all that a closed whole can leave over: `whole_leaves_a_turn`, `whole_only_turns`,
`no_arrow_in_the_whole`. It takes three answers to leave one: `two_answers_leave_nothing`, `three_answers_leave_a_turn`.

**An arrow.** `only_an_arrow`. This is what a loop leaves over for someone who sees a part: `chances_leave_an_arrow`.
`part_twist`: for a part it matters where a loop is entered. `twist_is_evidence`: it matters by exactly the odds.
`no_start_iff_unsure`: it stops mattering only for a part that is completely unsure.

**The two are one number.** What is left over is a ratio, and ratios multiply. Read as difference over sum (`reading`),
ratios add by one law, `reading_mul`. Its size gives the plus sign (`reading_of_evidence`, UHL), its angle the minus sign
(`reading_of_turn`, SIH). `evidence_adds`: the rule for adding evidence is the Universal Hyperbolic Law.

**When nothing is hidden but chance.** For a network that jumps by chance, `balance_iff_every_loop` and
`balance_iff_three_readings` say when there is no arrow, the second from three readings of anything at all, and
`loops_iff_readings` says that the two are the same question. `steps_hide_what_loops_show`: counting steps is not enough.
`balance_never_turns`, `clock_pays`: such a network can only turn if it is fed, and the bill is the Universal Hyperbolic
Law.
-/

namespace InsideKernel.Reconstruction

open Matrix

universe u v

/-! ## Nothing left over: a view from outside -/

section Outside

/-- **There is a view from outside exactly if every loop closes.** `link x y` says how `x` has to be changed to become
`y`. A view from outside gives every place a spot on one common map, so that each link is the difference of two spots.
There is one exactly if it never matters by which way one goes. -/
theorem outside_view_iff {V G : Type*} [Nonempty V] [Group G] (link : V → V → G) :
    (∃ view : V → G, ∀ x y, link x y = view y * (view x)⁻¹) ↔ ∀ x y z, link y z * link x y = link x z := by
  constructor
  · rintro ⟨view, h⟩ x y z
    rw [h, h, h]; group
  · intro h
    obtain ⟨o⟩ := ‹Nonempty V›
    exact ⟨fun y => link o y, fun x y => by rw [eq_mul_inv_iff_mul_eq]; exact h o x y⟩

/-- **And it is always a choice.** Any two views from outside of the same links differ by one change, the same for every
place. Nobody inside can tell which of them is meant. -/
theorem outside_is_a_choice {V G : Type*} [Nonempty V] [Group G] {link : V → V → G} {view view' : V → G}
    (h : ∀ x y, link x y = view y * (view x)⁻¹) (h' : ∀ x y, link x y = view' y * (view' x)⁻¹) :
    ∃ c, ∀ y, view' y = view y * c := by
  obtain ⟨o⟩ := ‹Nonempty V›
  refine ⟨(view o)⁻¹ * view' o, fun y => ?_⟩
  rw [← mul_assoc, ← h o y, h' o y]; group

/-- **One table, one view.** Let all that two sides have in common go through one record. Take any good corner of the
table, `n` rows with `n` columns. Changing from one corner to another is then the difference of two spots on one map. So
it does not matter at which columns the change is read, nor by which way one goes. -/
theorem one_table_one_view {K P Q : Type*} [Field K] {n : ℕ} {T : P → Q → K} (h : Through n T) :
    ∃ view : (Fin n → P) → Matrix (Fin n) (Fin n) K, ∀ (r r' : Fin n → P) (c : Fin n → Q),
      (window T r c).det ≠ 0 → window T r' c * (window T r c)⁻¹ = view r' * (view r)⁻¹ := by
  obtain ⟨a, b, h⟩ := h
  let A : (Fin n → P) → Matrix (Fin n) (Fin n) K := fun r => Matrix.of fun i k => a (r i) k
  have split : ∀ (r : Fin n → P) (c : Fin n → Q), window T r c = A r * Matrix.of fun k j => b k (c j) := fun r c => by
    ext i j; simp [window, A, Matrix.mul_apply, h]
  refine ⟨A, fun r r' c good => ?_⟩
  set B : Matrix (Fin n) (Fin n) K := Matrix.of fun k j => b k (c j) with hB
  rw [split r c, Matrix.det_mul] at good
  have hb : IsUnit B.det := isUnit_iff_ne_zero.mpr (right_ne_zero_of_mul good)
  rw [split r' c, split r c, Matrix.mul_inv_rev, Matrix.mul_assoc, ← Matrix.mul_assoc B, Matrix.mul_nonsing_inv _ hb,
    Matrix.one_mul]

end Outside

/-! ## One law for both -/

section Reading

/-- How a ratio is read: difference over sum. A ratio of one reads as zero, a ratio without end reads as one. -/
def reading {K : Type*} [Field K] (z : K) : K := (z - 1) / (z + 1)

theorem reading_ratio {K : Type*} [Field K] {p q : K} (hq : q ≠ 0) : reading (p / q) = (p - q) / (p + q) := by
  have h1 : p / q - 1 = (p - q) / q := by field_simp
  have h2 : p / q + 1 = (p + q) / q := by field_simp
  rw [reading, h1, h2, div_div_div_cancel_right₀ hq]

/-- **One law.** Ratios multiply. So their readings add as `(a + b) / (1 + a b)`. -/
theorem reading_mul {K : Type*} [Field K] (two : (2 : K) ≠ 0) {z w : K} (hz : z + 1 ≠ 0) (hw : w + 1 ≠ 0) :
    reading (z * w) = (reading z + reading w) / (1 + reading z * reading w) := by
  have h1 : 1 + reading z * reading w = 2 * (z * w + 1) / ((z + 1) * (w + 1)) := by
    rw [reading, reading]; field_simp; ring
  have h2 : reading z + reading w = 2 * (z * w - 1) / ((z + 1) * (w + 1)) := by
    rw [reading, reading]; field_simp; ring
  rw [h1, h2, div_div_div_cancel_right₀ (mul_ne_zero hz hw), mul_div_mul_left _ _ two, reading]

/-- **Size and angle.** Write a ratio as `exp (2 w)`. It reads as `tanh w`, for every complex `w`. -/
theorem reading_exp (w : ℂ) : reading (Complex.exp (2 * w)) = Complex.tanh w := by
  have hE : Complex.exp w ≠ 0 := Complex.exp_ne_zero w
  have e2 : Complex.exp (2 * w) = Complex.exp w * Complex.exp w := by rw [two_mul, Complex.exp_add]
  have s : Complex.sinh w = (Complex.exp w * Complex.exp w - 1) / Complex.exp w / 2 := by
    rw [Complex.sinh, Complex.exp_neg]; field_simp
  have c : Complex.cosh w = (Complex.exp w * Complex.exp w + 1) / Complex.exp w / 2 := by
    rw [Complex.cosh, Complex.exp_neg]; field_simp
  rw [Complex.tanh_eq_sinh_div_cosh, s, c, div_div_div_cancel_right₀ two_ne_zero, div_div_div_cancel_right₀ hE, e2,
    reading]

/-- The size of a ratio: the Universal Hyperbolic Law. -/
theorem reading_of_evidence (r : ℝ) : reading (Complex.exp (2 * r)) = (Real.tanh r : ℂ) := by
  rw [reading_exp, Complex.ofReal_tanh]

/-- The angle of a ratio: the law with the other sign. -/
theorem reading_of_turn (θ : ℝ) : reading (Complex.exp (2 * (θ * Complex.I))) = (Real.tan θ : ℂ) * Complex.I := by
  rw [reading_exp, Complex.tanh_mul_I, Complex.ofReal_tan]

/-- **Difference over sum is the hyperbolic tangent of half the evidence.** Evidence is the logarithm of the odds. -/
theorem asymmetry {p q : ℝ} (hp : 0 < p) (hq : 0 < q) : (p - q) / (p + q) = Real.tanh (Real.log (p / q) / 2) := by
  have h := reading_of_evidence (Real.log (p / q) / 2)
  have e : Complex.exp (2 * ((Real.log (p / q) / 2 : ℝ) : ℂ)) = ((p / q : ℝ) : ℂ) := by
    rw [← Complex.ofReal_ofNat, ← Complex.ofReal_mul, mul_div_cancel₀ _ (two_ne_zero' ℝ), ← Complex.ofReal_exp,
      Real.exp_log (div_pos hp hq)]
  rw [e] at h
  have h2 : reading ((p / q : ℝ) : ℂ) = ((reading (p / q : ℝ) : ℝ) : ℂ) := by simp [reading]
  rw [h2] at h
  rw [← reading_ratio hq.ne']
  exact Complex.ofReal_injective h

/-- **Evidence adds by the Universal Hyperbolic Law.** Start from an even toss. One piece of evidence would lift the
chance to `p`, another, separate one to `q`. Together they lift it to `p q / (p q + (1 - p) (1 - q))`. Measure each by its lean, `2 p - 1`, which is 0
for a toss and 1 for certainty. Then the leans add exactly as speeds add in Einstein's theory, and certainty has the place
of the speed of light. -/
theorem evidence_adds {p q : ℝ} (hp : 0 < p) (hp1 : p < 1) (hq : 0 < q) (hq1 : q < 1) :
    2 * (p * q / (p * q + (1 - p) * (1 - q))) - 1 = put 1 (2 * p - 1) (2 * q - 1) := by
  have h1 : 0 < p * q + (1 - p) * (1 - q) :=
    add_pos (mul_pos hp hq) (mul_pos (by linarith) (by linarith))
  have h2 : 1 + 1 * (2 * p - 1) * (2 * q - 1) = 2 * (p * q + (1 - p) * (1 - q)) := by ring
  rw [put, h2, eq_div_iff (by positivity)]
  field_simp
  ring

/-- **The map of a record.** How far the record of two numbers `α`, `β` leans to the first is the hyperbolic tangent of
the logarithm of their ratio. On the round surface of all such records the lean is the height. On a sea chart of it, drawn
as Mercator drew the Earth, the logarithm is how far up one is: the pole is certainty, and it is infinitely far up. -/
theorem height_on_the_map {α β : ℂ} (hα : α ≠ 0) (hβ : β ≠ 0) :
    (‖α‖ ^ 2 - ‖β‖ ^ 2) / (‖α‖ ^ 2 + ‖β‖ ^ 2) = Real.tanh (Real.log (‖α‖ / ‖β‖)) := by
  rw [asymmetry (by positivity) (by positivity), ← div_pow, Real.log_pow]
  congr 1
  push_cast
  ring

/-- **Every step is a compass course.** For every step of a record of two numbers there is one complex number `w`, so that
the number from four shadows is `(2 cosh w) ^ 2`. Its real part is how much evidence a step brings, its other part is how
far a step turns. -/
theorem every_step_has_a_course (g : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det ≠ 0) :
    ∃ w : ℂ, g.trace ^ 2 / g.det = (2 * Complex.cosh w) ^ 2 := by
  obtain ⟨c, hc⟩ := IsAlgClosed.exists_pow_nat_eq g.det (n := 2) two_pos
  have c0 : c ≠ 0 := fun h => hg (by rw [← hc, h]; ring)
  obtain ⟨u, hu⟩ := Complex.cos_surjective (g.trace / (2 * c))
  refine ⟨u * Complex.I, ?_⟩
  rw [Complex.cosh_mul_I, hu, ← hc]
  field_simp

end Reading

/-! ## Nothing, a turn, an arrow: the keystone -/

section Both

variable {V : Type*} [Nonempty V]

/-- **Whatever part of the leftover one looks at, it vanishes exactly if that part has a view from outside.** Go from `x` to
`z` by way of `y`, and set it against going there directly. `φ` is any lawful way of looking at only a part of what is left
over. -/
theorem part_of_the_leftover {G H : Type*} [Group G] [Group H] (φ : G →* H) (link : V → V → G) :
    (∀ x y z, φ (link y z * link x y * (link x z)⁻¹) = 1) ↔
      ∃ view : V → H, ∀ x y, φ (link x y) = view y * (view x)⁻¹ := by
  rw [outside_view_iff fun x y => φ (link x y)]
  refine forall_congr' fun x => forall_congr' fun y => forall_congr' fun z => ?_
  rw [map_mul, map_mul, map_inv, mul_inv_eq_one]

/-- The size of a number that is not zero. -/
noncomputable def size : ℂˣ →* ℝˣ := Units.map (normHom : ℂ →*₀ ℝ).toMonoidHom

/-- A size, taken as a complex number again. -/
noncomputable def plain : ℝˣ →* ℂˣ := Units.map (algebraMap ℝ ℂ).toMonoidHom

/-- The direction of a number that is not zero: the number divided by its size. -/
noncomputable def heading : ℂˣ →* ℂˣ where
  toFun z := z * (plain (size z))⁻¹
  map_one' := by simp
  map_mul' a b := by rw [map_mul, map_mul, mul_inv]; exact mul_mul_mul_comm _ _ _ _

theorem heading_size (z : ℂˣ) : heading z * plain (size z) = z := by simp [heading]

omit [Nonempty V] in
/-- **Nothing is left over exactly if neither an arrow nor a turn is.** Places are linked by numbers other than zero. There is
one view from outside for the numbers exactly if there is one landscape for their sizes and one north for their
directions. -/
theorem nothing_is_no_arrow_and_no_turn (link : V → V → ℂˣ) :
    (∃ view : V → ℂˣ, ∀ x y, link x y = view y * (view x)⁻¹) ↔
      (∃ height : V → ℝˣ, ∀ x y, size (link x y) = height y * (height x)⁻¹) ∧
        ∃ north : V → ℂˣ, ∀ x y, heading (link x y) = north y * (north x)⁻¹ := by
  constructor
  · rintro ⟨view, h⟩
    exact ⟨⟨fun x => size (view x), fun x y => by rw [h, map_mul, map_inv]⟩,
      fun x => heading (view x), fun x y => by rw [h, map_mul, map_inv]⟩
  · rintro ⟨⟨height, h1⟩, north, h2⟩
    refine ⟨fun x => north x * plain (height x), fun x y => ?_⟩
    rw [← heading_size (link x y), h1, h2, map_mul, map_inv, mul_inv]
    exact mul_mul_mul_comm _ _ _ _

/-- **No loop leaves an arrow exactly if every place can choose its unit so that every link is a pure turn.** -/
theorem no_arrow_iff_units (link : V → V → ℂˣ) :
    (∀ x y z, size (link y z * link x y * (link x z)⁻¹) = 1) ↔
      ∃ unit : V → ℝˣ, ∀ x y, size (link x y * plain (unit x) * (plain (unit y))⁻¹) = 1 := by
  have again : ∀ z : ℂˣ, size (plain (size z)) = size z := fun z => by
    ext; simp [size, plain]
  rw [part_of_the_leftover]
  constructor
  · rintro ⟨height, h⟩
    refine ⟨height, fun x y => ?_⟩
    have e := again (link x y)
    rw [h, map_mul, map_inv, map_mul, map_inv] at e
    rw [map_mul, map_mul, map_inv, h, ← e, inv_mul_cancel_right, mul_inv_cancel]
  · rintro ⟨unit, h⟩
    refine ⟨fun x => size (plain (unit x)), fun x y => ?_⟩
    have := h x y
    rw [map_mul, map_mul, map_inv, mul_inv_eq_one] at this
    exact eq_mul_inv_iff_mul_eq.mpr this

/-- **What a loop leaves over is one number.** Go round a loop of `m` links, each a number other than zero, and read what is
left over as difference over sum. The reading is the hyperbolic tangent of one complex number: half the evidence gathered
on the way, and `i` times half the turn. Along the loop, evidence adds and turns add. -/
theorem what_a_loop_leaves {m : ℕ} (z : Fin m → ℂˣ) :
    reading ((∏ i, z i : ℂˣ) : ℂ)
      = Complex.tanh (((∑ i, Real.log (size (z i)) : ℝ) + (∑ i, Complex.arg (z i) : ℝ) * Complex.I) / 2) := by
  have e : ((∑ i, Real.log (size (z i)) : ℝ) + (∑ i, Complex.arg (z i) : ℝ) * Complex.I : ℂ)
      = ∑ i, Complex.log (z i) := by
    rw [Complex.ofReal_sum, Complex.ofReal_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => rfl
  rw [← reading_exp, mul_div_cancel₀ _ (two_ne_zero' ℂ), e, Complex.exp_sum, Units.coe_prod]
  congr 1
  exact Finset.prod_congr rfl fun i _ => (Complex.exp_log (z i).ne_zero).symm

/-- **If no link brings evidence, only a turn is left over**: the number of the law with the minus sign. -/
theorem only_a_turn {m : ℕ} (z : Fin m → ℂˣ) (h : ∀ i, size (z i) = 1) :
    reading ((∏ i, z i : ℂˣ) : ℂ) = (Real.tan ((∑ i, Complex.arg (z i)) / 2) : ℂ) * Complex.I := by
  rw [what_a_loop_leaves]
  have e : ∑ i, Real.log (size (z i)) = 0 := Finset.sum_eq_zero fun i _ => by rw [h]; simp
  rw [e, Complex.ofReal_zero, zero_add, mul_div_right_comm, Complex.tanh_mul_I, Complex.ofReal_tan]
  push_cast
  rfl

/-- **If no link turns, only an arrow is left over**: the number of the law with the plus sign. -/
theorem only_an_arrow {m : ℕ} (z : Fin m → ℂˣ) (h : ∀ i, Complex.arg (z i) = 0) :
    reading ((∏ i, z i : ℂˣ) : ℂ) = (Real.tanh ((∑ i, Real.log (size (z i))) / 2) : ℂ) := by
  rw [what_a_loop_leaves]
  have e : ∑ i, Complex.arg (z i) = 0 := Finset.sum_eq_zero fun i _ => h i
  rw [e, Complex.ofReal_zero, zero_mul, add_zero, Complex.ofReal_tanh]
  push_cast
  rfl

end Both

/-! ## The whole only turns -/

section Whole

/-- **What can be undone only turns.** Let a step of a record of two numbers be undone by its echo. Then the number from
four shadows is the size of the loop value, squared, and it is never above 4. So in a closed whole nothing settles on a
ceiling, and every infinity of a shadow is a turn seen from the side. -/
theorem whole_only_turns (g : Matrix (Fin 2) (Fin 2) ℂ) (h : gᴴ * g = 1) :
    g.trace ^ 2 / g.det = ((‖g.trace‖ ^ 2 : ℝ) : ℂ) ∧ ‖g.trace‖ ^ 2 ≤ 4 := by
  have hu : IsUnit g.det := by
    have := congrArg Matrix.det h
    rw [Matrix.det_mul, Matrix.det_one] at this
    exact IsUnit.of_mul_eq_one_right _ this
  have hd : g.det ≠ 0 := hu.ne_zero
  have e : star g.trace = g.trace / g.det := by
    have h1 : gᴴ = g⁻¹ := (Matrix.inv_eq_left_inv h).symm
    have h2 : g.adjugate.trace = g.trace := by rw [Matrix.adjugate_fin_two]; simp [Matrix.trace_fin_two, add_comm]
    rw [← Matrix.trace_conjTranspose, h1, Matrix.inv_def, Ring.inverse_eq_inv', Matrix.trace_smul, h2, smul_eq_mul,
      div_eq_inv_mul]
  constructor
  · have : g.trace ^ 2 / g.det = g.trace * star g.trace := by rw [e]; ring
    rw [this, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  · have hm : g ∈ Matrix.unitaryGroup (Fin 2) ℂ := Matrix.mem_unitaryGroup_iff'.mpr h
    have b : ‖g.trace‖ ≤ 2 := by
      rw [Matrix.trace_fin_two]
      calc ‖g 0 0 + g 1 1‖ ≤ ‖g 0 0‖ + ‖g 1 1‖ := norm_add_le _ _
        _ ≤ 1 + 1 := add_le_add (entry_norm_bound_of_unitary hm 0 0) (entry_norm_bound_of_unitary hm 1 1)
        _ = 2 := by norm_num
    nlinarith [norm_nonneg g.trace]

variable {V : Type u} {L : Links.{u, v} V}

/-- **Four shadows show the loop value.** In any web of the smallest records, let someone go round the same loop `g` again
and again, where the loop is undone by its echo. Whatever lens the record is seen through, four shadows in a row give
`|W g| ^ 2`, the number from which quantum theory takes its chances. -/
theorem shadows_show_the_loop (Q : RecordWeb L fun _ => 2) {x : V} (g : L.Hom x x) (undone : L.comp (L.echo g) g = L.id x)
    (h : Matrix (Fin 2) (Fin 2) ℂ) (hh : h.det ≠ 0) (ψ : ℕ → Fin 2 → ℂ) (move : ∀ i, ψ (i + 1) = Q.act g *ᵥ ψ i)
    (bottom : ∀ i < 4, (h *ᵥ ψ i) 1 ≠ 0) (moves : shadow (h *ᵥ ψ 1) ≠ shadow (h *ᵥ ψ 0)) :
    four (shadow (h *ᵥ ψ 0)) (shadow (h *ᵥ ψ 1)) (shadow (h *ᵥ ψ 2)) (shadow (h *ᵥ ψ 3))
      = ((‖(Q.act g).trace‖ ^ 2 : ℝ) : ℂ) ∧ ‖(Q.act g).trace‖ ^ 2 ≤ 4 := by
  have hu : (Q.act g)ᴴ * Q.act g = 1 := by rw [← Q.act_echo, ← Q.act_comp, undone, Q.act_id]
  have hd : (Q.act g).det ≠ 0 := fun h0 => by
    have := congrArg Matrix.det hu
    rw [Matrix.det_mul, h0, mul_zero, Matrix.det_one] at this
    exact zero_ne_one this
  obtain ⟨e, b⟩ := whole_only_turns _ hu
  exact ⟨by rw [← e]; exact four_shadows _ h hd hh ψ move bottom moves, b⟩

/-- **The whole has no arrow.** In a web that obeys the rules, a loop and its echo have values of the same size, and one is
the mirror image of the other. Only a turn can tell them apart. So whoever can tell a film from its reverse by how likely it
is does not see the whole. -/
theorem no_arrow_in_the_whole {n : V → ℕ} {W : ∀ x, L.Hom x x → ℂ} (H : WebRules L n W) {x : V} (g : L.Hom x x) :
    W x (L.echo g) = star (W x g) ∧ ‖W x (L.echo g)‖ = ‖W x g‖ := by
  obtain ⟨Q, hQ⟩ := H.quantum
  have e : W x (L.echo g) = star (W x g) := by rw [← hQ, ← hQ, Q.act_echo, Matrix.trace_conjTranspose]
  exact ⟨e, by rw [e, norm_star]⟩

/-- **In the whole, a loop leaves exactly a turn.** Set the value of a loop against the value of its echo and read the
ratio as difference over sum. In a web that obeys the rules the reading has no size, only an angle: it is the number of
the law with the minus sign. -/
theorem whole_leaves_a_turn {n : V → ℕ} {W : ∀ x, L.Hom x x → ℂ} (H : WebRules L n W) {x : V} (g : L.Hom x x)
    (h0 : W x g ≠ 0) :
    reading (W x g / W x (L.echo g)) = (Real.tan (Complex.arg (W x g)) : ℂ) * Complex.I := by
  set z := W x g with hz
  have n0 : (‖z‖ : ℂ) ≠ 0 := by exact_mod_cast (norm_pos_iff.mpr h0).ne'
  have polar : z = ‖z‖ * Complex.exp (Complex.arg z * Complex.I) := (Complex.norm_mul_exp_arg_mul_I z).symm
  have mirror : star z = ‖z‖ * Complex.exp (-(Complex.arg z * Complex.I)) := by
    conv_lhs => rw [polar]
    rw [star_mul', Complex.star_def, Complex.conj_ofReal, ← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I,
      mul_neg]
  rw [(no_arrow_in_the_whole H g).1, ← hz, ← reading_of_turn]
  congr 1
  rw [mirror, div_eq_iff (mul_ne_zero n0 (Complex.exp_ne_zero _)), mul_left_comm, ← Complex.exp_add,
    show 2 * (Complex.arg z * Complex.I) + -(Complex.arg z * Complex.I) = Complex.arg z * Complex.I by ring]
  exact polar

end Whole

/-! ### Two answers leave nothing, three can leave a turn -/

section Questions

/-- **Between two yes-or-no questions nothing is left over.** Go through four answers, and then through the same answers
backwards. With two answers to each question the two loops have the same value, so the film and its reverse look alike. -/
theorem two_answers_leave_nothing {n : ℕ} {P Q : Fin 2 → Matrix (Fin n) (Fin n) ℂ} (hP : Question P) (hQ : Question Q)
    (i j k l : Fin 2) (h0 : trace (Q l * P k * Q j * P i) ≠ 0) :
    reading (trace (P i * Q j * P k * Q l) / trace (Q l * P k * Q j * P i)) = 0 := by
  rw [two_answers_no_direction hP hQ, div_self h0, reading, sub_self, zero_div]

/-- **With three answers something can be left over**, and in a closed whole it can only be a turn. -/
theorem three_answers_leave_a_turn : ∃ P Q : Fin 3 → Matrix (Fin 3) (Fin 3) ℂ, Question P ∧ Question Q ∧
    trace (P 0 * Q 0 * P 1 * Q 1) / trace (Q 1 * P 1 * Q 0 * P 0) ≠ 1 ∧
      ‖trace (P 0 * Q 0 * P 1 * Q 1)‖ = ‖trace (Q 1 * P 1 * Q 0 * P 0)‖ := by
  obtain ⟨P, Q, hP, hQ, h⟩ := three_answers_direction
  refine ⟨P, Q, hP, hQ, fun e => ?_, ?_⟩
  · by_cases h0 : trace (Q 1 * P 1 * Q 0 * P 0) = 0
    · rw [h0, div_zero] at e
      exact zero_ne_one e
    · exact h ((div_eq_one_iff_eq h0).mp e)
  · have e : star (trace (P 0 * Q 0 * P 1 * Q 1)) = trace (Q 1 * P 1 * Q 0 * P 0) := by
      rw [← Matrix.trace_conjTranspose]
      simp only [Matrix.conjTranspose_mul, hP.echo, hQ.echo, Matrix.mul_assoc]
    rw [← e, norm_star]

end Questions

/-! ## A part has an arrow -/

section Part

variable {n : ℕ}

/-- **For a part it matters where a loop is entered, and the difference is one fixed twist.** What a part has of the whole
is a table `ρ`. The rule that no loop has a starting point holds for the part if each thing carried round is twisted by
`ρ`. -/
theorem part_twist (ρ a b : Matrix (Fin n) (Fin n) ℂ) (h : ρ.det ≠ 0) :
    trace (ρ * (a * b)) = trace (ρ * (b * (ρ * a * ρ⁻¹))) := by
  have hu : IsUnit ρ.det := isUnit_iff_ne_zero.mpr h
  have e : ρ * (b * (ρ * a * ρ⁻¹)) = (ρ * (b * (ρ * a))) * ρ⁻¹ := by simp only [Matrix.mul_assoc]
  rw [e, Matrix.trace_mul_comm _ ρ⁻¹, Matrix.nonsing_inv_mul_cancel_left _ _ hu, Matrix.trace_mul_comm b, Matrix.mul_assoc]

/-- **The first rule holds for a part only if the part is completely unsure.** -/
theorem no_start_iff_unsure (ρ : Matrix (Fin n) (Fin n) ℂ) :
    (∀ a b, trace (ρ * (a * b)) = trace (ρ * (b * a))) ↔ ∃ c : ℂ, ρ = c • 1 := by
  constructor
  · intro h
    have comm : ∀ b, ρ * b = b * ρ := fun b => by
      refine Matrix.ext fun i j => ?_
      have := h (Matrix.single j i 1) b
      rw [← Matrix.mul_assoc, Matrix.trace_mul_comm, ← Matrix.mul_assoc, ← Matrix.mul_assoc, Matrix.trace_mul_comm (ρ * b)]
        at this
      have e1 : trace (b * ρ * Matrix.single j i 1) = (b * ρ) i j := by simp [Matrix.trace_mul_single]
      have e2 : trace (Matrix.single j i 1 * (ρ * b)) = (ρ * b) i j := by simp [Matrix.trace_single_mul]
      rw [← e2, ← this, e1]
    obtain ⟨c, hc⟩ := Matrix.mem_range_scalar_of_commute_single (M := ρ) fun i j _ => (comm _).symm
    exact ⟨c, by rw [← hc]; ext i j; simp [Matrix.scalar_apply, Matrix.diagonal_apply, Matrix.one_apply]⟩
  · rintro ⟨c, rfl⟩ a b
    simp only [Matrix.smul_mul, Matrix.one_mul, Matrix.trace_smul]
    rw [Matrix.trace_mul_comm]

/-- **And it matters by exactly the odds.** A part has the chance `p i` of being at `i`. Go from `i` to `j` and back, and
compare with going from `j` to `i` and back. Difference over sum is the hyperbolic tangent of half the evidence for `i`
against `j`. This is how warm things are told from cold ones: for energies it is the law that ties what a warm body does by
itself to how it answers a push. -/
theorem twist_is_evidence (p : Fin n → ℝ) {i j : Fin n} (hi : 0 < p i) (hj : 0 < p j) :
    let ρ : Matrix (Fin n) (Fin n) ℂ := Matrix.diagonal fun k => (p k : ℂ)
    let here : ℂ := trace (ρ * (Matrix.single i j (1 : ℂ) * Matrix.single j i (1 : ℂ)))
    let there : ℂ := trace (ρ * (Matrix.single j i (1 : ℂ) * Matrix.single i j (1 : ℂ)))
    here = p i ∧ there = p j ∧ (here - there) / (here + there) = (Real.tanh (Real.log (p i / p j) / 2) : ℂ) := by
  intro ρ here there
  have e : ∀ k l : Fin n, trace (ρ * (Matrix.single k l (1 : ℂ) * Matrix.single l k (1 : ℂ))) = p k := fun k l => by
    rw [Matrix.single_mul_single_same, Matrix.trace_mul_single]; simp [ρ]
  refine ⟨e i j, e j i, ?_⟩
  rw [show here = p i from e i j, show there = p j from e j i, ← asymmetry hi hj]
  push_cast
  rfl

end Part

/-! ## Networks that jump by chance -/

section Chance

/-- **In a network of chances, a loop leaves exactly an arrow.** Go round a loop of `m` jumps, and then round it the other
way. Set the chance of the one against the chance of the other and read the ratio as difference over sum. The reading has
no angle, only a size: it is the number of the law with the plus sign, and the evidence adds up along the loop, jump by
jump. -/
theorem chances_leave_an_arrow {m : ℕ} (forth back : Fin m → ℝ) (hf : ∀ i, 0 < forth i) (hb : ∀ i, 0 < back i) :
    reading ((∏ i, forth i) / ∏ i, back i) = Real.tanh ((∑ i, Real.log (forth i / back i)) / 2) := by
  have pf : 0 < ∏ i, forth i := Finset.prod_pos fun i _ => hf i
  have pb : 0 < ∏ i, back i := Finset.prod_pos fun i _ => hb i
  rw [reading_ratio pb.ne', asymmetry pf pb, ← Finset.prod_div_distrib,
    Real.log_prod (fun i _ => (div_pos (hf i) (hb i)).ne')]

/-- **No arrow, loop by loop.** In a network that jumps from place to place, with every jump possible, there is a
landscape that all jumps follow both ways alike, exactly if every loop of three is as likely one way round as the
other. -/
theorem balance_iff_every_loop {V : Type*} [Nonempty V] (k : V → V → ℝ) (pos : ∀ x y, 0 < k x y) :
    (∃ w : V → ℝ, (∀ x, 0 < w x) ∧ ∀ x y, w x * k x y = w y * k y x) ↔
      ∀ x y z, k x y * k y z * k z x = k x z * k z y * k y x := by
  have hl : ∀ x y, Real.log (k x y) - Real.log (k y x) = Real.log (k x y / k y x) := fun x y =>
    (Real.log_div (pos x y).ne' (pos y x).ne').symm
  constructor
  · rintro ⟨w, hw, h⟩ x y z
    have h1 := h x y
    have h2 := h y z
    have h3 := h z x
    have hp : w x * w y * w z ≠ 0 := by
      have := hw x; have := hw y; have := hw z; positivity
    refine mul_left_cancel₀ hp ?_
    calc w x * w y * w z * (k x y * k y z * k z x) = (w x * k x y) * (w y * k y z) * (w z * k z x) := by ring
      _ = (w y * k y x) * (w z * k z y) * (w x * k x z) := by rw [h1, h2, h3]
      _ = _ := by ring
  · intro h
    obtain ⟨place, hp⟩ := (closes_iff_scale fun x y => Real.log (k x y) - Real.log (k y x)).mp fun x y z => by
      have := congrArg Real.log (h x y z)
      rw [Real.log_mul (mul_pos (pos _ _) (pos _ _)).ne' (pos _ _).ne', Real.log_mul (pos _ _).ne' (pos _ _).ne',
        Real.log_mul (mul_pos (pos _ _) (pos _ _)).ne' (pos _ _).ne', Real.log_mul (pos _ _).ne' (pos _ _).ne'] at this
      linarith
    refine ⟨fun x => Real.exp (place x), fun x => Real.exp_pos _, fun x y => ?_⟩
    have := hp x y
    have e : Real.log (Real.exp (place x) * k x y) = Real.log (Real.exp (place y) * k y x) := by
      rw [Real.log_mul (Real.exp_pos _).ne' (pos _ _).ne', Real.log_mul (Real.exp_pos _).ne' (pos _ _).ne', Real.log_exp,
        Real.log_exp]
      linarith
    exact Real.log_injOn_pos (Set.mem_Ioi.mpr (mul_pos (Real.exp_pos _) (pos _ _)))
      (Set.mem_Ioi.mpr (mul_pos (Real.exp_pos _) (pos _ _))) e

/-- Counts on a ring of five places. Every step is made once, and the steps of two loops, `0 → 1 → 2 → 0` and `0 → 4 → 3 → 0`,
are made once more. -/
def twoLoops (x y : Fin 5) : ℕ :=
  if (x, y) ∈ [((0 : Fin 5), (1 : Fin 5)), (1, 2), (2, 0), (0, 4), (4, 3), (3, 0)] then 2 else 1

/-- **Steps can hide what loops show.** In these counts as much comes into every place as goes out of it, and every size of
step is made as often up as down. So whoever counts steps finds no direction. Yet a loop is eight times likelier one way
round than the other. -/
theorem steps_hide_what_loops_show :
    (∀ x, ∑ y, twoLoops x y = ∑ y, twoLoops y x) ∧
      (∀ d, ∑ x, twoLoops x (x + d) = ∑ x, twoLoops x (x - d)) ∧
      twoLoops 0 1 * twoLoops 1 2 * twoLoops 2 0 = 8 * (twoLoops 0 2 * twoLoops 2 1 * twoLoops 1 0) := by
  decide

variable {n : ℕ}

/-- A table equals its mirror image exactly if, for every `v`, what one step does in the direction of `v` is bounded by
what two steps do. -/
theorem mirror_iff (M : Matrix (Fin n) (Fin n) ℝ) :
    Mᵀ = M ↔ ∀ v : Fin n → ℝ, (v ⬝ᵥ M *ᵥ v) ^ 2 ≤ (v ⬝ᵥ v) * (v ⬝ᵥ (M * M) *ᵥ v) := by
  have two : ∀ v : Fin n → ℝ, v ⬝ᵥ (M * M) *ᵥ v = (Mᵀ *ᵥ v) ⬝ᵥ (M *ᵥ v) := fun v => by
    rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, Matrix.mulVec_transpose]
  constructor
  · intro h v
    rw [two, h]
    have := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ v (M *ᵥ v)
    simpa [dotProduct, pow_two] using this
  · intro h
    set S := M + Mᵀ with hS
    set A := M - Mᵀ with hA
    have sym : S.IsHermitian := by
      rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial, hS, Matrix.transpose_add,
        Matrix.transpose_transpose, add_comm]
    have flat : ∀ (v : Fin n → ℝ) (s : ℝ), S *ᵥ v = s • v → A *ᵥ v = 0 := fun v s hv => by
      by_cases v0 : v = 0
      · rw [v0, Matrix.mulVec_zero]
      have e1 : (2 : ℝ) • M *ᵥ v = s • v + A *ᵥ v := by
        rw [← hv, ← Matrix.add_mulVec, hS, hA]; rw [← Matrix.smul_mulVec]; congr 1; rw [two_smul]; abel
      have e2 : (2 : ℝ) • Mᵀ *ᵥ v = s • v - A *ᵥ v := by
        rw [← hv, ← Matrix.sub_mulVec, hS, hA]; rw [← Matrix.smul_mulVec]; congr 1; rw [two_smul]; abel
      have none : v ⬝ᵥ A *ᵥ v = 0 := by
        have : v ⬝ᵥ A *ᵥ v = -(v ⬝ᵥ A *ᵥ v) := by
          conv_lhs => rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hA, Matrix.transpose_sub,
            Matrix.transpose_transpose, dotProduct_comm]
          rw [← dotProduct_neg, ← Matrix.neg_mulVec, hA, neg_sub]
        linarith
      have h1 : 2 * (v ⬝ᵥ M *ᵥ v) = s * (v ⬝ᵥ v) := by
        have := congrArg (fun u => v ⬝ᵥ u) e1
        simpa [dotProduct_smul, dotProduct_add, none] using this
      have h2 : 4 * (v ⬝ᵥ (M * M) *ᵥ v) = s ^ 2 * (v ⬝ᵥ v) - (A *ᵥ v) ⬝ᵥ (A *ᵥ v) := by
        have : ((2 : ℝ) • Mᵀ *ᵥ v) ⬝ᵥ ((2 : ℝ) • M *ᵥ v) = (s • v - A *ᵥ v) ⬝ᵥ (s • v + A *ᵥ v) := by rw [e1, e2]
        rw [smul_dotProduct, dotProduct_smul, ← two] at this
        simp only [smul_eq_mul, sub_dotProduct, dotProduct_add, smul_dotProduct, dotProduct_smul, none,
          dotProduct_comm (A *ᵥ v) v] at this
        linarith
      have pos : 0 < v ⬝ᵥ v := by
        have h0 : 0 ≤ v ⬝ᵥ v := Finset.sum_nonneg fun i _ => mul_self_nonneg _
        exact lt_of_le_of_ne h0 fun hz => v0 (dotProduct_self_eq_zero.mp hz.symm)
      have h3 := h v
      have h4 : (v ⬝ᵥ v) * ((A *ᵥ v) ⬝ᵥ (A *ᵥ v)) ≤ 0 := by
        have k1 : 4 * (v ⬝ᵥ M *ᵥ v) ^ 2 = s ^ 2 * (v ⬝ᵥ v) ^ 2 := by
          linear_combination (2 * (v ⬝ᵥ M *ᵥ v) + s * (v ⬝ᵥ v)) * h1
        have k2 : 4 * ((v ⬝ᵥ v) * (v ⬝ᵥ (M * M) *ᵥ v))
            = s ^ 2 * (v ⬝ᵥ v) ^ 2 - (v ⬝ᵥ v) * ((A *ᵥ v) ⬝ᵥ (A *ᵥ v)) := by
          linear_combination (v ⬝ᵥ v) * h2
        linarith
      have h5 : 0 ≤ (A *ᵥ v) ⬝ᵥ (A *ᵥ v) := Finset.sum_nonneg fun i _ => mul_self_nonneg _
      exact dotProduct_self_eq_zero.mp (le_antisymm (by nlinarith) h5)
    have zero : A = 0 := by
      have h0 : Matrix.toEuclideanLin A = 0 := sym.eigenvectorBasis.toBasis.ext fun i => by
        have := flat _ _ (sym.mulVec_eigenvectorBasis i)
        rw [OrthonormalBasis.coe_toBasis, Matrix.toLpLin_apply, this]; rfl
      exact (Matrix.toEuclideanLin (𝕜 := ℝ) (m := Fin n) (n := Fin n)).map_eq_zero_iff.mp h0
    exact (sub_eq_zero.mp zero).symm

/-- How alike something is to itself after `t` steps. `w` says how often each place is visited, `K` how it jumps, and `f`
is any number that can be read off a place. -/
def alike (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (f : Fin n → ℝ) (t : ℕ) : ℝ :=
  ∑ x, w x * f x * ((K ^ t) *ᵥ f) x

/-- **Three readings tell whether there is an arrow.** A network that jumps by chance has no arrow exactly if, for every
number that can be read from it, the likeness after one step, squared, is at most the likeness after no step times the
likeness after two. If there is an arrow, some reading shows it. The gain of the instrument drops out. -/
theorem balance_iff_three_readings (w : Fin n → ℝ) (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ) :
    (∀ x y, w x * K x y = w y * K y x) ↔
      ∀ f : Fin n → ℝ, alike w K f 1 ^ 2 ≤ alike w K f 0 * alike w K f 2 := by
  let r : Fin n → ℝ := fun x => √(w x)
  have rr : ∀ x, r x * r x = w x := fun x => Real.mul_self_sqrt (hw x).le
  have r0 : ∀ x, r x ≠ 0 := fun x => (Real.sqrt_pos.mpr (hw x)).ne'
  let M : Matrix (Fin n) (Fin n) ℝ := Matrix.of fun x y => r x * K x y / r y
  have step : ∀ f : Fin n → ℝ, M *ᵥ (fun x => r x * f x) = fun x => r x * (K *ᵥ f) x := fun f => by
    funext x
    simp only [M, Matrix.mulVec, dotProduct, Matrix.of_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun y _ => by field_simp [r0 y]
  have a0 : ∀ f, alike w K f 0 = (fun x => r x * f x) ⬝ᵥ fun x => r x * f x := fun f => by
    simp only [alike, pow_zero, Matrix.one_mulVec, dotProduct]
    exact Finset.sum_congr rfl fun x _ => by rw [← rr]; ring
  have a1 : ∀ f, alike w K f 1 = (fun x => r x * f x) ⬝ᵥ M *ᵥ fun x => r x * f x := fun f => by
    rw [step]
    simp only [alike, pow_one, dotProduct]
    exact Finset.sum_congr rfl fun x _ => by rw [← rr]; ring
  have a2 : ∀ f, alike w K f 2 = (fun x => r x * f x) ⬝ᵥ (M * M) *ᵥ fun x => r x * f x := fun f => by
    rw [← Matrix.mulVec_mulVec, step, step, Matrix.mulVec_mulVec]
    simp only [alike, pow_two, dotProduct]
    exact Finset.sum_congr rfl fun x _ => by rw [← rr]; ring
  have sym : (∀ x y, w x * K x y = w y * K y x) ↔ Mᵀ = M := by
    constructor
    · intro h
      ext x y
      simp only [M, Matrix.transpose_apply, Matrix.of_apply]
      rw [div_eq_div_iff (r0 x) (r0 y)]
      have := h x y
      rw [← rr, ← rr] at this
      linear_combination -this
    · intro h x y
      have := congrFun (congrFun h x) y
      simp only [M, Matrix.transpose_apply, Matrix.of_apply] at this
      rw [div_eq_div_iff (r0 x) (r0 y)] at this
      rw [← rr, ← rr]
      linear_combination -this
  rw [sym, mirror_iff]
  constructor
  · intro h f
    rw [a0, a1, a2]; exact h _
  · intro h v
    have e : v = fun x => r x * (v x / r x) := by funext x; rw [mul_div_cancel₀ _ (r0 x)]
    have := h fun x => v x / r x
    rw [a0, a1, a2, ← e] at this
    exact this

/-- **Every loop and three readings say the same.** A network jumps by chance, every jump is possible, and `w` says how often
each place is visited in the long run. No loop of three has a favourite way round exactly if, for every number that can be
read from the network, the likeness after one step, squared, is at most the likeness after none times the likeness after
two. So an arrow that hides in loops can be found by someone who never sees the places. -/
theorem loops_iff_readings [NeZero n] (w : Fin n → ℝ) (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ)
    (pos : ∀ x y, 0 < K x y) (chance : ∀ x, ∑ y, K x y = 1) (rest : ∀ y, ∑ x, w x * K x y = w y) :
    (∀ x y z, K x y * K y z * K z x = K x z * K z y * K y x) ↔
      ∀ f : Fin n → ℝ, alike w K f 1 ^ 2 ≤ alike w K f 0 * alike w K f 2 := by
  have : Nonempty (Fin n) := ⟨0⟩
  rw [← balance_iff_three_readings w hw, ← balance_iff_every_loop K pos]
  constructor
  · rintro ⟨v, hv, h⟩
    have restv : ∀ y, ∑ x, v x * K x y = v y := fun y => by
      rw [Finset.sum_congr rfl fun x _ => h x y, ← Finset.mul_sum, chance, mul_one]
    obtain ⟨o, ho⟩ := Finite.exists_min fun x => w x / v x
    set c := w o / v o with hc
    have le : ∀ x, 0 ≤ w x - c * v x := fun x => by
      have := ho x
      rw [le_div_iff₀ (hv x)] at this
      linarith
    have zero : ∑ x, (w x - c * v x) * K x o = 0 := by
      have e : ∑ x, (w x - c * v x) * K x o = ∑ x, w x * K x o - c * ∑ x, v x * K x o := by
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun x _ => by ring
      rw [e, rest, restv, hc, div_mul_cancel₀ _ (hv o).ne', sub_self]
    have all : ∀ x, w x = c * v x := fun x => by
      have h1 := (Finset.sum_eq_zero_iff_of_nonneg fun x _ => mul_nonneg (le x) (pos x o).le).mp zero x (Finset.mem_univ x)
      have h2 := (mul_eq_zero.mp h1).resolve_right (pos x o).ne'
      linarith
    intro x y
    rw [all x, all y, mul_assoc, h x y, mul_assoc]
  · intro h
    exact ⟨w, hw, h⟩

/-- **Without an arrow, nothing turns.** Every rate of a network in balance is a plain number, without a turn. -/
theorem balance_never_turns (w : Fin n → ℝ) (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ)
    (balance : ∀ x y, w x * K x y = w y * K y x) {l : ℂ} {v : Fin n → ℂ} (hv : v ≠ 0)
    (h : K.map Complex.ofReal *ᵥ v = l • v) : l.im = 0 := by
  set N : ℝ := ∑ x, w x * ‖v x‖ ^ 2 with hN
  set Z : ℂ := ∑ x, ∑ y, ((w x * K x y : ℝ) : ℂ) * (star (v x) * v y) with hZ
  have e : l * N = Z := by
    rw [hN, hZ, Complex.ofReal_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun x _ => ?_
    have hx := congrFun h x
    simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, Pi.smul_apply, smul_eq_mul] at hx
    have n2 : ((‖v x‖ ^ 2 : ℝ) : ℂ) = star (v x) * v x := by
      rw [Complex.star_def, ← Complex.normSq_eq_conj_mul_self, Complex.normSq_eq_norm_sq]
    calc l * ((w x * ‖v x‖ ^ 2 : ℝ) : ℂ) = (w x : ℂ) * star (v x) * (l * v x) := by
          rw [Complex.ofReal_mul, n2]; ring
      _ = _ := by
          rw [← hx, Finset.mul_sum]
          exact Finset.sum_congr rfl fun y _ => by push_cast; ring
  have real : star Z = Z := by
    rw [hZ, star_sum]
    simp only [star_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
    rw [star_mul', star_mul', star_star, Complex.star_def, Complex.conj_ofReal, balance y x]
    ring
  have pos : 0 < N := by
    obtain ⟨x, hx⟩ := Function.ne_iff.mp hv
    refine Finset.sum_pos' (fun x _ => mul_nonneg (hw x).le (sq_nonneg _)) ⟨x, Finset.mem_univ _, ?_⟩
    exact mul_pos (hw x) (pow_pos (norm_pos_iff.mpr hx) 2)
  have im : (l * N).im = 0 := by
    rw [e]
    exact Complex.conj_eq_iff_im.mp real
  rw [Complex.im_mul_ofReal] at im
  exact (mul_eq_zero.mp im).resolve_right pos.ne'

/-- **A clock has to pay, and the bill is the Universal Hyperbolic Law.** A hand goes round a ring by chance, forward with
rate `f` and back with rate `b`. Its slowest swing turns at the rate `l.im` while it fades at the rate `-l.re`. Turning
times the tangent of half the angle of a step, which is the law with the minus sign, is fading times the hyperbolic tangent
of half the evidence of a step, which is the law with the plus sign. With `f = b` it does not turn at all. -/
theorem clock_pays {f b : ℝ} (hf : 0 < f) (hb : 0 < b) {φ : ℝ} (hφ : Real.cos (φ / 2) ≠ 0) :
    let l : ℂ := f * (Complex.exp (φ * Complex.I) - 1) + b * (Complex.exp (-φ * Complex.I) - 1)
    l.im * Real.tan (φ / 2) = -l.re * Real.tanh (Real.log (f / b) / 2) := by
  intro l
  have e1 : Complex.exp (φ * Complex.I) = (Real.cos φ : ℂ) + Real.sin φ * Complex.I := by
    rw [Complex.exp_mul_I, Complex.ofReal_cos, Complex.ofReal_sin]
  have e2 : Complex.exp (-φ * Complex.I) = (Real.cos φ : ℂ) - Real.sin φ * Complex.I := by
    rw [Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg, Complex.ofReal_cos, Complex.ofReal_sin]; ring
  have im : l.im = (f - b) * Real.sin φ := by
    simp only [l, e1, e2]; simp [-Complex.ofReal_cos, -Complex.ofReal_sin]; ring
  have re : l.re = -((f + b) * (1 - Real.cos φ)) := by
    simp only [l, e1, e2]; simp [-Complex.ofReal_cos, -Complex.ofReal_sin]; ring
  have half : Real.sin φ * Real.tan (φ / 2) = 1 - Real.cos φ := by
    have hs : Real.sin φ = 2 * Real.sin (φ / 2) * Real.cos (φ / 2) := by rw [← Real.sin_two_mul]; congr 1; ring
    have hc : Real.cos φ = 1 - 2 * Real.sin (φ / 2) ^ 2 := by
      have := Real.cos_two_mul (φ / 2)
      rw [show 2 * (φ / 2) = φ by ring] at this
      rw [this]; linarith [Real.sin_sq_add_cos_sq (φ / 2)]
    rw [Real.tan_eq_sin_div_cos, hs, hc]; field_simp; ring
  have fb : (f + b) ≠ 0 := by positivity
  rw [im, re, ← asymmetry hf hb, mul_assoc, half]
  field_simp

end Chance

/-! ## An edge seen from both sides -/

section Edge

open Filter

/-- **Two pi.** Take the one law with the plus sign: the number nears its ceiling at the rate `2 c`. Now turn time by a
quarter: the number runs off and comes back, again and again, once every `π / c`. The rate times the return time is `2 π`,
whatever `c` is. Daniel Murray's `RescueWindow.lean` proves the same product, as a limit, for the commonest kind of tipping
point. The same `2 π` ties how hot an edge looks to how fast one falls behind it. -/
theorem edge_two_pi {c : ℝ} (hc : 0 < c) :
    Tendsto (fun t => (1 - Real.tanh (c * t)) * Real.exp (2 * c * t)) atTop (nhds 2) ∧
      Function.Periodic (fun t => Real.tan (c * t)) (Real.pi / c) ∧ 2 * c * (Real.pi / c) = 2 * Real.pi := by
  refine ⟨?_, fun t => ?_, by field_simp⟩
  · have e : (fun t => (1 - Real.tanh (c * t)) * Real.exp (2 * c * t)) = fun t => 2 / (1 + Real.exp (-(2 * c * t))) := by
      funext t
      have h1 : Real.exp (2 * c * t) = Real.exp (c * t) * Real.exp (c * t) := by rw [← Real.exp_add]; congr 1; ring
      have h2 : 0 < Real.exp (c * t) := Real.exp_pos _
      rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq, Real.exp_neg, Real.exp_neg, h1]
      field_simp
      ring
    rw [e]
    have h0 : Tendsto (fun t => Real.exp (-(2 * c * t))) atTop (nhds 0) :=
      Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop (by positivity))
    have : Tendsto (fun t => 2 / (1 + Real.exp (-(2 * c * t)))) atTop (nhds (2 / (1 + 0))) :=
      Filter.Tendsto.div tendsto_const_nhds (tendsto_const_nhds.add h0) (by norm_num)
    simpa only [add_zero, div_one] using this
  · have : c * (t + Real.pi / c) = c * t + Real.pi := by field_simp
    change Real.tan (c * (t + Real.pi / c)) = _
    rw [this, Real.tan_add_pi]

end Edge

end InsideKernel.Reconstruction
