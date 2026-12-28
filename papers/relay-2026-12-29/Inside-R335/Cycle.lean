import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R335. A weighted six-cycle in any real inner product space.
The certificate needs no assumption on the dimension or the norms.
-/

namespace Cycle335
noncomputable section
open scoped RealInnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- The part lost by the weighted differences is the squared length of
the common sum times the product of the two weights. -/
theorem differences (a b : ℝ) (u v w : H) :
    ‖a • u - b • v‖^2 + ‖a • v - b • w‖^2 + ‖a • w - b • u‖^2 =
      (a^2+a*b+b^2)*(‖u‖^2+‖v‖^2+‖w‖^2) - a*b*‖u+v+w‖^2 := by
  simp only [norm_sub_sq_real,norm_add_sq_real,inner_add_left,
    real_inner_smul_left,real_inner_smul_right,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs]
  rw [real_inner_comm u w]
  ring

theorem oneSquare (k : ℝ) (x y : H) :
    2*k*⟪x,y⟫ ≤ k^2*‖x‖^2 + ‖y‖^2 := by
  have h := sq_nonneg ‖k • x - y‖
  rw [norm_sub_sq_real,real_inner_smul_left,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs] at h
  linarith

theorem weighted {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (x0 x1 x2 y0 y1 y2 : H) :
    ⟪x0,a • y0 - b • y1⟫ +
    ⟪x1,a • y1 - b • y2⟫ +
    ⟪x2,a • y2 - b • y0⟫ ≤
    Real.sqrt (a^2+a*b+b^2)/2 *
      (‖x0‖^2 + ‖x1‖^2 + ‖x2‖^2 + ‖y0‖^2 + ‖y1‖^2 + ‖y2‖^2) := by
  rcases eq_or_lt_of_le (show 0 ≤ a^2+a*b+b^2 by positivity) with h|h
  · have ea : a = 0 := by nlinarith [mul_nonneg ha hb]
    have eb : b = 0 := by nlinarith [mul_nonneg ha hb]
    simp [ea,eb]
  let k := Real.sqrt (a^2+a*b+b^2)
  have hk : 0 < k := Real.sqrt_pos.mpr h
  have hh := differences a b y0 y1 y2
  have power : k^2 = a^2+a*b+b^2 := Real.sq_sqrt h.le
  rw [← power] at hh
  have h0 := oneSquare k x0 (a • y0 - b • y1)
  have h1 := oneSquare k x1 (a • y1 - b • y2)
  have h2 := oneSquare k x2 (a • y2 - b • y0)
  have h3 := mul_nonneg (mul_nonneg ha hb) (sq_nonneg ‖y0+y1+y2‖)
  apply le_of_mul_le_mul_left _ (show 0 < 2*k by positivity)
  change 2*k*_ ≤ 2*k*(k/2*_)
  linarith only [h0,h1,h2,h3,hh]

theorem six (x0 x1 x2 y0 y1 y2 : H) :
    ⟪x0,y0 - y1⟫ + ⟪x1,y1 - y2⟫ + ⟪x2,y2 - y0⟫ ≤
    Real.sqrt 3/2 * (‖x0‖^2+‖x1‖^2+‖x2‖^2+‖y0‖^2+‖y1‖^2+‖y2‖^2) := by
  have h := weighted (a:=1) (b:=1) zero_le_one zero_le_one x0 x1 x2 y0 y1 y2
  norm_num at h
  exact h

end

#print axioms differences
#print axioms oneSquare
#print axioms weighted
#print axioms six

end Cycle335
