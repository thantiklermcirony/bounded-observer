import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Curve493

theorem variance (a b x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1) :
    (a*x+b*y)^2 ≤ a*x^2+b*y^2 := by
  have h : 0 ≤ a*x^2+b*y^2 :=
    add_nonneg (mul_nonneg ha (sq_nonneg x)) (mul_nonneg hb (sq_nonneg y))
  nlinarith [mul_nonneg (sub_nonneg.mpr hab) h,
    mul_nonneg (mul_nonneg ha hb) (sq_nonneg (x-y))]

theorem arc (k a b x y r s : ℝ) (hk : 0 ≤ k)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (hx : r^2 ≤ x-k*x^2) (hy : s^2 ≤ y-k*y^2) :
    (a*r+b*s)^2 ≤ a*x+b*y-k*(a*x+b*y)^2 := by
  nlinarith [variance a b r s ha hb hab,
    mul_le_mul_of_nonneg_left hx ha, mul_le_mul_of_nonneg_left hy hb,
    mul_le_mul_of_nonneg_left (variance a b x y ha hb hab) hk]

theorem cost (a b x y t u : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (hx : x ≤ 2*t-t^2) (hy : y ≤ 2*u-u^2) :
    a*x+b*y ≤ 2*(a*t+b*u)-(a*t+b*u)^2 := by
  nlinarith [variance a b t u ha hb hab,
    mul_le_mul_of_nonneg_left hx ha, mul_le_mul_of_nonneg_left hy hb]

theorem cap (x : ℝ) : x-5/4*x^2 ≤ 1/5 := by
  nlinarith [sq_nonneg (x-2/5)]

theorem before (x t e : ℝ) (he : 2*e ≤ 1)
    (hl : t ≤ 2*e) (hs : x ≤ 2*t-t^2) (h : 4*e*(1-e) ≤ 2/5) :
    x-5/4*x^2 ≤ 4*e*(1-e)*(1-5*e*(1-e)) := by
  have hx : x ≤ 4*e*(1-e) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hl) (show 0 ≤ 2-2*e-t by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hx)
    (show 0 ≤ 1-5/4*(4*e*(1-e)+x) by linarith)]

theorem single (t : ℝ) (ht : 0 ≤ t) (small : t ≤ 1/4) :
    (3/2*t-t^2)*(1-4/3*t)^2 ≤ (2*t-t^2)*(1-5/4*(2*t-t^2)) := by
  have h1 : 0 ≤ 2*t-t^2 := by
    nlinarith [mul_nonneg ht (show 0 ≤ 2-t by linarith)]
  have h2 : (1-4/3*t)^2 ≤ 1-5/4*(2*t-t^2) := by
    nlinarith [mul_nonneg ht (show 0 ≤ 6-19*t by linarith)]
  exact mul_le_mul (by linarith) h2 (sq_nonneg _) h1

theorem maximum (p q c s u d : ℝ) (pq : p*q = 1/5)
    (unit : s^2+c^2=1) (cost : 2*(p*q)*(1-c)=4*u) (score : d^2=p*q*s^2) :
    d^2 = 4*u*(1-5*u) := by
  rw [pq] at cost score
  have hc : c = 1-10*u := by linarith
  rw [hc] at unit
  nlinarith

theorem envelope (a b x y r s t u e d : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (hx : r^2 ≤ x-5/4*x^2) (hy : s^2 ≤ y-5/4*y^2)
    (ht : x ≤ 2*t-t^2) (hu : y ≤ 2*u-u^2)
    (hD : 0 ≤ d) (hd : d ≤ a*r+b*s)
    (hl : a*t+b*u ≤ 2*e) (he : 2*e ≤ 1)
    (small : 4*e*(1-e) ≤ 2/5) :
    d^2 ≤ 4*e*(1-e)*(1-5*e*(1-e)) := by
  have h1 := arc (5/4) a b x y r s (by norm_num) ha hb hab hx hy
  have h2 := cost a b x y t u ha hb hab ht hu
  have h3 := before _ _ _ he hl h2 small
  exact le_trans (by nlinarith : d^2 ≤ (a*r+b*s)^2) (h1.trans h3)

end Curve493

#print axioms Curve493.variance
#print axioms Curve493.arc
#print axioms Curve493.cost
#print axioms Curve493.cap
#print axioms Curve493.before
#print axioms Curve493.single
#print axioms Curve493.maximum
#print axioms Curve493.envelope
