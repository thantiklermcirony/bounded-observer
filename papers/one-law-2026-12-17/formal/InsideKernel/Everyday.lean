/-
# The everyday world, and what moves

Two questions are asked here.

**Why does the view from outside look so natural, if it is only a special case?** Because of what we mostly ask. Whatever has left a mark elsewhere, each in a place of
its own, can be asked in any order (`written_down_is_a_list`). So it behaves as one list of facts. And whatever can be told elsewhere is missing here
(`told_elsewhere_missing_here`). So a thing that leaves marks all the time looks as if it were in one way only (`many_marks_leave_nothing`). And whoever is slow finds
that all clocks go alike (`slow_ones_share_a_clock`).

**What is it to move?** One kind of smallest record tells a step. Ask it what every part is asked: what are its two weights? (`weights_of_a_step`). Then speed is evidence
(`speed_is_evidence`), own time is what is still unsure (`own_time_is_shared`), and light is sure, so it has no time of its own (`light_is_sure`,
`someone_goes_along_iff`). And after one full turn every step is back, but the record has become its own negative (`a_full_turn_leaves_a_sign`).
-/
import InsideKernel.Empty
import InsideKernel.Leftover

open Matrix Filter Topology
open scoped ComplexOrder MatrixOrder

namespace InsideKernel

/-! ## What is written down elsewhere -/

