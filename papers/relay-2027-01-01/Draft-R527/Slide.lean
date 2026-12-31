import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Slide

open Finset
variable {I : Type} [Fintype I]

theorem decompose (v x y s t k h : ℝ)
    (unit : x^2+s^2 = 1) (key : s*t+v*x*y=k) (speed : s*y-v*x*t = -h) :
    (x*y+v*s*t)*(s^2+v^2*x^2) = k*v-(1-v^2)*h*s*x := by
  rw [← key, show h = -(s*y-v*x*t) by linarith]
  linear_combination (v^2*x*y+v*s*t)*unit

theorem derivative (v x y s t k : ℝ) (key : s*t+v*x*y=k) :
    k-v*(x*y+v*s*t) = (1-v^2)*(s*t) := by
  rw [← key]
  ring

theorem tilt (a b l k : ℝ) (order : a < b) (tilted : l < k) :
    (b-l)*(a-k) < (a-l)*(b-k) := by
  have hh := mul_pos (sub_pos.mpr order) (sub_pos.mpr tilted)
  linarith

theorem covariance (p f g : I → ℝ) :
    (∑ i, ∑ j, p i*p j*(f i-f j)*(g i-g j)) =
    2*((∑ i, p i)*(∑ i, p i*f i*g i) - (∑ i, p i*f i)*(∑ i, p i*g i)) := by
  have h : (∑ i, ∑ j, p i*p j*(f i-f j)*(g i-g j)) =
      (∑ i, ∑ j, (p i*f i*g i)*p j) + (∑ i, ∑ j, p i*(p j*f j*g j)) -
      ((∑ i, ∑ j, (p i*f i)*(p j*g j)) + (∑ i, ∑ j, (p i*g i)*(p j*f j))) := by
    simp_rw [← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  rw [h]
  simp_rw [← mul_sum, ← sum_mul]
  ring

theorem quotient (v a b da db ka kb : ℝ)
    (vr : 0 ≤ v) (vu : v < 1)
    (u : ka-v*a=(1-v^2)*da) (w : kb-v*b=(1-v^2)*db)
    (lt : kb*a < ka*b) : db*a < da*b := by
  have hp : 0 < 1-v^2 := by nlinarith
  apply lt_of_mul_lt_mul_left _ hp.le
  rw [← mul_assoc, ← mul_assoc (1-v^2) da, ← u, ← w]
  linarith

theorem transport (A B a b x y : ℝ)
    (ha : A = x*a) (hb : B = x*b) (hx : 0 < x)
    (bound : b ≤ y*a) : B ≤ y*A := by
  rw [ha,hb,mul_left_comm]
  exact mul_le_mul_of_nonneg_left bound hx.le

end Inside527.Slide

#print axioms Inside527.Slide.decompose
#print axioms Inside527.Slide.derivative
#print axioms Inside527.Slide.tilt
#print axioms Inside527.Slide.covariance
#print axioms Inside527.Slide.quotient
#print axioms Inside527.Slide.transport
