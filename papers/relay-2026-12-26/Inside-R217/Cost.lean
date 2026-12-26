import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.AbsoluteValue.Basic

namespace Cost217
noncomputable section

theorem self_bound (p : ℝ) : 1/2 ≤ p^2+(1-p)^2 := by
  nlinarith only [sq_nonneg (2*p-1)]

theorem inner_mass {p a : ℝ} (hp : 0 < p) (ha : 0 ≤ a) (hb : a < 2)
    (eq : a^2*p=1-p) : 1/5 < p := by
  have h : a^2 < 4 := by nlinarith
  linarith only [eq,mul_lt_mul_of_pos_right h hp]

theorem self_gain (k : ℝ) :
    (4/3)*(k/100) - k/4*(8/125) = -k/375 := by ring

theorem one_gain {k : ℝ} (hk : 0 < k) :
    (4/3)*(k/1600) - k/30*(8/125) < -k/1000 := by linarith

-- d is det H; g is det(H+w wᵀ); z is 1+wᵀH⁻¹w. L is the length.
theorem charge {Q L d g m t z : ℝ} (ht : 0 < t)
    (jac : g=d*z) (mode : t^2*z=m)
    (trial : Q^2=(8/27)^2*L^6*d*(m/t)^2) :
    Q^2=(8/27)^2*L^6*m*g := by
  rw [trial,jac,← mode]
  field_simp

theorem strict {c a b m p : ℝ} (hc : 0 < c) (ha : 0 < a) (hab : a < b)
    (hm : c ≤ m) (hp : 0 ≤ p) (edge : p=0 → c < m) :
    c*a*((1-p)/a+p/b)<m := by
  have hb := ha.trans hab
  have h : c*a*((1-p)/a+p/b)=c*(1-(b-a)*p/b) := by field_simp; ring
  rw [h]
  rcases hp.eq_or_lt with e|pos
  · have := edge e.symm
    rw [← e]
    simpa using this
  · have good := mul_pos hc (div_pos (mul_pos (sub_pos.mpr hab) pos) hb)
    linarith only [good,hm]

def residual (r x y z : ℝ) :=
  r-14001/39601*x-28720/39601*y+3120/39601*z

theorem null (a b c : ℝ) :
    let f := fun x => a+b*x+c*x^2
    residual (f (4/5)) (f 0) (f (199/200)) (f (-199/200))=0 := by
  unfold residual
  dsimp
  ring

theorem fail {r x y z : ℝ} (hr : 29/100 < r) (hx : x < 63/100)
    (hy : y < 2*(1-(199/200)^2)) (hz : 0 < z) :
    1/20 < residual r x y z := by
  unfold residual
  linarith

theorem miss {r x y z R X Y Z : ℝ} (h : 1/20 < residual r x y z)
    (e : residual R X Y Z = 0) (a : |r-R| ≤ 1/44) (b : |x-X| ≤ 1/44)
    (c : |y-Y| ≤ 1/44) (d : |z-Z| ≤ 1/44) : False := by
  unfold residual at h e
  linarith only [h,e,(abs_le.mp a).2,(abs_le.mp b).1,(abs_le.mp c).1,(abs_le.mp d).2]
end
end Cost217

#print axioms Cost217.self_bound
#print axioms Cost217.inner_mass
#print axioms Cost217.self_gain
#print axioms Cost217.one_gain
#print axioms Cost217.charge
#print axioms Cost217.strict
#print axioms Cost217.null
#print axioms Cost217.fail
#print axioms Cost217.miss
