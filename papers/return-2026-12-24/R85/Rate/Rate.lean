import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Rate
noncomputable section

-- r is the logarithmic derivative of k/|beta|.  m is -d beta/d E.
def oddsSlope (E b m : ℝ) : ℝ := 1 + 2*E*m/b

theorem signs (E b m : ℝ) (hE : 0 < E) (hm : 0 ≤ m) (hp : 0 ≤ b + E*m) :
    (0 < b → 1 ≤ oddsSlope E b m) ∧ (b < 0 → oddsSlope E b m ≤ -1) := by
  unfold oddsSlope
  constructor
  · intro hb
    have : 0 ≤ 2*E*m/b := by positivity
    linarith
  · intro hb
    have : 2*E*m/b ≤ -2 := by
      apply (div_le_iff_of_neg hb).mpr
      linarith
    linarith

-- The constant inertial term adds one component to the two Gram vectors.
theorem slopeProduct {ι : Type*} (s : Finset ι) (x y : ι → ℝ)
    (h : ∑ i ∈ s, x i * y i = -(2/63:ℝ)) :
    20/441 ≤ (oddsSlope 1 (2/3) (∑ i ∈ s, x i ^ 2) - 1) *
             (oddsSlope (25/4) (5/6) (∑ i ∈ s, y i ^ 2) - 1) := by
  have q := Finset.sum_mul_sq_le_sq_mul_sq s x y
  rw [h] at q
  unfold oddsSlope
  linarith

theorem sharpCost (a b : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hp : 20/441 ≤ (a-1)*(b-1)) :
    1 + 2 * Real.sqrt 5 / 21 ≤ max a b := by
  have ht : 0 ≤ max a b - 1 := sub_nonneg.mpr (ha.trans (le_max_left _ _))
  have h := mul_le_mul (sub_le_sub_right (le_max_left a b) 1)
    (sub_le_sub_right (le_max_right a b) 1) (sub_nonneg.mpr hb) ht
  have eq : (Real.sqrt 5)^2 = 5 := Real.sq_sqrt (by norm_num)
  by_contra! bad
  have q := mul_self_lt_mul_self ht (show max a b - 1 < 2 * Real.sqrt 5 / 21 by linarith)
  nlinarith

theorem optimizer (z : ℝ) (hz : 0 < z) (eq : z^2 = 5) :
    oddsSlope 1 (2/3) (2*z/63) = 1 + 2*z/21 ∧
    oddsSlope (25/4) (5/6) (2/(63*z)) = 1 + 2*z/21 := by
  unfold oddsSlope
  constructor
  · ring
  · field_simp
    nlinarith

theorem poleFree (b₁ b₂ : ℝ) (pos : 0 < b₂) (mono : b₂ ≤ b₁) (cal : b₁ = 2/3) :
    b₂^2 / ((25/4)+b₂^2) ≤ 16/241 := by
  apply (div_le_iff₀ (by positivity)).mpr
  nlinarith [mul_self_le_mul_self pos.le mono]

theorem poleFreeNegative (b₁ b₂ : ℝ) (mono : b₂ ≤ 25/4*b₁) (cal : b₁ = -2/3) :
    25/34 ≤ b₂^2 / ((25/4)+b₂^2) := by
  apply (le_div_iff₀ (by positivity)).mpr
  nlinarith [mul_self_le_mul_self (show (0:ℝ) ≤ 25/6 by norm_num)
    (show (25:ℝ)/6 ≤ -b₂ by linarith)]

end
end Rate

#print axioms Rate.signs
#print axioms Rate.slopeProduct
#print axioms Rate.sharpCost
#print axioms Rate.optimizer
#print axioms Rate.poleFree
#print axioms Rate.poleFreeNegative
