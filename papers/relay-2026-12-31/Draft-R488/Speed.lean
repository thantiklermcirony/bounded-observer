import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Speed488

theorem loss (a b c d : ℝ) (sing : a-b = d-c) (trip : a+b = d+c) :
    b=c ∧ a=d := by
  constructor <;> linarith

theorem gap (r b z : ℝ) :
    2*r*z-b*z^2 = r*(2*z-z^2)+(r-b)*z^2 := by ring

theorem twice (r b y : ℝ) :
    2*r*(2*y)-b*(2*y)^2 = 4*(r*y)*(1-r*y)-4*(b-r^2)*y^2 := by ring

theorem slack (p v q r b z y : ℝ)
    (first : p=q+(r-b)*z^2)
    (second : v=4*q*(1-q)-4*(b-r^2)*y^2) :
    4*p*(1-p)-v=4*((1-p-q)*(r-b)*z^2+(b-r^2)*y^2) := by
  rw [second]
  linear_combination 4*(1-p-q)*first

theorem exactFlip (p v q r b z y : ℝ)
    (pos : 0<p) (low : 2*p<1) (small : b ≤ r) (big : r^2 ≤ b)
    (defq : q=r*y) (defy : y=2*z-z^2)
    (first : p=q+(r-b)*z^2)
    (second : v=4*q*(1-q)-4*(b-r^2)*y^2) (sat : v=4*p*(1-p)) :
    r=1 ∧ b=1 ∧ p=y := by
  have eq := slack p v q r b z y first second
  have qle : q ≤ p := by nlinarith [mul_nonneg (sub_nonneg.mpr small) (sq_nonneg z)]
  have u : 0<1-p-q := by linarith
  have w := mul_nonneg (sub_nonneg.mpr big) (sq_nonneg y)
  have k := mul_nonneg (mul_nonneg u.le (sub_nonneg.mpr small)) (sq_nonneg z)
  have a : (1-p-q)*(r-b)*z^2=0 := by linarith
  have t : (b-r^2)*y^2=0 := by linarith
  have h : (r-b)*z^2=0 := by
    rw [mul_assoc] at a
    exact (mul_eq_zero.mp a).resolve_left u.ne'
  have pq : p=q := by linarith
  have nz : y ≠ 0 := by
    intro h0
    rw [h0,mul_zero] at defq
    linarith
  have zz : z ≠ 0 := by
    intro h0
    apply nz
    rw [defy,h0]
    ring
  have br := (mul_eq_zero.mp h).resolve_right (pow_ne_zero 2 zz)
  have rr := (mul_eq_zero.mp t).resolve_right (pow_ne_zero 2 nz)
  have nr : r ≠ 0 := by
    intro h0
    rw [h0,zero_mul] at defq
    linarith
  have er : r*(r-1)=0 := by nlinarith
  have hr := (mul_eq_zero.mp er).resolve_left nr
  exact ⟨by linarith,by linarith,by rw [show r=1 by linarith,one_mul] at defq; linarith⟩

theorem double (d p : ℝ) (factor : d=2*p*(1-p)) (one : 8*p^2-8*p+1=0) :
    d = 1/4 := by linarith

end Speed488

#print axioms Speed488.loss
#print axioms Speed488.gap
#print axioms Speed488.twice
#print axioms Speed488.slack
#print axioms Speed488.exactFlip
#print axioms Speed488.double
