import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Mixture
open Finset
noncomputable section

theorem physicalConversion (u t q b : ℝ) (h : u + b * (1 - u) ≠ 0) :
    (u + b * (1 - u)) * (1 / (u + b * (1 - u)) + q + u * t / (u + b * (1 - u))) =
    u * (1 + q + t) + (1 - u) * (1 + b * q) := by
  field_simp
  ring

theorem sixthPowerMatch (q t : ℝ) (hq : q = 0 ∨ q = 15) :
    1 / ((1 + q) * (1 + q + t)^2) =
    1 / ((1 + q / 15)^4 * (1 + q + t)^2) := by
  rcases hq with rfl | rfl <;> ring

theorem sixthPowerMiss (t : ℝ) (ht : 0 ≤ t) :
    1 / ((1 + (3 : ℝ)) * (1 + 3 + t)^2) <
    1 / ((1 + (3 : ℝ) / 15)^4 * (1 + 3 + t)^2) := by
  apply one_div_lt_one_div_of_lt (by positivity)
  exact mul_lt_mul_of_pos_right (by norm_num) (by positivity)

theorem tangent (x d y : ℝ) (hx : 0 < x) (hd : 0 < d) :
    1 / x + d * y^2 - (1 + d * y)^2 / (x + d) =
    d * (1 - x * y)^2 / (x * (x + d)) := by
  field_simp
  ring

variable {ι : Type} (s : Finset ι) (w a : ι → ℝ)

theorem twoReadings (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, 0 < a i)
    (d M P Q : ℝ) (hd : 0 < d) (hM : 0 < M) (hP : 0 < P)
    (eM : ∑ i ∈ s, w i = M)
    (eP : ∑ i ∈ s, w i * (1 / a i) = P)
    (eQ : ∑ i ∈ s, w i * (1 / (a i + d)) = Q) :
    d * P * Q ≤ M * (P - Q) := by
  have aux (y : ℝ) : (1 + d * y)^2 * Q ≤ P + M * (d * y^2) := by
    rw [← eM, ← eP, ← eQ, mul_sum, sum_mul, ← sum_add_distrib]
    apply sum_le_sum
    intro i hi
    have h := tangent (a i) d y (ha i hi) hd
    have hx := ha i hi
    have h' : (1 + d * y)^2 / (a i + d) ≤ 1 / a i + d * y^2 := by
      apply sub_nonneg.mp
      rw [h]
      positivity
    have h'' := mul_le_mul_of_nonneg_left h' (hw i hi)
    convert h'' using 1 <;> ring
  have h := aux (P / M)
  field_simp at h
  linarith only [h]

theorem fourPoint (x : ℝ) (hx : 0 < x) :
    1 - ((-10) / x + 180 / (x + 3) - 630 / (x + 8) + 560 / (x + 15)) =
    (x^2 - 37*x + 60)^2 / (x * (x + 3) * (x + 8) * (x + 15)) := by
  field_simp
  ring

theorem fourMass (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, 0 < a i)
    (h1 : ∑ i ∈ s, w i * (1 / a i) = 1)
    (h2 : ∑ i ∈ s, w i * (1 / (a i + 3)) = 1/2)
    (h3 : ∑ i ∈ s, w i * (1 / (a i + 8)) = 1/3)
    (h4 : ∑ i ∈ s, w i * (1 / (a i + 15)) = 1/4) :
    10 ≤ ∑ i ∈ s, w i := by
  have key :
      ∑ i ∈ s, (-10 * (w i * (1 / a i)) + 180 * (w i * (1 / (a i + 3))) -
          630 * (w i * (1 / (a i + 8))) + 560 * (w i * (1 / (a i + 15)))) ≤
      ∑ i ∈ s, w i := by
    apply sum_le_sum
    intro i hi
    have hx := ha i hi
    have ht : (-10) / a i + 180 / (a i + 3) - 630 / (a i + 8) +
        560 / (a i + 15) ≤ 1 := by
      apply sub_nonneg.mp
      rw [fourPoint (a i) hx]
      positivity
    have h := mul_le_mul_of_nonneg_left ht (hw i hi)
    convert h using 1 <;> ring
  rw [sum_add_distrib, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
      ← mul_sum, ← mul_sum, h1, h2, h3, h4] at key
  linarith only [key]

theorem finiteCertificate {κ : Type} (t : Finset κ) (q c : κ → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hc : ∀ i ∈ s, (∑ j ∈ t, c j * (1 / (a i + q j))) ≤ 1) :
    (∑ j ∈ t, c j * (∑ i ∈ s, w i * (1 / (a i + q j)))) ≤
      ∑ i ∈ s, w i := by
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_le_sum
  intro i hi
  calc
    _ = w i * (∑ j ∈ t, c j * (1 / (a i + q j))) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro j _
      ring
    _ ≤ w i * 1 := mul_le_mul_of_nonneg_left (hc i hi) (hw i hi)
    _ = _ := mul_one _

