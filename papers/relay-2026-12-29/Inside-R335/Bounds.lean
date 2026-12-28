import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith

/-!
R335. Scalar consequences of the six-vector estimate.
Z and V are mean strict-middle probabilities at the lone small and
lone large inputs. The pair tie rate is τ. The two mean rates of a tie
involving the lone input are S and L, respectively. The physical
reduction giving Weighted and the tie bounds is an explicit premise.
-/

namespace Bounds335
noncomputable section

def W (Z V : ℝ) : ℝ := (1+Z-V)/2

def Weighted (Z V τ L S : ℝ) : Prop :=
  ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
    3*(a*(1-2*V-L)-b*(1-2*Z-S)) ≤ Real.sqrt (a^2+a*b+b^2)/2*(6*(1-τ))

/-- Only the upper bound on L and lower bound on S enter the estimate. -/
theorem corrected {Z V τ L S : ℝ} (h : Weighted Z V τ L S)
    (hL : L ≤ 2*τ) (hS : τ ≤ S) :
    W Z V ≤ (2+Real.sqrt 3-(Real.sqrt 3-1)*τ)/4 := by
  have hh := h 1 1 zero_le_one zero_le_one
  rw [show (1:ℝ)^2+1*1+1^2 = 3 by norm_num] at hh
  unfold W
  linarith

theorem ceiling {Z V τ L S : ℝ} (h : Weighted Z V τ L S)
    (ht : 0 ≤ τ) (hL : L ≤ 2*τ) (hS : τ ≤ S) :
    W Z V ≤ (2+Real.sqrt 3)/4 := by
  have hs : 1 ≤ Real.sqrt 3 := Real.le_sqrt_of_sq_le (by norm_num)
  linarith [corrected h hL hS,mul_nonneg (sub_nonneg.mpr hs) ht]

/-- The weights 5 and 3 cancel the entire tie allowance. -/
theorem asymmetric {Z V τ L S : ℝ} (h : Weighted Z V τ L S)
    (hL : L ≤ 2*τ) (hS : τ ≤ S) :
    6*Z ≤ 5+10*V := by
  have hh := h 5 3 (by norm_num) (by norm_num)
  have eq : Real.sqrt ((5:ℝ)^2+5*3+3^2) = 7 := by
    rw [show (5:ℝ)^2+5*3+3^2 = 7^2 by norm_num,Real.sqrt_sq (by norm_num)]
  rw [eq] at hh
  linarith

/-- A global quadratic upper bound from the difference of two squares. -/
theorem tangent {b : ℝ} (hb : 0 ≤ b) :
    Real.sqrt (1+b+b^2) ≤ 1+b/2+3*b^2/8 := by
  apply (Real.sqrt_le_iff).mpr
  constructor
  · positivity
  · nlinarith [mul_nonneg hb (sq_nonneg b),sq_nonneg (b^2)]

/-- Finite witnesses on the line of weights (1,b) suffice. -/
theorem smallWeight {Z V b : ℝ} (h : Weighted Z V 0 0 0) (hb : 0 < b) :
    b*(Z-3/4) ≤ V+3*b^2/16 := by
  have hh := h 1 b zero_le_one hb.le
  rw [one_pow, one_mul b] at hh
  linarith [tangent hb.le]

/-- Above 3/4, a positive mass of lone-large middle hits is necessary.
One choice of b certifies a whole neighbourhood of the zero-error edge. -/
theorem nearPerfect {Z V : ℝ} (h : Weighted Z V 0 0 0) (hz : 3/4 < Z) :
    4*(Z-3/4)^2 ≤ 3*V := by
  have hb : 0 < (8/3)*(Z-3/4) := by linarith
  linarith [smallWeight h hb]

theorem zeroReverse {Z : ℝ} (h : Weighted Z 0 0 0 0) : Z ≤ 3/4 := by
  by_contra! hz
  have hp : 0 < (Z-3/4)^2 := sq_pos_of_pos (sub_pos.mpr hz)
  linarith [nearPerfect h hz]

end

#print axioms corrected
#print axioms ceiling
#print axioms asymmetric
#print axioms tangent
#print axioms smallWeight
#print axioms nearPerfect
#print axioms zeroReverse

end Bounds335
