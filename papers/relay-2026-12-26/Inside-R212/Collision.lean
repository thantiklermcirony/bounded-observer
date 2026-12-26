import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Collision212
noncomputable section

def R : ℝ := 9/8

variable {x y u v r d : ℝ}

theorem triple_bound (hd : |x| ≤ d) (hy : |y| ≤ r) (hu : |u| ≤ r) :
    |x * y * u| ≤ r^2 * d := by
  have hr := (abs_nonneg _).trans hy
  have hd0 := (abs_nonneg _).trans hd
  rw [abs_mul, abs_mul]
  calc
    _ ≤ d * r * r := mul_le_mul (mul_le_mul hd hy (abs_nonneg _) hd0)
      hu (abs_nonneg _) (mul_nonneg hd0 hr)
    _ = r^2 * d := by ring

theorem cubic_bound (hx : |x| ≤ r) (hy : |y| ≤ r) : |x * y^2| ≤ r^3 := by
  rw [sq, ← mul_assoc, pow_succ]
  exact triple_bound hx hy hy

-- The three terms replace one factor at a time.
theorem cubic_lipschitz (hx : |x| ≤ r) (hy : |y| ≤ r) (hv : |v| ≤ r)
    (hdx : |x-u| ≤ d) (hdy : |y-v| ≤ d) :
    |x * y^2 - u * v^2| ≤ 3 * r^2 * d := by
  let A := (y-v) * x * y
  let B := (y-v) * x * v
  let C := (x-u) * v * v
  have ha : |A| ≤ r^2 * d := triple_bound hdy hx hy
  have hb : |B| ≤ r^2 * d := triple_bound hdy hx hv
  have hc : |C| ≤ r^2 * d := triple_bound hdx hv hv
  have he : x * y^2 - u * v^2 = A + B + C := by unfold A B C; ring
  rw [he]
  linarith only [abs_add_le (A+B) C, abs_add_le A B, ha, hb, hc]

theorem pair_lipschitz (hx : |x| ≤ R) (hy : |y| ≤ R) (hu : |u| ≤ R) (hv : |v| ≤ R) :
    max |x * y^2 - u * v^2| |y * x^2 - v * u^2| ≤
      3 * R^2 * max |x-u| |y-v| :=
  max_le (cubic_lipschitz hx hy hv (le_max_left _ _) (le_max_right _ _))
    (cubic_lipschitz hy hx hu (le_max_right _ _) (le_max_left _ _))

theorem ball_radius : 1 + R^3 / 128 < R := by norm_num [R]

theorem contraction : 0 < 3 * R^2 / 128 ∧ 3 * R^2 / 128 < 1 := by norm_num [R]

-- The double integral estimate is a premise here.
theorem update_bound {f I : ℝ} (hf : 0 ≤ f) (hf' : f ≤ 1) (hi : |I| ≤ R^3) :
    |f - I / 128| < R := by
  have h := abs_sub f (I/128)
  rw [abs_of_nonneg hf, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 128)] at h
  linarith only [h, hf', hi, ball_radius]

theorem remainder_bound (hd : d ≤ R^3 / 128) :
    3 * R^2 / 128 * d ≤ 3 * R^5 / 128^2 := by
  calc
    _ ≤ 3 * R^2 / 128 * (R^3 / 128) := mul_le_mul_of_nonneg_left hd contraction.1.le
    _ = _ := by ring

theorem collision_sign {z : ℝ} (hz : |z + 105 / (1024 * 128)| ≤ 3 * R^5 / 128^2) :
    z < -47 / 100000 := by
  have h := (abs_le.mp hz).2
  unfold R at h
  linarith

end
end Collision212

#print axioms Collision212.triple_bound
#print axioms Collision212.cubic_bound
#print axioms Collision212.cubic_lipschitz
#print axioms Collision212.pair_lipschitz
#print axioms Collision212.ball_radius
#print axioms Collision212.contraction
#print axioms Collision212.update_bound
#print axioms Collision212.remainder_bound
#print axioms Collision212.collision_sign
