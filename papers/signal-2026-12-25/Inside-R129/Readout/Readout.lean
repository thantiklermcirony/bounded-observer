import Mathlib.Analysis.Convex.SpecificFunctions.Pow
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Readout
open Real
noncomputable section

-- Two lights on X, one on Y, with a third blank component.
def mixed (x y a b c : ℝ) := x*a+y*b+(1-x-y)*c

theorem covariance_pair (x y a b g h : ℝ) :
    mixed x y ((a+g)*(b+h)) (a*b) (a*b) - (a+x*g)*(b+x*h)
       = x*(1-x)*g*h := by unfold mixed; ring

theorem covariance_cross (x y a b g h : ℝ) :
    mixed x y ((a+g)*b) (a*(b+h)) (a*b) - (a+x*g)*(b+y*h)
       = -x*y*g*h := by unfold mixed; ring

theorem centered_third (x y g h j : ℝ) :
    mixed x y (((1-x)*g)*((1-x)*h)*(-y*j)) ((-x*g)*(-x*h)*((1-y)*j))
        ((-x*g)*(-x*h)*(-y*j)) = (2*x-1)*(x*y*g*h*j) := by
  unfold mixed
  ring

theorem recovery {x y g h j : ℝ} (hx : 0 < x) (hy : 0 < y) (hg : 0 < g)
    (hh : 0 < h) (hj : 0 < j) :
    let T := (2*x-1)*(x*y*g*h*j)
    let C := x*(1-x)*g*h * (-x*y*g*j) * (-x*y*h*j)
    (1+T / √(T^2+4*C))/2 = x := by
  have hp : 0 < x*y*g*h*j := mul_pos (mul_pos (mul_pos (mul_pos hx hy) hg) hh) hj
  dsimp
  rw [show ((2*x-1)*(x*y*g*h*j))^2 + 4*(x*(1-x)*g*h * (-x*y*g*j) * (-x*y*h*j)) =
       (x*y*g*h*j)^2 by ring, Real.sqrt_sq hp.le, mul_div_cancel_right₀ _ hp.ne']
  ring

theorem occupancy (width N s : ℝ) (hw : width ≠ 0) (hn : N ≠ 0) (hs : s ≠ 0) :
    width/(N*s)/(width/N) = 1/s := by
  field_simp

theorem common_loss (x y a b z r s : ℝ) :
    mixed x y (r*a+(1-r)*z) (s*b+(1-s)*z) z =
    mixed (r*x) (s*y) a b z := by unfold mixed; ring

theorem secant_gap {x y u v p : ℝ} (hx : 0 ≤ x) (xu : x < u) (xy : x < y)
    (uv : u < v) (yv : y < v) (hp : 0 < p) (hp' : p < 1) :
    (v^p-y^p)/(v-y) < (u^p-x^p)/(u-x) := by
  have f := Real.strictConcaveOn_rpow hp hp'
  have hu := hx.trans xu.le
  have hy := hx.trans xy.le
  have hv := hu.trans uv.le
  have p1 := f.secant_strict_mono hx hu hv xu.ne' (xu.trans uv).ne' uv
  have p2 := f.secant_strict_mono hv hx hy (xu.trans uv).ne yv.ne xy
  apply lt_trans _ p1
  rw [← neg_div_neg_eq (v^p-y^p), ← neg_div_neg_eq (v^p-x^p), neg_sub, neg_sub, neg_sub, neg_sub]
  exact p2

def fits (a b c k : ℝ) := c^k - b^k = a^k - 1

theorem no_smaller {a b c k j : ℝ}
    (ha : 1 < a) (hb : 1 < b) (ac : a < c) (bc : b < c)
    (hk : 0 < k) (kj : k < j) (fk : fits a b c k) (fj : fits a b c j) : False := by
  have hj := hk.trans kj
  have ap : 0 < a := by linarith
  have bp : 0 < b := by linarith
  have cp : 0 < c := by linarith
  have gap := secant_gap (x:=1) (y:=b^j) (u:=a^j) (v:=c^j) (p:=k/j)
    zero_le_one (one_lt_rpow ha hj) (one_lt_rpow hb hj)
    (rpow_lt_rpow ap.le ac hj) (rpow_lt_rpow bp.le bc hj)
    (div_pos hk hj) ((div_lt_one hj).mpr kj)
  unfold fits at fk fj
  rw [← Real.rpow_mul cp.le,← Real.rpow_mul bp.le,← Real.rpow_mul ap.le,
    mul_div_cancel₀ k hj.ne',Real.one_rpow,fk,fj] at gap
  exact (lt_irrefl _ gap)

theorem unique {a b c k j : ℝ}
    (ha : 1 < a) (hb : 1 < b) (ac : a < c) (bc : b < c)
    (hk : 0 < k) (hj : 0 < j) (fk : fits a b c k) (fj : fits a b c j) : k = j := by
  rcases lt_trichotomy k j with l|e|g
  · exact (no_smaller ha hb ac bc hk l fk fj).elim
  · exact e
  · exact (no_smaller ha hb ac bc hj g fj fk).elim

theorem power_fit {x y z r : ℝ} (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (hr : 0 < r) (eq : z-y = x-1) :
    fits (x^r) (y^r) (z^r) (1/r) := by
  unfold fits
  rw [← Real.rpow_mul hz.le, ← Real.rpow_mul hy.le, ← Real.rpow_mul hx.le,
      mul_div_cancel₀ 1 hr.ne', Real.rpow_one, Real.rpow_one, Real.rpow_one,eq]

theorem square_forced {x y z k : ℝ} (hx : 1 < x) (hy : 1 < y) (hz : z-y=x-1)
    (hk : 0 < k) (h : fits (√x) (√y) (√z) k) : k = 2 := by
  have xp : 0 < x := by linarith
  have yp : 0 < y := by linarith
  have zp : 0 < z := by linarith
  apply unique (by simpa using Real.sqrt_lt_sqrt zero_le_one hx)
    (by simpa using Real.sqrt_lt_sqrt zero_le_one hy)
    (Real.sqrt_lt_sqrt xp.le (by linarith : x < z))
    (Real.sqrt_lt_sqrt yp.le (by linarith : y < z)) hk (by norm_num) h
  unfold fits
  rw [Real.rpow_two, Real.rpow_two, Real.rpow_two, Real.sq_sqrt zp.le,
    Real.sq_sqrt yp.le, Real.sq_sqrt xp.le, hz]

end
end Readout

#print axioms Readout.covariance_pair
#print axioms Readout.covariance_cross
#print axioms Readout.centered_third
#print axioms Readout.recovery
#print axioms Readout.occupancy
#print axioms Readout.common_loss
#print axioms Readout.secant_gap
#print axioms Readout.no_smaller
#print axioms Readout.unique
#print axioms Readout.power_fit
#print axioms Readout.square_forced