/-- **What is written down elsewhere is one list.** Here `ψ` is what is the case, `fact i` is a question asked here, and `mark i` is a question asked somewhere else that
always agrees with it (`told`). Elsewhere means that asking there disturbs nothing here (`elsewhere`), and each mark has a place of its own (`apart`). Then the facts can be
asked in any order, and as often as one likes. Nothing that comes after can tell in which order they were asked. (Riedel, 2017, shows more.) -/
theorem written_down_is_a_list {M V ι : Type*} [Monoid M] [MulAction M V] {ψ : V} {fact mark : ι → M} (told : ∀ i, fact i • ψ = mark i • ψ)
    (elsewhere : ∀ i j, Commute (mark i) (fact j)) (apart : ∀ i j, Commute (mark i) (mark j)) {l l' : List ι} (h : l.Perm l') :
    (l.map fact).prod • ψ = (l'.map fact).prod • ψ := by
  have past : ∀ (l : List ι) (x : M), (∀ i, Commute (mark i) x) → Commute (l.map mark).prod x := fun l x hx => by
    induction l with
    | nil => simp
    | cons i l ih => simpa using (hx i).mul_left ih
  have read : ∀ l : List ι, (l.map fact).prod • ψ = (l.map mark).prod • ψ := fun l => by
    induction l with
    | nil => simp
    | cons i l ih =>
      rw [List.map_cons, List.prod_cons, List.map_cons, List.prod_cons, mul_smul, ih, ← mul_smul, ← (past l (fact i) fun j => elsewhere j i).eq, mul_smul, told i,
        ← mul_smul, (past l (mark i) fun j => apart j i).eq]
  rw [read l, read l']
  exact congrArg (· • ψ) ((h.map mark).prod_eq' (List.pairwise_map.mpr (List.pairwise_of_forall fun i j => apart i j)))

/-- **Two facts, two places.** What is known in two places does not quarrel: ask the one and then the other, or the other way round, and the same is left. -/
theorem known_in_two_places {M V : Type*} [Monoid M] [MulAction M V] {ψ : V} {a b a' b' : M} (ha : a • ψ = a' • ψ) (hb : b • ψ = b' • ψ) (h1 : Commute a' a)
    (h2 : Commute a' b) (h3 : Commute b' a) (h4 : Commute b' b) (h5 : Commute a' b') : (a * b) • ψ = (b * a) • ψ := by
  simpa using written_down_is_a_list (ψ := ψ) (fact := fun i : Bool => if i then a else b) (mark := fun i : Bool => if i then a' else b')
    (fun i => by cases i <;> simpa) (fun i j => by cases i <;> cases j <;> simpa) (fun i j => by
      cases i <;> cases j
      · simp
      · simpa using h5.symm
      · simpa using h5
      · simp)
    (l := [true, false]) (l' := [false, true]) (List.Perm.swap _ _ _)

/-- **The same, asked by loops.** A part is told by its table `ρ`. That a mark always agrees with its fact can be checked by loops alone: the difference, out and back,
leaves nothing. Then no loop can tell in which order the facts were asked, whatever is done `later`. -/
theorem nobody_can_tell_the_order {n ι : Type*} [Fintype n] [DecidableEq n] {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) {fact mark : ι → Matrix n n ℂ}
    (told : ∀ i, trace (ρ * ((fact i - mark i)ᴴ * (fact i - mark i))) = 0) (elsewhere : ∀ i j, Commute (mark i) (fact j))
    (apart : ∀ i j, Commute (mark i) (mark j)) {l l' : List ι} (h : l.Perm l') (later : Matrix n n ℂ) :
    trace (ρ * ((l.map fact).prodᴴ * later * (l.map fact).prod)) = trace (ρ * ((l'.map fact).prodᴴ * later * (l'.map fact).prod)) := by
  obtain ⟨B, rfl⟩ : ∃ B : Matrix n n ℂ, ρ = Bᴴ * B := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hρ.nonneg
  have agree : ∀ i, fact i • Bᴴ = mark i • Bᴴ := fun i => by
    have e : ((fact i - mark i) * Bᴴ)ᴴ * ((fact i - mark i) * Bᴴ) = B * ((fact i - mark i)ᴴ * (fact i - mark i)) * Bᴴ := by
      rw [conjTranspose_mul, conjTranspose_conjTranspose]
      simp only [Matrix.mul_assoc]
    have z : trace (((fact i - mark i) * Bᴴ)ᴴ * ((fact i - mark i) * Bᴴ)) = 0 := by
      rw [e, Matrix.trace_mul_comm, ← Matrix.mul_assoc]
      exact told i
    have := Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp z
    rwa [Matrix.sub_mul, sub_eq_zero] at this
  have same : (l.map fact).prod * Bᴴ = (l'.map fact).prod * Bᴴ := written_down_is_a_list (ψ := Bᴴ) agree elsewhere apart h
  have turn : ∀ F : Matrix n n ℂ, trace (Bᴴ * B * (Fᴴ * later * F)) = trace ((F * Bᴴ)ᴴ * later * (F * Bᴴ)) := fun F => by
    rw [conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc Bᴴ, Matrix.trace_mul_comm Bᴴ]
    simp only [Matrix.mul_assoc]
  rw [turn, turn, same]

/-- **What can be told elsewhere is missing here.** A thing may be in two ways. The rest ends up as `r` if it is in the one and as `s` if it is in the other. Elsewhere
someone asks one yes-or-no question `E`. How much better than blind their guess is, squared, and how much of *both ways together* can still be seen here, squared, add up to
no more than one. (Greenberger and Yasin, 1988, Jaeger, Shimony and Vaidman, 1995, and Englert, 1996.) -/
theorem told_elsewhere_missing_here {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : H →ₗ[ℂ] H} (self : ∀ u v, inner ℂ (E u) v = inner ℂ u (E v))
    (again : ∀ u, E (E u) = E u) {r s : H} (hr : ‖r‖ = 1) (hs : ‖s‖ = 1) : (‖E r‖ ^ 2 - ‖E s‖ ^ 2) ^ 2 + ‖inner ℂ r s‖ ^ 2 ≤ 1 := by
  have cross : ∀ u v, inner ℂ (E u) (v - E v) = 0 := fun u v => by rw [inner_sub_right, self u v, self u (E v), again, sub_self]
  have cross' : ∀ u v, inner ℂ (u - E u) (E v) = 0 := fun u v => by rw [inner_sub_left, self u (E v), again, sub_self]
  have split : ∀ u, ‖u‖ = 1 → ‖E u‖ ^ 2 + ‖u - E u‖ ^ 2 = 1 := fun u hu => by
    have := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero (𝕜 := ℂ) (E u) (u - E u) (cross u u)
    rw [add_sub_cancel, hu] at this
    nlinarith
  have both : inner ℂ r s = inner ℂ (E r) (E s) + inner ℂ (r - E r) (s - E s) := by
    have : inner ℂ r s = inner ℂ (E r + (r - E r)) (E s + (s - E s)) := by rw [add_sub_cancel, add_sub_cancel]
    rw [this, inner_add_left, inner_add_right, inner_add_right, cross, cross', add_zero, zero_add]
  have bound : ‖inner ℂ r s‖ ≤ ‖E r‖ * ‖E s‖ + ‖r - E r‖ * ‖s - E s‖ := by
    rw [both]
    exact (norm_add_le _ _).trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))
  have h1 := split r hr
  have h2 := split s hs
  set x := ‖E r‖
  set y := ‖E s‖
  set u := ‖r - E r‖
  set w := ‖s - E s‖
  have e1 : (x * y + u * w) ^ 2 + (x * w - u * y) ^ 2 = 1 := by linear_combination (y ^ 2 + w ^ 2) * h1 + h2
  have e2 : x ^ 2 - y ^ 2 = (x * w - u * y) * (x * w + u * y) := by linear_combination (-x ^ 2) * h2 + y ^ 2 * h1
  have e3 : (x * w + u * y) ^ 2 + (x * y - u * w) ^ 2 = 1 := by linear_combination (y ^ 2 + w ^ 2) * h1 + h2
  have b2 : ‖inner ℂ r s‖ ^ 2 ≤ (x * y + u * w) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) bound 2
  have small : (x * w + u * y) ^ 2 ≤ 1 := by nlinarith [sq_nonneg (x * y - u * w)]
  have d2 : (x ^ 2 - y ^ 2) ^ 2 ≤ (x * w - u * y) ^ 2 := by
    rw [e2, mul_pow]
    exact mul_le_of_le_one_right (sq_nonneg _) small
  linarith

/-- **Many weak marks leave nothing.** Each mark leaves a share `g k` of *both ways together*, and none leaves more than `c`, which is less than one. Shares multiply. So with
more and more marks nothing is left, and the thing looks as if it were in one way only. -/
theorem many_marks_leave_nothing {g : ℕ → ℝ} {c : ℝ} (never_less : ∀ k, 0 ≤ g k) (some_mark : ∀ k, g k ≤ c) (hc : c < 1) :
    Tendsto (fun m => ∏ k ∈ Finset.range m, g k) atTop (𝓝 0) := by
  have c0 : 0 ≤ c := (never_less 0).trans (some_mark 0)
  refine squeeze_zero (fun m => Finset.prod_nonneg fun k _ => never_less k) (fun m => ?_) (tendsto_pow_atTop_nhds_zero_of_lt_one c0 hc)
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.prod_range_succ, pow_succ]
    exact mul_le_mul ih (some_mark m) (never_less m) (pow_nonneg c0 m)

/-- **Whoever is slow finds that all clocks go alike.** For each unit of your time, the clock of someone who moves with the speed `v` falls back by no more than `v²`, with
the speed of light as one. -/
theorem slow_ones_share_a_clock {v : ℝ} (hv : |v| ≤ 1) : 1 - √(1 - v ^ 2) ≤ v ^ 2 := by
  have h : v ^ 2 ≤ 1 := by rw [← sq_abs]; exact pow_le_one₀ (abs_nonneg v) hv
  have : 1 - v ^ 2 ≤ √(1 - v ^ 2) := Real.le_sqrt_of_sq_le (by nlinarith [sq_nonneg v])
  linarith

/-! ## What moves -/

/-- The smallest record with time part `t` and direction part `(x, y, z)`. -/
def event (t x y z : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(t + z : ℂ), x - y * Complex.I; x + y * Complex.I, t - z]

/-- Its determinant is the interval of 3+1 dimensional spacetime. -/
theorem det_event (t x y z : ℝ) :
    (event t x y z).det = ((t ^ 2 - x ^ 2 - y ^ 2 - z ^ 2 : ℝ) : ℂ) := by
  simp only [event, det_fin_two_of]
  push_cast
  linear_combination (y : ℂ) ^ 2 * Complex.I_sq

/-- Every change of observer keeps the interval. -/
theorem interval_invariant (g X : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det = 1) :
    (g * X * gᴴ).det = X.det := by
  rw [det_mul, det_mul, det_conjTranspose, hg]; simp

/-- **The two weights of a step.** A step takes `t` and goes as far as `r`. Its table is a smallest record, and its two weights are `t + r` and `t - r`. -/
theorem weights_of_a_step {t x y z r : ℝ} (h : r ^ 2 = x ^ 2 + y ^ 2 + z ^ 2) :
    (event t x y z - ((t + r : ℝ) : ℂ) • 1) * (event t x y z - ((t - r : ℝ) : ℂ) • 1) = 0 ∧
      (event t x y z).det = ((t + r : ℝ) : ℂ) * ((t - r : ℝ) : ℂ) := by
  have hc : (r : ℂ) ^ 2 = x ^ 2 + y ^ 2 + z ^ 2 := by exact_mod_cast h
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [event, Matrix.mul_apply, Fin.sum_univ_two]
    · linear_combination (-1 : ℂ) * hc - (y : ℂ) ^ 2 * Complex.I_sq
    · ring
    · ring
    · linear_combination (-1 : ℂ) * hc - (y : ℂ) ^ 2 * Complex.I_sq
  · rw [det_event]
    push_cast
    linear_combination hc

/-- **At rest is to be equally unsure of every direction.** Exactly then the table of the step weighs all alike, and there is no arrow in it. -/
theorem at_rest_is_unsure (t x y z : ℝ) : (∃ c : ℂ, event t x y z = c • 1) ↔ x = 0 ∧ y = 0 ∧ z = 0 := by
  constructor
  · rintro ⟨c, h⟩
    have a := congrFun (congrFun h 0) 0
    have b := congrFun (congrFun h 1) 1
    have d := congrFun (congrFun h 0) 1
    simp only [event, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul,
      mul_one, Matrix.one_apply_ne (show (0 : Fin 2) ≠ 1 by decide), mul_zero, Matrix.cons_val_fin_one] at a b d
    have hz : (z : ℂ) = 0 := by linear_combination (a - b) / 2
    have hd := congrArg Complex.re d
    have hi := congrArg Complex.im d
    simp at hd hi
    exact ⟨hd, hi, by exact_mod_cast hz⟩
  · rintro ⟨rfl, rfl, rfl⟩
    refine ⟨t, ?_⟩
    ext i j
    fin_cases i <;> fin_cases j <;> simp [event]

/-- **Speed is evidence.** Take the evidence that the two weights of a step give, and read it as difference over sum (`reading`). That is the speed. (This reading is the
Universal Hyperbolic Law. So along one line speeds add by it because evidence adds.) -/
theorem speed_is_evidence {t r : ℝ} (h : |r| < t) :
    Reconstruction.reading ((t + r) / (t - r)) = r / t ∧ Real.tanh (Real.log ((t + r) / (t - r)) / 2) = r / t := by
  have ht : 0 < t := (abs_nonneg r).trans_lt h
  obtain ⟨h1, h2⟩ := abs_lt.mp h
  have a1 : -1 < r / t := by rw [lt_div_iff₀ ht]; linarith
  have a2 : r / t < 1 := by rw [div_lt_one ht]; exact h2
  constructor
  · rw [Reconstruction.reading_ratio (sub_pos.mpr h2).ne', show t + r - (t - r) = 2 * r by ring, show t + r + (t - r) = 2 * t by ring, mul_div_mul_left _ _ two_ne_zero]
  · have e : (1 + r / t) / (1 - r / t) = (t + r) / (t - r) := by
      rw [show 1 + r / t = (t + r) / t by field_simp, show 1 - r / t = (t - r) / t by field_simp, div_div_div_cancel_right₀ ht.ne']
    have := Real.tanh_artanh ⟨a1, a2⟩
    rw [Real.artanh_eq_half_log ⟨a1.le, a2.le⟩, e] at this
    rwa [div_eq_inv_mul, ← one_div]

/-- **One line for two old facts.** Two weights make one. For a thing that moves, `p - q` is its speed and `2√(pq)` its own time for each unit of yours. For a part of a larger
whole, `p - q` says how much is known and `2√(pq)` how much is shared with the rest. Either way the squares add up to one. -/
theorem known_and_shared {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (one : p + q = 1) : (p - q) ^ 2 + (2 * √(p * q)) ^ 2 = 1 := by
  rw [mul_pow, Real.sq_sqrt (mul_nonneg hp hq)]
  linear_combination (p + q + 1) * one

/-- **Moving clocks go slow, because one mean is never more than the other.** The plain mean of the two weights of a step is your time for it. Their other mean, the root of
their product, is its own time. They are the same only at rest. -/
theorem moving_clocks_go_slow {t r : ℝ} (h : |r| ≤ t) : √((t + r) * (t - r)) ≤ ((t + r) + (t - r)) / 2 ∧ (√((t + r) * (t - r)) = t ↔ r = 0) := by
  have ht : 0 ≤ t := (abs_nonneg r).trans h
  refine ⟨?_, fun e => ?_, fun e => ?_⟩
  · rw [show ((t + r) + (t - r)) / 2 = t by ring]
    exact Real.sqrt_le_iff.mpr ⟨ht, by nlinarith [sq_nonneg r]⟩
  · have pos : 0 ≤ (t + r) * (t - r) := by
      obtain ⟨h1, h2⟩ := abs_le.mp h
      exact mul_nonneg (by linarith) (by linarith)
    have := Real.sq_sqrt pos
    rw [e] at this
    have z : r ^ 2 = 0 := by nlinarith
    exact pow_eq_zero_iff two_ne_zero |>.mp z
  · rw [e, add_zero, sub_zero, Real.sqrt_mul_self ht]

/-- **Own time is what is shared with the rest.** Let `ψ` be a whole of two smallest records, and let the step `(t, x, y, z)` be what the one side can tell of it. Then the own time of
the step is the size of `det ψ`. It is the same on both sides, and motion on either side leaves it as it is. (For a whole that counts as one, `2 |det ψ|` is Wootters's measure of
what the two sides share, 1998. That mass fits it in this way is in Chin and Lee, 2014.) -/
theorem own_time_is_shared {ψ : Matrix (Fin 2) (Fin 2) ℂ} {t x y z : ℝ} (h : ψ * ψᴴ = event t x y z) :
    ‖ψ.det‖ ^ 2 = t ^ 2 - x ^ 2 - y ^ 2 - z ^ 2 ∧ (ψᴴ * ψ).det = (event t x y z).det ∧
      ∀ g k : Matrix (Fin 2) (Fin 2) ℂ, g.det = 1 → k.det = 1 → (g * ψ * k).det = ψ.det := by
  refine ⟨?_, ?_, fun g k hg hk => by rw [det_mul, det_mul, hg, hk, one_mul, mul_one]⟩
  · have e := congrArg det h
    rw [det_mul, det_conjTranspose, det_event] at e
    have : ((‖ψ.det‖ ^ 2 : ℝ) : ℂ) = ((t ^ 2 - x ^ 2 - y ^ 2 - z ^ 2 : ℝ) : ℂ) := by
      rw [← e, ← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self, mul_comm]
      rfl
    exact_mod_cast this
  · rw [← h, det_mul, det_mul, mul_comm]

/-- The entries of a table of size two that is never below nothing. -/
theorem table_of_two {X : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosSemidef) :
    ∃ (a d : ℝ) (b : ℂ), 0 ≤ a ∧ 0 ≤ d ∧ ‖b‖ ^ 2 ≤ a * d ∧ X = !![(a : ℂ), b; star b, (d : ℂ)] ∧ X.det = ((a * d - ‖b‖ ^ 2 : ℝ) : ℂ) := by
  have self := hX.isHermitian
  have diag : ∀ i, X i i = ((X i i).re : ℂ) := fun i => (Complex.conj_eq_iff_real.mp (self.apply i i)).elim fun r hr => by rw [hr, Complex.ofReal_re]
  have nonneg : ∀ i, 0 ≤ (X i i).re := fun i => by
    have := hX.diag_nonneg (i := i)
    exact (Complex.le_def.mp this).1
  have off : X 1 0 = star (X 0 1) := (self.apply 1 0).symm
  have form : X = !![((X 0 0).re : ℂ), X 0 1; star (X 0 1), ((X 1 1).re : ℂ)] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [← diag, off]
  have det_eq : X.det = (((X 0 0).re * (X 1 1).re - ‖X 0 1‖ ^ 2 : ℝ) : ℂ) := by
    conv_lhs => rw [form]
    rw [det_fin_two_of, ← Complex.normSq_eq_norm_sq]
    push_cast
    rw [Complex.normSq_eq_conj_mul_self]
    simp only [Complex.star_def]
    ring
  refine ⟨_, _, _, nonneg 0, nonneg 1, ?_, form, det_eq⟩
  have := hX.det_nonneg
  rw [det_eq] at this
  have := (Complex.le_def.mp this).1
  simp only [Complex.zero_re, Complex.ofReal_re] at this
  linarith

/-- **Light is sure.** A step that goes nowhere back in time has no time of its own exactly if its table is one smallest record and nothing besides. Then nothing about it is
unsure. -/
theorem light_is_sure {X : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosSemidef) : X.det = 0 ↔ ∃ v : Fin 2 → ℂ, X = Matrix.vecMulVec v (star v) := by
  constructor
  · intro h
    obtain ⟨a, d, b, ha, hd, _, form, det_eq⟩ := table_of_two hX
    have nothing : a * d = ‖b‖ ^ 2 := by
      rw [h] at det_eq
      have : a * d - ‖b‖ ^ 2 = 0 := by exact_mod_cast det_eq.symm
      linarith
    rcases ha.eq_or_lt with a0 | a0
    · have b0 : b = 0 := by
        rw [← a0, zero_mul] at nothing
        exact norm_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp nothing.symm)
      refine ⟨![0, (√d : ℝ)], ?_⟩
      have dd : ((√d : ℝ) : ℂ) * ((√d : ℝ) : ℂ) = d := by rw [← Complex.ofReal_mul, Real.mul_self_sqrt hd]
      rw [form, b0, ← a0]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [Matrix.vecMulVec_apply, dd]
    · have ra : ((√a : ℝ) : ℂ) * ((√a : ℝ) : ℂ) = a := by rw [← Complex.ofReal_mul, Real.mul_self_sqrt ha]
      have r0 : ((√a : ℝ) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr a0).ne'
      have a1 : (a : ℂ) ≠ 0 := by exact_mod_cast a0.ne'
      refine ⟨![(√a : ℝ), star b / (√a : ℝ)], ?_⟩
      rw [form]
      ext i j
      fin_cases i <;> fin_cases j
      · simp [Matrix.vecMulVec_apply, ra]
      · simp [Matrix.vecMulVec_apply, mul_div_cancel₀ _ r0]
      · simp [Matrix.vecMulVec_apply, div_mul_cancel₀ _ r0]
      · simp only [Matrix.vecMulVec_apply, Fin.mk_one, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_one, Matrix.cons_val_fin_one, Pi.star_apply, star_div₀,
          Complex.star_def, Complex.conj_ofReal]
        have sq : (starRingEnd ℂ) b * b = ((‖b‖ ^ 2 : ℝ) : ℂ) := by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self]
        rw [div_mul_div_comm, ra, eq_div_iff a1, Complex.conj_conj, sq, ← nothing]
        push_cast
        ring
  · rintro ⟨v, rfl⟩
    rw [det_fin_two]
    simp only [Matrix.vecMulVec_apply, Pi.star_apply]
    ring

/-- **One can go along with a thing exactly if it has time of its own.** Going along means: for someone who moves in the right way, the step is at rest. So nobody goes along with
light. For a table of costs, what is left is what the thing costs whoever goes along. Books call it the mass. -/
theorem someone_goes_along_iff {X : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosSemidef) :
    (∃ (g : Matrix (Fin 2) (Fin 2) ℂ) (m : ℝ), g.det = 1 ∧ 0 < m ∧ g * X * gᴴ = (m : ℂ) • 1) ↔ X.det ≠ 0 := by
  constructor
  · rintro ⟨g, m, hg, hm, e⟩ h
    have := interval_invariant g X hg
    rw [e, h, det_smul, det_one, mul_one, Fintype.card_fin] at this
    exact hm.ne' (by exact_mod_cast pow_eq_zero_iff two_ne_zero |>.mp this)
  · intro h
    obtain ⟨a, d, b, ha, hd, le, form, det_eq⟩ := table_of_two hX
    have pos : 0 < a * d - ‖b‖ ^ 2 := lt_of_le_of_ne (by linarith) fun z => h (by rw [det_eq, ← z]; simp)
    have a0 : 0 < a := lt_of_le_of_ne ha fun z => by rw [← z] at pos; nlinarith [sq_nonneg ‖b‖]
    set m := √(a * d - ‖b‖ ^ 2) with hm
    have m0 : 0 < m := Real.sqrt_pos.mpr pos
    have mm : m * m = a * d - ‖b‖ ^ 2 := Real.mul_self_sqrt pos.le
    set α := √(m / a) with hα
    set γ := √(a / m) with hγ
    have αα : α * α = m / a := Real.mul_self_sqrt (by positivity)
    have γγ : γ * γ = a / m := Real.mul_self_sqrt (by positivity)
    have αγ : α * γ = 1 := by
      rw [hα, hγ, ← Real.sqrt_mul (by positivity), div_mul_div_comm, mul_comm m a, div_self (by positivity), Real.sqrt_one]
    have sq : star b * b = ((‖b‖ ^ 2 : ℝ) : ℂ) := by rw [← Complex.normSq_eq_norm_sq, Complex.star_def, Complex.normSq_eq_conj_mul_self]
    have a1 : (a : ℂ) ≠ 0 := by exact_mod_cast a0.ne'
    have m1 : (m : ℂ) ≠ 0 := by exact_mod_cast m0.ne'
    have αα' : (α : ℂ) * α = m / a := by exact_mod_cast αα
    have γγ' : (γ : ℂ) * γ = a / m := by exact_mod_cast γγ
    have mm' : (m : ℂ) * m = a * d - ((‖b‖ ^ 2 : ℝ) : ℂ) := by exact_mod_cast mm
    refine ⟨!![(α : ℂ), 0; -(γ : ℂ) * (star b / a), (γ : ℂ)], m, ?_, m0, ?_⟩
    · rw [det_fin_two_of, zero_mul, sub_zero]
      exact_mod_cast αγ
    · rw [form]
      ext i j
      fin_cases i <;> fin_cases j
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
        rw [mul_right_comm, αα', div_mul_cancel₀ _ a1]
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
        field_simp
        ring
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
        left
        field_simp
        ring
      · have sq' : (starRingEnd ℂ) b * b = ((‖b‖ ^ 2 : ℝ) : ℂ) := sq
        simp [Matrix.mul_apply, Fin.sum_univ_two]
        have : (γ : ℂ) * γ * (a * d - (starRingEnd ℂ) b * b) = m * a := by
          rw [γγ', sq', ← mm']
          field_simp
        field_simp
        push_cast at sq' ⊢
        linear_combination this

/-- **The straight way takes longest.** Two steps, one after the other, have together at most as much time of their own as the one step that goes straight from where they began to
where they ended. So of two twins the one who stayed is the older. -/
theorem the_straight_way_takes_longest {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosSemidef) (hY : Y.PosSemidef) :
    √X.det.re + √Y.det.re ≤ √(X + Y).det.re := by
  obtain ⟨a, d, b, ha, hd, le, form, det_eq⟩ := table_of_two hX
  obtain ⟨a', d', b', ha', hd', le', form', det_eq'⟩ := table_of_two hY
  set p := √(a * d - ‖b‖ ^ 2) with hp
  set q := √(a' * d' - ‖b'‖ ^ 2) with hq
  have pp : p ^ 2 = a * d - ‖b‖ ^ 2 := Real.sq_sqrt (by linarith)
  have qq : q ^ 2 = a' * d' - ‖b'‖ ^ 2 := Real.sq_sqrt (by linarith)
  have p0 : 0 ≤ p := Real.sqrt_nonneg _
  have q0 : 0 ≤ q := Real.sqrt_nonneg _
  have sum : (X + Y).det.re = (a + a') * (d + d') - ‖b + b'‖ ^ 2 := by
    have e : X + Y = !![((a + a' : ℝ) : ℂ), b + b'; star (b + b'), ((d + d' : ℝ) : ℂ)] := by
      rw [form, form']
      ext i j
      fin_cases i <;> fin_cases j <;> simp
    rw [e, det_fin_two_of, ← Complex.ofReal_mul, Complex.star_def, Complex.mul_conj, ← Complex.ofReal_sub, Complex.ofReal_re, Complex.normSq_eq_norm_sq]
  have tri : ‖b + b'‖ ^ 2 ≤ (‖b‖ + ‖b'‖) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) (norm_add_le _ _) 2
  have key : 2 * (‖b‖ * ‖b'‖ + p * q) ≤ a * d' + a' * d := by
    have l : 0 ≤ a * d' + a' * d := by positivity
    refine abs_le_of_sq_le_sq' ?_ l |>.2
    have one : (‖b‖ * ‖b'‖ + p * q) ^ 2 ≤ (a * d) * (a' * d') := by
      have e1 : a * d = p ^ 2 + ‖b‖ ^ 2 := by linarith
      have e2 : a' * d' = q ^ 2 + ‖b'‖ ^ 2 := by linarith
      rw [e1, e2]
      nlinarith [sq_nonneg (‖b‖ * q - ‖b'‖ * p)]
    nlinarith [sq_nonneg (a * d' - a' * d)]
  rw [det_eq, det_eq', Complex.ofReal_re, Complex.ofReal_re, sum]
  refine Real.le_sqrt_of_sq_le ?_
  nlinarith

/-- The turn by the angle `θ` about one direction, as the smallest record feels it. -/
noncomputable def turned (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![Complex.exp (θ / 2 * Complex.I), 0; 0, Complex.exp (-(θ / 2 * Complex.I))]

/-- **A full turn leaves a sign.** Turn the smallest record by the angle `θ`, and the steps that it tells turn by `θ` too. Once round, and every step is back. But the record
itself has come back as its negative, and only after two rounds is it what it was. -/
theorem a_full_turn_leaves_a_sign (t x y z : ℝ) :
    (∀ θ, turned θ * event t x y z * (turned θ)ᴴ = event t (x * Real.cos θ + y * Real.sin θ) (y * Real.cos θ - x * Real.sin θ) z) ∧
      turned (2 * Real.pi) = -1 ∧ (∀ X, turned (2 * Real.pi) * X * (turned (2 * Real.pi))ᴴ = X) ∧ turned (4 * Real.pi) = 1 := by
  have once : turned (2 * Real.pi) = -1 := by
    have a : ((2 * Real.pi : ℝ) : ℂ) / 2 * Complex.I = Real.pi * Complex.I := by push_cast; ring
    ext i j
    fin_cases i <;> fin_cases j <;> simp [turned, Complex.exp_neg, mul_div_cancel_left₀]
  refine ⟨fun θ => ?_, once, fun X => by rw [once]; simp, ?_⟩
  · have ee : Complex.exp (θ / 2 * Complex.I) * Complex.exp (θ / 2 * Complex.I) = Real.cos θ + Real.sin θ * Complex.I := by
      rw [← Complex.exp_add, ← add_mul, add_halves, Complex.exp_mul_I, Complex.ofReal_cos, Complex.ofReal_sin]
    have ff : Complex.exp (-(θ / 2 * Complex.I)) * Complex.exp (-(θ / 2 * Complex.I)) = Real.cos θ - Real.sin θ * Complex.I := by
      rw [← Complex.exp_add, ← neg_add, ← add_mul, add_halves, ← neg_mul, Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg, Complex.ofReal_cos,
        Complex.ofReal_sin, neg_mul, sub_eq_add_neg]
    have ef : Complex.exp (θ / 2 * Complex.I) * Complex.exp (-(θ / 2 * Complex.I)) = 1 := by rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
    have c1 : (starRingEnd ℂ) (Complex.exp (θ / 2 * Complex.I)) = Complex.exp (-(θ / 2 * Complex.I)) := by
      rw [← Complex.exp_conj]
      congr 1
      rw [map_mul, Complex.conj_I, map_div₀, Complex.conj_ofReal, map_ofNat]
      ring
    have c2 : (starRingEnd ℂ) (Complex.exp (-(θ / 2 * Complex.I))) = Complex.exp (θ / 2 * Complex.I) := by rw [← c1, Complex.conj_conj]
    set e := Complex.exp (θ / 2 * Complex.I)
    set f := Complex.exp (-(θ / 2 * Complex.I))
    have table : turned θ = !![e, 0; 0, f] := rfl
    have other : (turned θ)ᴴ = !![f, 0; 0, e] := by
      rw [table]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [c1, c2]
    rw [other, table]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [event, Matrix.mul_apply, Fin.sum_univ_two]
    · linear_combination (t + z : ℂ) * ef
    · rw [← Complex.ofReal_cos, ← Complex.ofReal_sin]
      linear_combination (x - y * Complex.I : ℂ) * ee - (y : ℂ) * Real.sin θ * Complex.I_sq
    · rw [← Complex.ofReal_cos, ← Complex.ofReal_sin]
      linear_combination (x + y * Complex.I : ℂ) * ff - (y : ℂ) * Real.sin θ * Complex.I_sq
    · linear_combination (t - z : ℂ) * ef
  · have b : ((4 * Real.pi : ℝ) : ℂ) / 2 * Complex.I = 2 * Real.pi * Complex.I := by push_cast; ring
    ext i j
    fin_cases i <;> fin_cases j <;> simp only [turned, b] <;> simp [Complex.exp_neg, Complex.exp_two_pi_mul_I]

end InsideKernel
