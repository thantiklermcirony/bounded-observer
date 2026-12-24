import Mathlib

namespace BO100.Game
open Finset
noncomputable section

theorem projection {a b : ℝ} (h : |b| ≤ a) (ha : a ≤ 1/2) :
    a^2-b^2 ≤ a-|b| := by
  have t := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1-a-|b| by linarith)
  nlinarith [sq_abs b]

theorem fixed (a b : Fin 3 → ℝ) (d : ℝ)
    (h : ∀ i, |b i| ≤ a i) (ha : ∀ i, a i ≤ 1/2)
    (lost : 2*d^2 ≤ ∑ i, (a i^2-b i^2)) :
    d^2/3 ≤ ((∑ i, a i)-(∑ i, |b i|))/6 := by
  have s : (∑ i, (a i^2-b i^2)) ≤ ∑ i, (a i-|b i|) :=
    sum_le_sum fun i _ => projection (h i) (ha i)
  rw [sum_sub_distrib,sum_sub_distrib] at s
  rw [sum_sub_distrib] at lost
  linarith

theorem chosen {a b d r : ℝ} (hd : 0 ≤ d) (hb : d ≤ b)
    (ha : b ≤ a) (hr : r^2=a^2+b^2) :
    (2-Real.sqrt 2)*d/4 ≤ (a+b-r)/4 := by
  have rt := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have hi : 1 ≤ Real.sqrt 2 := by nlinarith [Real.sqrt_nonneg 2]
  have lo : Real.sqrt 2 ≤ 2 := by nlinarith
  have bb : 0 ≤ b := hd.trans hb
  have side : 0 ≤ (a-b)+Real.sqrt 2*b := by nlinarith
  have t := mul_nonneg (mul_nonneg (sub_nonneg.mpr ha) bb) (sub_nonneg.mpr hi)
  have r2 : r^2 ≤ ((a-b)+Real.sqrt 2*b)^2 := by
    nlinarith [congrArg (fun x : ℝ => x*b^2) rt]
  have aux : r ≤ (a-b)+Real.sqrt 2*b := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hb)]

#print axioms projection
#print axioms fixed
#print axioms chosen
end
end BO100.Game
