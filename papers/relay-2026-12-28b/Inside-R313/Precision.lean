import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset
namespace Precision313
noncomputable section

def tag (w : ℝ) : ℝ := (w-1)/(w+1)
def pair (x y : ℝ) : ℝ := 1/2 + (y-x)/(2*(1-x*y))
def truncated (x y : ℝ) (k : ℕ) : ℝ :=
  1/2 + ((y-x)/2) * ∑ i ∈ range k, (x*y)^i
def one (p z : ℝ) : ℝ := p - 2*p*(1-p)*z/(1-(2*p-1)*z)
def one_truncated (p z : ℝ) (k : ℕ) : ℝ :=
  p - 2*p*(1-p)*z * ∑ i ∈ range k, ((2*p-1)*z)^i

theorem denominator (w q : ℝ) (hw : 0 < w) (hq : 0 < q) :
    1 - tag w * tag q = 2*(w+q)/((w+1)*(q+1)) := by
  unfold tag
  field_simp
  ring

theorem pair_weights (w q : ℝ) (hw : 0 < w) (hq : 0 < q) :
    pair (tag w) (tag q) = q/(w+q) := by
  unfold pair
  rw [denominator w q hw hq]
  unfold tag
  field_simp
  ring

theorem one_weight (w q : ℝ) (hw : 0 < w) (hq : 0 < q) :
    one (q/(1+q)) (tag w) = q/(w+q) := by
  have h : 2*(q/(1+q))-1 = tag q := by unfold tag; field_simp; ring
  unfold one
  rw [h, denominator q w hq hw]
  unfold tag
  field_simp
  ring

theorem tail (a z : ℝ) (k : ℕ) (hz : z < 1) :
    a/(1-z) - a * (∑ i ∈ range k, z^i) = (a/(1-z)) * z^k := by
  have hd := sub_pos.mpr hz
  field_simp
  linear_combination -a * geom_sum_mul_neg z k

theorem product_bound (x y r : ℝ) (hx : |x| ≤ r) (hy : |y| ≤ r) (hr : r < 1) :
    |x*y| ≤ r^2 ∧ r^2 < 1 := by
  have h := (abs_nonneg x).trans hx
  rw [abs_mul, sq]
  exact ⟨mul_le_mul hx hy (abs_nonneg y) h, by nlinarith⟩

theorem pair_error (x y : ℝ) (k : ℕ) (h : x*y < 1) :
    pair x y - truncated x y k = ((y-x)/(2*(1-x*y))) * (x*y)^k := by
  have d : (y-x)/(2*(1-x*y)) = ((y-x)/2)/(1-x*y) := by
    have hp := sub_pos.mpr h
    field_simp
  unfold pair truncated
  rw [d, add_sub_add_left_eq_sub, tail _ _ _ h]

/-- At fixed radius the largest coefficient occurs at opposite endpoints.
The numerator and denominator cannot attain their separate extrema together. -/
theorem contrast (x y r : ℝ) (hx : |x| ≤ r) (hy : |y| ≤ r) (hr : r < 1) :
    |(y-x)/(2*(1-x*y))| ≤ r/(1+r^2) := by
  have hxy := product_bound x y r hx hy hr
  have hd : 0 < 1-x*y := sub_pos.mpr ((le_abs_self _).trans_lt (hxy.1.trans_lt hxy.2))
  have h₀ := (abs_nonneg x).trans hx
  have lx := (abs_le.mp hx).1
  have ux := (abs_le.mp hx).2
  have ly := (abs_le.mp hy).1
  have uy := (abs_le.mp hy).2
  have a : 0 ≤ 1-r*y := by nlinarith
  have b : 0 ≤ 1+r*x := by nlinarith
  have c : 0 ≤ 1-r*x := by nlinarith
  have d : 0 ≤ 1+r*y := by nlinarith
  rw [abs_div, abs_of_pos (show 0 < 2*(1-x*y) by positivity),
    div_le_div_iff₀ (by positivity) (by positivity), ← abs_of_pos (show 0 < 1+r^2 by positivity),
    ← abs_mul, abs_le]
  constructor
  · linarith only [mul_nonneg (show 0 ≤ r+y by linarith) c, mul_nonneg (sub_nonneg.mpr ux) d]
  · linarith only [mul_nonneg (show 0 ≤ r+x by linarith) a, mul_nonneg (sub_nonneg.mpr uy) b]

/-- A sharp uniform error estimate, valid even at k = 0. -/
theorem sharp_bound (x y r : ℝ) (k : ℕ)
    (hx : |x| ≤ r) (hy : |y| ≤ r) (hr : r < 1) :
    |pair x y - truncated x y k| ≤ r^(2*k+1)/(1+r^2) := by
  have hxy := product_bound x y r hx hy hr
  have hd := (le_abs_self _).trans_lt (hxy.1.trans_lt hxy.2)
  have h₀ := (abs_nonneg x).trans hx
  rw [pair_error x y k hd, abs_mul, abs_pow, pow_succ, pow_mul]
  calc
    _ ≤ (r/(1+r^2)) * (r^2)^k := mul_le_mul (contrast x y r hx hy hr)
      (pow_le_pow_left₀ (abs_nonneg _) hxy.1 k) (by positivity) (by positivity)
    _ = _ := by ring

