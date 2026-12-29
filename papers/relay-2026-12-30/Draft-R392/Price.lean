import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Real geometry of the canonical purification comparison in R392. -/
namespace Price392
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem centre (r s z : E) :
    ‖r - s‖^2 ≤ 2 * (‖r - z‖^2 + ‖s - z‖^2) := by
  have h := parallelogram_law_with_norm ℝ (r-z) (s-z)
  rw [sub_sub_sub_cancel_right] at h
  linarith [sq_nonneg ‖r - z + (s - z)‖]

theorem repeatCost (a c b : E) (e : ℝ) (ha : ‖a‖ ≤ 1) (hc : ‖c‖ ≤ 1)
    (hb : ‖b‖ ≤ 1) (rep : inner ℝ a c = 1 - 2*e^2) (he : 0 ≤ e) :
    inner ℝ a b ≤ inner ℝ c b + 2*e := by
  have d := norm_sub_sq_real a c
  have n : ‖a-c‖ ≤ 2*e := by
    nlinarith [norm_nonneg a, norm_nonneg c, norm_nonneg (a-c)]
  have p := real_inner_le_norm (a-c) b
  rw [inner_sub_left] at p
  nlinarith [mul_le_mul_of_nonneg_left hb (norm_nonneg (a-c))]

theorem comparison (m v : E) (a b : E →ₗ[ℝ] E)
    (unit : ‖m‖^2 + ‖v‖^2 = 1)
    (plus : ∀ x, ‖a x + b x‖ ≤ ‖x‖)
    (minus : ∀ x, ‖a x - b x‖ ≤ ‖x‖) :
    (inner ℝ (m+v) (a (m+v)) + inner ℝ (m-v) (b (m-v)))/2 ≤
      1/2 + ‖v‖ := by
  have p (x y : E) : inner ℝ x (a y + b y) ≤ ‖x‖ * ‖y‖ :=
    (real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left (plus y) (norm_nonneg x))
  have q (x y : E) : inner ℝ x (a y - b y) ≤ ‖x‖ * ‖y‖ :=
    (real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left (minus y) (norm_nonneg x))
  have u : ‖m‖ ≤ 1 := by nlinarith [sq_nonneg ‖v‖]
  have pp := p m m
  have pv := p v v
  have mv := q m v
  have vm := q v m
  simp only [map_add, map_sub, inner_add_left, inner_add_right, inner_sub_left,
    inner_sub_right] at pp pv mv vm ⊢
  nlinarith [mul_le_mul_of_nonneg_right u (norm_nonneg v)]

theorem cost (g b r e h v : ℝ)
    (score : g ≤ 1/2 + 2*e + v)
    (deficit : v^2 ≤ b + r + h) :
    (max 0 (g-1/2-2*e))^2 ≤ b + r + h := by
  rcases le_total 0 (g-1/2-2*e) with z|z
  · rw [max_eq_right z]
    nlinarith
  · rw [max_eq_left z]
    nlinarith [sq_nonneg v]

theorem telescope (S x b h : ℕ → ℝ) (n : ℕ)
    (law : ∀ k < n, x k ≤ b k + h k + S (k+1) - S k) :
    ∑ k ∈ Finset.range n, x k ≤
      ∑ k ∈ Finset.range n, (b k + h k) + S n - S 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    linarith [ih (fun k hk => law k (Nat.lt_succ_of_lt hk)), law n (Nat.lt_succ_self n)]

end Price392
#print axioms Price392.centre
#print axioms Price392.repeatCost
#print axioms Price392.comparison
#print axioms Price392.cost
#print axioms Price392.telescope
