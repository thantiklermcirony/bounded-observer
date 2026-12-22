import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Polynomial and inequality steps in Repair.md, with angle data supplied.
   The matrix product, geometric angle and spectral reduction are written proofs. -/
namespace Repair
noncomputable section

theorem norm_one {v w u a : ℝ}
    (circle : v^2+w^2=1) (sine : a^2=v^2*u*(2-u)) :
    (1-v^2*u)^2 + a^2 + (v*w*u)^2 = 1 := by
  linear_combination sine + v^2*u^2*circle

theorem leg_bound {v w u a : ℝ} (hw : 0 ≤ w) (hv : 2*v^2 ≤ 1)
    (sine : a^2=v^2*u*(2-u)) :
    w*a^2 ≤ 2*v*(v*w*u)*(1-v^2*u) := by
  rw [sine]
  linarith only [mul_nonneg (mul_nonneg (sq_nonneg (v*u)) hw) (sub_nonneg.mpr hv)]

theorem cross_square {v w x y b d e f : ℝ}
    (hw : 0 ≤ w) (hx : w*x^2 ≤ 2*v*b*d) (hy : w*y^2 ≤ 2*v*e*f) :
    (w*(x*y))^2 ≤ (v*(b*f+e*d))^2 := by
  have h := mul_le_mul hx hy (mul_nonneg hw (sq_nonneg y))
    ((mul_nonneg hw (sq_nonneg x)).trans hx)
  linarith only [h,sq_nonneg (v*(b*f-e*d))]

theorem cross_bound {x y : ℝ} (h : x^2 ≤ y^2) (hy : 0 ≤ y) : |x| ≤ y := by
  by_contra! hbad
  have z := mul_pos (sub_pos.mpr hbad) (show 0 < |x|+y by linarith)
  rw [← sq_abs x] at h
  linarith only [z,h]

theorem xy_floor {v w x y z : ℝ}
    (hv : 0 ≤ v) (hw : v ≤ w) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : z ≤ v^2*(x*(1-v^2*y)+y*(1-v^2*x)))
    (hx2 : x ≤ 2) (hy2 : y ≤ 2) :
    v*(w-v)*(1-2*v^2)*(x+y) ≤
      v*w*(x*(1-v^2*y)+y*(1-v^2*x))-z := by
  have k := mul_nonneg (mul_nonneg hv (sub_nonneg.mpr hw)) (sq_nonneg v)
  linarith only [h, mul_nonneg k (mul_nonneg hx (sub_nonneg.mpr hy2)),
    mul_nonneg k (mul_nonneg hy (sub_nonneg.mpr hx2))]

theorem interpolate (v w z s c : ℝ) :
    s*(1-v^2*z)+c*v*w*z = (1-z/2)*s + z/2*(s*(1-2*v^2)+2*c*v*w) := by ring

theorem pole_lower {x y z a b c : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hz : 0 ≤ z) (hu : z ≤ 2) (ha : 0 ≤ a) (hb : 0 < b) (hc : 0 < c) :
    0 < a*(x+y)+(1-z/2)*b+z/2*c := by
  have u := mul_nonneg ha (add_nonneg hx hy)
  rcases hz.eq_or_lt with h|h
  · rw [← h]
    linarith
  · linarith only [u,mul_nonneg (show 0 ≤ 1-z/2 by linarith) hb.le,
      mul_pos h hc]

theorem pair_error (a b c d : ℝ) :
    2*(a*b+a*c+a*d+b*c+b*d+c*d) ≤ 3*(a^2+b^2+c^2+d^2) := by
  linarith only [sq_nonneg (a-b),sq_nonneg (a-c),sq_nonneg (a-d),
    sq_nonneg (b-c),sq_nonneg (b-d),sq_nonneg (c-d)]

theorem linear_floor {t E z : ℝ} (hE : 0 ≤ E) (h : t*E ≤ 1/2)
    (hz : E - t*E^2 ≤ z) : E/2 ≤ z := by
  linarith only [hz,mul_le_mul_of_nonneg_right h hE]

theorem clock_balance {a b c d s v t q : ℝ} (h1 : c^2+s^2=1)
    (h2 : d^2+a^2+b^2=1) (h3 : a=v*t) :
    1-(d*c-b*s)^2-(d*s+b*c)^2-(q*t)^2=(v^2-q^2)*t^2 := by
  rw [h3] at h2
  linear_combination -h2 - (d^2+b^2)*h1

end
end Repair