theorem noisyCertificate {κ : Type} (t : Finset κ) (c target actual err : κ → ℝ)
    (M : ℝ) (hc : (∑ j ∈ t, c j * actual j) ≤ M)
    (he : ∀ j ∈ t, |target j - actual j| ≤ err j) :
    (∑ j ∈ t, c j * target j) - (∑ j ∈ t, |c j| * err j) ≤ M := by
  apply le_trans _ hc
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro j hj
  have h : c j * (target j - actual j) ≤ |c j| * err j := by
    apply le_trans (le_abs_self _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (he j hj) (abs_nonneg _)
  linarith only [h]

theorem twoSharp (h k : ℝ) (hh : 0 < h) (hk : 0 < k) :
    (h + k) / (1 + h*k + (h^2 - 1)) = 1/h ∧
    (h + k) / (1 + h*k + (k^2 - 1)) = 1/k := by
  rw [show 1 + h*k + (h^2 - 1) = h*(h+k) by ring,
      show 1 + h*k + (k^2 - 1) = k*(h+k) by ring]
  constructor <;> field_simp

theorem twoNecessary (h k M : ℝ) (hh : 0 < h) (hk : h < k)
    (hb : (k^2 - h^2) * (1 / h) * (1 / k) ≤ M * (1 / h - 1 / k)) :
    h + k ≤ M := by
  have hp : 0 < k := lt_trans hh hk
  field_simp at hb
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hk)
  linarith only [hb]

theorem varianceGap (r s p : ℝ) (hr : 0 < r) (hs : r < s) (hp : 0 < p) :
    0 < (r * (r + 1) / (s * (s + 1)) - (r / s)^2) * p^2 := by
  have hs' := lt_trans hr hs
  rw [show r * (r + 1) / (s * (s + 1)) - (r / s)^2 =
      r * (s - r) / (s^2 * (s + 1)) by field_simp; ring]
  have hsr := sub_pos.mpr hs
  positivity

theorem capPoint (x : ℝ) (hx : 0 < x) :
    -28 / x + 385 / (x + 3) - 1140 / (x + 8) + 867 / (x + 15) =
    84 * (x - 30) * (x-2)^2 / (x * (x + 3) * (x + 8) * (x + 15)) := by
  field_simp
  ring

theorem capReadings (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, 0 < a i)
    (hc : ∀ i ∈ s, a i ≤ 30) :
    -28 * (∑ i ∈ s, w i * (1 / a i)) + 385 * (∑ i ∈ s, w i * (1 / (a i + 3))) -
      1140 * (∑ i ∈ s, w i * (1 / (a i + 8))) +
      867 * (∑ i ∈ s, w i * (1 / (a i + 15))) ≤ 0 := by
  simp_rw [mul_sum]
  rw [← sum_add_distrib, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_nonpos
  intro i hi
  have hx := ha i hi
  have h : -28 / a i + 385 / (a i + 3) - 1140 / (a i + 8) + 867 / (a i + 15) ≤ 0 := by
    rw [capPoint (a i) hx]
    apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
    exact mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (by norm_num) (sub_nonpos.mpr (hc i hi))) (sq_nonneg _)
  have h' := mul_nonpos_of_nonneg_of_nonpos (hw i hi) h
  convert h' using 1
  ring

theorem capSeparation (A B C D : ℝ)
    (ha : |A - 1| ≤ 1/2000)
    (hb : |B - 1/2| ≤ 1/2000)
    (hc : |C - 1/3| ≤ 1/2000)
    (hd : |D - 1/4| ≤ 1/2000) :
    1/25 ≤ -28 * A + 385 * B - 1140 * C + 867 * D := by
  linarith only [(abs_le.mp ha).2, (abs_le.mp hb).1, (abs_le.mp hc).2, (abs_le.mp hd).1]

theorem offsetPoint (x : ℝ) (hx : 0 < x) :
    -215 / (x + 99) + 1144 / (x + 399) - 929 / (x + 899) =
    400000 * (x - 30) / ((x+99) * (x+399) * (x+899)) := by
  field_simp
  ring

theorem offsetSeparation (A B C t : ℝ)
    (ha : |A - (t + 1/10)| ≤ 1/500)
    (hb : |B - (t + 1/20)| ≤ 1/500)
    (hc : |C - (t + 1/30)| ≤ 1/500) :
    59/375 ≤ -215 * A + 1144 * B - 929 * C := by
  linarith only [(abs_le.mp ha).2, (abs_le.mp hb).1, (abs_le.mp hc).2]

theorem offsetMimic (v : ℝ) (hv : 0 < v) :
    (5*v/3) / (2*v^2) + 1/(6*v) = 1/v ∧
    (5*v/3) / (5*v^2) + 1/(6*v) = 1/(2*v) ∧
    (5*v/3) / (10*v^2) + 1/(6*v) = 1/(3*v) := by
  constructor
  · field_simp
    ring
  constructor <;> field_simp <;> ring

end
end Mixture

#print axioms Mixture.physicalConversion
#print axioms Mixture.sixthPowerMatch
#print axioms Mixture.sixthPowerMiss
#print axioms Mixture.tangent
#print axioms Mixture.twoReadings
#print axioms Mixture.fourPoint
#print axioms Mixture.fourMass
#print axioms Mixture.finiteCertificate
#print axioms Mixture.noisyCertificate
#print axioms Mixture.twoSharp
#print axioms Mixture.twoNecessary
#print axioms Mixture.varianceGap
#print axioms Mixture.capPoint
#print axioms Mixture.capReadings
#print axioms Mixture.capSeparation
#print axioms Mixture.offsetPoint
#print axioms Mixture.offsetSeparation
#print axioms Mixture.offsetMimic