theorem attained (r : ℝ) (k : ℕ) (h₀ : 0 ≤ r) :
    |pair (-r) r - truncated (-r) r k| = r^(2*k+1)/(1+r^2) := by
  have h : (-r)*r < 1 := by nlinarith
  have g : (r - -r)/(2*(1-(-r)*r)) = r/(1+r^2) := by
    rw [show 1-(-r)*r = 1+r^2 by ring]
    field_simp
    ring
  rw [pair_error (-r) r k h, g, abs_mul, abs_of_nonneg (by positivity : 0 ≤ r/(1+r^2)),
    abs_pow, neg_mul, abs_neg, abs_of_nonneg (mul_self_nonneg _), pow_succ r (2*k), pow_mul]
  ring

theorem uniform_bound (x y r : ℝ) (k : ℕ)
    (hx : |x| ≤ r) (hy : |y| ≤ r) (hr : r < 1) :
    |pair x y - truncated x y k| ≤ r^(2*k+1)/(1-r^2) := by
  have h₀ := (abs_nonneg x).trans hx
  have hp := sub_pos.mpr (product_bound x y r hx hy hr).2
  exact (sharp_bound x y r k hx hy hr).trans
    (div_le_div_of_nonneg_left (by positivity) hp (by linarith [sq_nonneg r]))

/-- An even number of geometric terms keeps the polynomial in the
probability interval without any clipping. -/
theorem even_range (x y r : ℝ) (k : ℕ)
    (hx : |x| ≤ r) (hy : |y| ≤ r) (hr : r < 1) :
    0 ≤ truncated x y (2*k) ∧ truncated x y (2*k) ≤ 1 := by
  have hxy := product_bound x y r hx hy hr
  have hd := (le_abs_self _).trans_lt (hxy.1.trans_lt hxy.2)
  have ratio : r/(1+r^2) ≤ 1/2 := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith [sq_nonneg (1-r)]
  have h := abs_le.mp ((contrast x y r hx hy hr).trans ratio)
  have lo : 0 ≤ (x*y)^(2*k) := by rw [pow_mul]; positivity
  have hi : (x*y)^(2*k) ≤ 1 :=
    (le_abs_self _).trans (by
      rw [abs_pow]
      exact pow_le_one₀ (abs_nonneg _) (hxy.1.trans hxy.2.le))
  have e := pair_error x y (2*k) hd
  unfold pair at e
  constructor
  · linarith only [e, lo, mul_le_mul_of_nonneg_right h.1 (sub_nonneg.mpr hi)]
  · linarith only [e, lo, mul_le_mul_of_nonneg_right h.2 (sub_nonneg.mpr hi)]

/-- A truncation with an odd number of terms can leave that interval. -/
theorem first_overshoots (r : ℝ) (h : 1/2 < r) :
    1 < truncated (-r) r 1 := by
  simp [truncated]
  linarith

theorem one_error (p z : ℝ) (k : ℕ) (h : (2*p-1)*z < 1) :
    one_truncated p z k - one p z =
      (2*p*(1-p)*z/(1-(2*p-1)*z)) * ((2*p-1)*z)^k := by
  unfold one_truncated one
  rw [sub_sub_sub_cancel_left, tail _ _ _ h]

theorem one_bound (p z r : ℝ) (k : ℕ)
    (hp : 0 ≤ p) (hp' : p ≤ 1) (hz : |z| ≤ r) (hr : r < 1) :
    |one_truncated p z k - one p z| ≤ r^(k+1)/(2*(1-r)) := by
  have h₀ := (abs_nonneg z).trans hz
  have high : |2*p-1| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hq : |(2*p-1)*z| ≤ r := by
    rw [abs_mul]
    exact (mul_le_mul high hz (abs_nonneg _) zero_le_one).trans (by rw [one_mul])
  have h := (le_abs_self _).trans hq
  have hd := sub_pos.mpr (h.trans_lt hr)
  have hpi : 0 ≤ 2*p*(1-p) := mul_nonneg (by positivity) (sub_nonneg.mpr hp')
  have hs : 2*p*(1-p) ≤ 1/2 := by nlinarith [sq_nonneg (2*p-1)]
  rw [one_error p z k (h.trans_lt hr), abs_mul, abs_pow, abs_div, abs_mul,
    abs_of_nonneg hpi, abs_of_pos hd, pow_succ]
  calc
    _ ≤ (1/2 * r / (1-r)) * r^k := by
      refine mul_le_mul ?_ (pow_le_pow_left₀ (abs_nonneg _) hq k) (by positivity) ?_
      · exact div_le_div₀ (by positivity) (mul_le_mul hs hz (abs_nonneg _) (by norm_num))
          (sub_pos.mpr hr) (by linarith)
      · exact div_nonneg (by positivity) (sub_pos.mpr hr).le
    _ = _ := by
      have hpos := sub_pos.mpr hr
      field_simp

end

#print axioms denominator
#print axioms pair_weights
#print axioms one_weight
#print axioms tail
#print axioms product_bound
#print axioms pair_error
#print axioms contrast
#print axioms sharp_bound
#print axioms attained
#print axioms uniform_bound
#print axioms even_range
#print axioms first_overshoots
#print axioms one_error
#print axioms one_bound

end Precision313
