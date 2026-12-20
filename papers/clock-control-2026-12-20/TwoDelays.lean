import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Real inequalities in ClockInterval section 9. The cross measure,
   Cauchy-Schwarz and the trigonometric reductions are in the paper. -/
namespace TwoDelays

theorem endpoint_margin (x d a : ℝ) (hx : 655/1000 ≤ x) (hd : 0 ≤ d)
    (ha : x/2-1/100+d ≤ a) :
    (x/2-1/100)^2 + 3*d/5 ≤ a^2 := by
  have h : 0 ≤ (a-(x/2-1/100+d))*(a+(x/2-1/100+d)) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) hd, sq_nonneg d]

theorem spectral_weight (i a r : ℝ) (hr : r = 3439/10000)
    (ha : 3175/10000 ≤ a) (hc : a^2 ≤ i*r) : 5*(r-i) ≤ i := by
  rw [hr] at hc ⊢
  nlinarith

theorem two_moments (i r a b p q : ℝ) (hi : 0 ≤ i) (hq : 0 ≤ q)
    (ht : p+q ≤ r) (ha : a^2 ≤ i*p) (hb : b^2 ≤ (r-i)*q)
    (hc : 5*(r-i) ≤ i) : a^2+5*b^2 ≤ i*r := by
  nlinarith [mul_le_mul_of_nonneg_right hc hq, mul_le_mul_of_nonneg_left ht hi]

theorem phase_cost (d b y : ℝ) (hd : 0 ≤ d) (he : d ≤ 1/100)
    (hy : 3*y^2/4 ≤ (d+b)^2) :
    3*y^2 ≤ 3*d/5 + 5*b^2 := by
  nlinarith [sq_nonneg (4*d-b), mul_le_mul_of_nonneg_left he hd]

theorem recover_weight (i r x y d a b : ℝ)
    (hx : 655/1000 ≤ x)
    (hk : (6561/10000 : ℝ)^2 ≤ x^2+y^2)
    (ha : (x/2-1/100)^2 + 3*d/5 ≤ a^2)
    (hb : 3*y^2 ≤ 3*d/5 + 5*b^2)
    (hc : a^2+5*b^2 ≤ i*r) :
    (31805/100000 : ℝ)^2 + 2*y^2 ≤ i*r := by
  by_cases h : x ≤ 6561/10000
  · nlinarith [sq_nonneg y]
  · nlinarith [sq_nonneg y]

theorem product_loss (r i j v w : ℝ) (hr : 0 < r) (hj : 5*r/6 ≤ j)
    (hi : j ≤ i) (hv : v^2 = j*(r-j)) (hw : w^2 = i*(r-i))
    (hp : 0 ≤ v) (hq : 0 ≤ w) : 2*(i-j)/3 ≤ v-w := by
  have hu : v ≤ r/2 := by nlinarith [sq_nonneg (j-r/2)]
  have hz : w ≤ r/2 := by nlinarith [sq_nonneg (i-r/2)]
  have h : w ≤ v := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ i+j-r by linarith)]
  have h1 : (v-w)*(v+w) ≤ (v-w)*r :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  have h2 : 0 ≤ (i-j)*(i+j-r-2*r/3) :=
    mul_nonneg (by linarith) (by linarith)
  apply le_of_mul_le_mul_right _ hr
  nlinarith

theorem phase_loss (x y c : ℝ) (hx : 655/1000 ≤ x)
    (hc : 0 ≤ c) (hc' : c ≤ 1)
    (hk : (6561/10000 : ℝ)^2 ≤ x^2+y^2) :
    (6561/10000-x)*c ≤ y^2 := by
  by_cases h : x ≤ 6561/10000
  · have m : 0 ≤ (6561/10000-x)*(6561/10000+x-c) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  · nlinarith [mul_nonneg (show 0 ≤ x-6561/10000 by linarith) hc, sq_nonneg y]

theorem sharp_comparison (x y c v w i j m : ℝ)
    (hl : (6561/10000-x)*c ≤ y^2)
    (hi : 2*y^2 ≤ (i-j)*(3439/10000))
    (hs : 2*(i-j)/3 ≤ v-w) (hm : x*c-2*w ≤ m) :
    (6561/10000)*c-2*v ≤ m := by
  nlinarith [sq_nonneg y]

end TwoDelays
