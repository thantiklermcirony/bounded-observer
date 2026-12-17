import InsideKernel
/-!
# The arrow in one question

The shape of the library, left to settle, put two theorems side by side that no proof joined: `mirror_iff` and `notes_tell_both_ways_iff_every_loop`.
Joined, they say: whether time has a direction shows in one question, asked now, after one step and after two.
-/
namespace InsideKernel.Arrow
open Reconstruction Matrix Finset
variable {n : ℕ}

/-- How much the answer `f` now goes with the same answer `t` steps later. `w` says how often each place is visited, `K` how it jumps. -/
def kept (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (f : Fin n → ℝ) (t : ℕ) : ℝ := ∑ x, ∑ y, w x * f x * (K ^ t) x y * f y

/-- The table of jumps, with the weights shared out evenly between both ends. -/
noncomputable def even (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ := diagonal (fun x => √(w x)) * K * diagonal fun x => (√(w x))⁻¹

theorem even_pow {w : Fin n → ℝ} (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ) (t : ℕ) : even w K ^ t = even w (K ^ t) := by
  have e : (diagonal fun x => (√(w x))⁻¹) * diagonal (fun x => √(w x)) = (1 : Matrix (Fin n) (Fin n) ℝ) := by
    rw [diagonal_mul_diagonal, ← diagonal_one]
    exact congrArg _ (funext fun x => inv_mul_cancel₀ (Real.sqrt_pos.mpr (hw x)).ne')
  have e' : diagonal (fun x => √(w x)) * (diagonal fun x => (√(w x))⁻¹) = (1 : Matrix (Fin n) (Fin n) ℝ) := by
    rw [diagonal_mul_diagonal, ← diagonal_one]
    exact congrArg _ (funext fun x => mul_inv_cancel₀ (Real.sqrt_pos.mpr (hw x)).ne')
  induction t with
  | zero => simp [even, e']
  | succ t ih =>
    rw [pow_succ, ih, even, even, even, pow_succ]
    calc _ = diagonal (fun x => √(w x)) * K ^ t * ((diagonal fun x => (√(w x))⁻¹) * diagonal (fun x => √(w x))) * K * diagonal (fun x => (√(w x))⁻¹) := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [e, Matrix.mul_one]; simp only [Matrix.mul_assoc]

theorem kept_even {w : Fin n → ℝ} (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ) (f : Fin n → ℝ) (t : ℕ) :
    kept w K f t = (fun x => √(w x) * f x) ⬝ᵥ (even w K ^ t) *ᵥ fun x => √(w x) * f x := by
  rw [even_pow hw]
  simp only [kept, dotProduct, mulVec, Finset.mul_sum]
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
  have hx := Real.mul_self_sqrt (hw x).le
  have hy := (Real.sqrt_pos.mpr (hw y)).ne'
  rw [even, mul_diagonal, diagonal_mul]
  calc w x * f x * (K ^ t) x y * f y = (√(w x) * √(w x)) * f x * (K ^ t) x y * ((√(w y))⁻¹ * √(w y)) * f y := by rw [hx, inv_mul_cancel₀ hy, mul_one]
    _ = _ := by ring

theorem even_mirror {w : Fin n → ℝ} (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ) : (even w K)ᵀ = even w K ↔ ∀ x y, w x * K x y = w y * K y x := by
  have key : ∀ x y, (even w K y x = even w K x y ↔ w x * K x y = w y * K y x) := fun x y => by
    have hx := Real.sqrt_pos.mpr (hw x)
    have hy := Real.sqrt_pos.mpr (hw y)
    rw [even, mul_diagonal, diagonal_mul, mul_diagonal, diagonal_mul, ← div_eq_mul_inv, ← div_eq_mul_inv, div_eq_div_iff hx.ne' hy.ne']
    have ex := Real.mul_self_sqrt (hw x).le
    have ey := Real.mul_self_sqrt (hw y).le
    constructor
    · intro h
      calc w x * K x y = √(w x) * K x y * √(w x) := by linear_combination (-(K x y)) * ex
        _ = √(w y) * K y x * √(w y) := h.symm
        _ = w y * K y x := by linear_combination (K y x) * ey
    · intro h
      calc √(w y) * K y x * √(w y) = (√(w y) * √(w y)) * K y x := by ring
        _ = (√(w x) * √(w x)) * K x y := by rw [ex, ey, h]
        _ = _ := by ring
  exact ⟨fun h x y => (key x y).mp (congrFun (congrFun h x) y), fun h => Matrix.ext fun x y => (key x y).mpr (h x y)⟩

/-- **The arrow shows in one question.** Every note tells as much of what comes as of what was, exactly if this holds for every answer `f`: what is kept of it after one step, squared, is no more than what is kept after none times what is kept after two. So if time has a direction, there is one question that shows it,
asked now, after one step and after two. And nobody needs to turn time round to see it.

Its limit: the jumps may depend only on where one is. What swings, as a pendulum does, has a speed too, and that turns round when time does. Such a thing can break the rule and still be in balance. So the rule is for what does not swing: chemistry, cells, choices. -/
theorem the_arrow_shows_in_one_question {w : Fin n → ℝ} (hw : ∀ x, 0 < w x) (K : Matrix (Fin n) (Fin n) ℝ) :
    (∀ (note world : Fin n → Fin n) (t : ℕ) (a b : Fin n), tellsLater w K note world t a b = tellsBefore w K note world t a b) ↔ ∀ f : Fin n → ℝ, kept w K f 1 ^ 2 ≤ kept w K f 0 * kept w K f 2 := by
  rw [← balance_iff_notes_tell_both_ways, ← even_mirror hw, mirror_iff]
  have back : ∀ v : Fin n → ℝ, (fun x => √(w x) * ((√(w x))⁻¹ * v x)) = v := fun v => funext fun x => by
    rw [← mul_assoc, mul_inv_cancel₀ (Real.sqrt_pos.mpr (hw x)).ne', one_mul]
  constructor
  · intro h f
    rw [kept_even hw, kept_even hw, kept_even hw, pow_one, pow_zero, one_mulVec, pow_two (even w K)]
    exact h _
  · intro h v
    have := h fun x => (√(w x))⁻¹ * v x
    rwa [kept_even hw, kept_even hw, kept_even hw, pow_one, pow_zero, one_mulVec, pow_two (even w K), back] at this

/-- **And round a loop.** If every jump is possible: every loop of three is as likely one way round as the other, exactly if there are weights with which no question shows an arrow. -/
theorem no_question_shows_it_iff_every_loop [NeZero n] (K : Matrix (Fin n) (Fin n) ℝ) (pos : ∀ x y, 0 < K x y) :
    (∃ w : Fin n → ℝ, (∀ x, 0 < w x) ∧ ∀ f : Fin n → ℝ, kept w K f 1 ^ 2 ≤ kept w K f 0 * kept w K f 2) ↔ ∀ x y z, K x y * K y z * K z x = K x z * K z y * K y x := by
  rw [← notes_tell_both_ways_iff_every_loop K pos]
  exact exists_congr fun w => and_congr_right fun hw => (the_arrow_shows_in_one_question hw K).symm

/-- **It is enough to look at what varies.** Let the weights stay as they are (`stays`) and let something always happen (`sure`). If no question whose mean is zero shows an arrow, none does. So one may take the mean away, and look at how alike an answer is to itself: with `r 1` after one step and `r 2` after two, an arrow shows
exactly where `r 2 < r 1 ^ 2`. -/
theorem the_mean_does_not_matter {w : Fin n → ℝ} (hw : ∀ x, 0 < w x) (one : ∑ x, w x = 1) (K : Matrix (Fin n) (Fin n) ℝ) (sure : ∀ x, ∑ y, K x y = 1) (stays : ∀ y, ∑ x, w x * K x y = w y)
    (h : ∀ f : Fin n → ℝ, ∑ x, w x * f x = 0 → kept w K f 1 ^ 2 ≤ kept w K f 0 * kept w K f 2) (f : Fin n → ℝ) : kept w K f 1 ^ 2 ≤ kept w K f 0 * kept w K f 2 := by
  have sureP : ∀ t x, ∑ y, (K ^ t) x y = 1 := fun t => by
    induction t with
    | zero => intro x; simp [Matrix.one_apply]
    | succ t ih =>
      intro x
      simp only [pow_succ, Matrix.mul_apply]
      rw [Finset.sum_comm]
      simp only [← Finset.mul_sum, sure, mul_one, ih]
  have staysP : ∀ t y, ∑ x, w x * (K ^ t) x y = w y := fun t => by
    induction t with
    | zero => intro y; simp [Matrix.one_apply]
    | succ t ih =>
      intro y
      simp only [pow_succ, Matrix.mul_apply, Finset.mul_sum]
      rw [Finset.sum_comm]
      simp only [← mul_assoc, ← Finset.sum_mul, ih, stays]
  set c := ∑ x, w x * f x with hc
  let g : Fin n → ℝ := fun x => f x - c
  have g0 : ∑ x, w x * g x = 0 := by
    simp only [g, mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, one, one_mul, ← hc, sub_self]
  have split : ∀ t, kept w K f t = kept w K g t + c ^ 2 := fun t => by
    have e : ∀ x y, w x * f x * (K ^ t) x y * f y = w x * g x * (K ^ t) x y * g y + (c * ((w x * g x) * (K ^ t) x y) + (c * (w x * (K ^ t) x y * g y) + c ^ 2 * (w x * (K ^ t) x y))) := fun x y => by
      simp only [g]; ring
    have a1 : ∑ x, ∑ y, (w x * g x) * (K ^ t) x y = 0 := by simp only [← Finset.mul_sum, sureP, mul_one, g0]
    have a2 : ∑ x, ∑ y, w x * (K ^ t) x y * g y = 0 := by rw [Finset.sum_comm]; simp only [← Finset.sum_mul, staysP, g0]
    have a3 : ∑ x, ∑ y, w x * (K ^ t) x y = 1 := by simp only [← Finset.mul_sum, sureP, mul_one, one]
    simp only [kept, e, Finset.sum_add_distrib, ← Finset.mul_sum] at a1 a2 a3 ⊢
    rw [a1, a2, a3]; ring
  have hg := h g g0
  have p0 : 0 ≤ kept w K g 0 := by
    have : kept w K g 0 = ∑ x, w x * g x ^ 2 := by
      simp only [kept, pow_zero, Matrix.one_apply, mul_ite, mul_one, mul_zero, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
      exact Finset.sum_congr rfl fun x _ => by ring
    rw [this]
    exact Finset.sum_nonneg fun x _ => mul_nonneg (hw x).le (sq_nonneg _)
  rw [split, split, split]
  set A := kept w K g 0
  set B := kept w K g 1
  set C := kept w K g 2
  have key : 2 * B ≤ A + C := by
    rcases p0.eq_or_lt with z | p
    · have z0 : ∀ x, g x = 0 := by
        have s : ∑ x, w x * g x ^ 2 = 0 := by
          have : kept w K g 0 = ∑ x, w x * g x ^ 2 := by
            simp only [kept, pow_zero, Matrix.one_apply, mul_ite, mul_one, mul_zero, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
            exact Finset.sum_congr rfl fun x _ => by ring
          rw [← this]; exact z.symm
        intro x
        have := (Finset.sum_eq_zero_iff_of_nonneg fun x _ => mul_nonneg (hw x).le (sq_nonneg (g x))).mp s x (Finset.mem_univ x)
        exact pow_eq_zero_iff two_ne_zero |>.mp ((mul_eq_zero.mp this).resolve_left (hw x).ne')
      have zero : ∀ t, kept w K g t = 0 := fun t => by simp [kept, z0]
      simp only [A, B, C, zero]; norm_num
    · have c0 : 0 ≤ C := nonneg_of_mul_nonneg_right ((sq_nonneg B).trans hg) p
      nlinarith [sq_nonneg (A - C), sq_nonneg (A + C - 2 * B)]
  nlinarith [mul_nonneg (sq_nonneg c) (sub_nonneg.mpr key)]

end InsideKernel.Arrow
