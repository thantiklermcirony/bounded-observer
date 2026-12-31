import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Both

open Finset

theorem sides (x y z s : ℝ)
    (bounds : x^2+y^2 ≤ 4+4*z) (unit : s^2=2+2*z) (pos : 0 ≤ s) :
    x+y ≤ 2*s := by
  nlinarith [sq_nonneg (x-y)]

theorem perimeter (a b d s p : ℝ)
    (ha : a ≤ 2*d) (hb : b ≤ d+2*s) (lo : 0 ≤ p) (hi : p ≤ 1) :
    (1-p)*a + p*b ≤ (2-p)*d + 2*p*s := by
  linarith only [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hi),
    mul_le_mul_of_nonneg_left hb lo]

theorem factor (u t c p : ℝ) (root : c*(1-2*t^2)=p*t) :
    (1-t^2)*(c*t+p)^2-(1-u^2)*(c*u+p)^2 =
      (u-t)^2*(c^2*u^2+2*c*(p+t*c)*u+p^2+3*c*p*t+t^2*c^2) := by
  linear_combination -(u-t)*(c*(t+u)+2*p)*root

theorem optimum (u t c p s r : ℝ) (root : c*(1-2*t^2)=p*t)
    (hu : 0 ≤ u) (ht : 0 ≤ t) (hc : 0 ≤ c) (hp : 0 ≤ p)
    (hs : s^2=1-u^2) (hr : r^2=1-t^2) (pr : 0 ≤ r) :
    4*s*(c*u+p) ≤ 4*r*(c*t+p) := by
  have h : (s*(c*u+p))^2 ≤ (r*(c*t+p))^2 := by
    rw [mul_pow, mul_pow r, hs,hr,← sub_nonneg,factor u t c p root]
    positivity
  have h0 : 0 ≤ r*(c*t+p) := by positivity
  have h1 : s*(c*u+p) ≤ r*(c*t+p) := by nlinarith
  linarith

theorem weighted (a b p g : ℝ)
    (lo : 0 ≤ p) (hi : p ≤ 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (cost : g ≤ a+b) :
    g*min p (1-p) ≤ (1-p)*a+p*b := by
  have h := mul_le_mul_of_nonneg_right cost
    (le_min lo (sub_nonneg.mpr hi))
  linarith only [h,mul_le_mul_of_nonneg_right (min_le_left p (1-p)) hb,
    mul_le_mul_of_nonneg_right (min_le_right p (1-p)) ha]

theorem necessary {I : Type} [Fintype I] (w a b y p : I → ℝ) (mu B g : ℝ)
    (pos : ∀ i, 0 ≤ w i) (norm : ∑ i, w i = 1) (mean : ∑ i, w i*p i = mu)
    (lo : ∀ i, 0 ≤ p i) (hi : ∀ i, p i ≤ 1)
    (ha : ∀ i, a i ≤ 4) (hb : ∀ i, b i ≤ B)
    (cost : ∀ i, g ≤ (4-a i)+(B-b i))
    (upper : ∀ i, y i ≤ (1-p i)*a i+p i*b i) :
    g*(∑ i, w i*min (p i) (1-p i)) ≤ 4+mu*(B-4)-∑ i, w i*y i := by
  rw [mul_sum]
  calc
    _ ≤ ∑ i, (w i*4+w i*p i*(B-4)-w i*y i) := by
      apply sum_le_sum
      intro i _
      have h := weighted _ _ _ _ (lo i) (hi i) (sub_nonneg.mpr (ha i))
        (sub_nonneg.mpr (hb i)) (cost i)
      have p1 := mul_le_mul_of_nonneg_left h (pos i)
      have p2 := mul_le_mul_of_nonneg_left (upper i) (pos i)
      linarith only [p1,p2]
    _ = _ := by rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, norm, mean, one_mul]

theorem sharp (g e ceiling score : ℝ) (pos : 0 < g) (nonneg : 0 ≤ e)
    (bound : g*e ≤ ceiling-score) (sat : ceiling ≤ score) : e=0 := by
  by_contra hn
  have := mul_pos pos (lt_of_le_of_ne nonneg (Ne.symm hn))
  linarith

end Inside527.Both

#print axioms Inside527.Both.sides
#print axioms Inside527.Both.perimeter
#print axioms Inside527.Both.factor
#print axioms Inside527.Both.optimum
#print axioms Inside527.Both.weighted
#print axioms Inside527.Both.necessary
#print axioms Inside527.Both.sharp
