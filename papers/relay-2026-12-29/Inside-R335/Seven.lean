import Mathlib

/-! A sum of squares certificate on the six coarse sign vectors. -/
namespace Seven335
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Only cross-site inner products and individual squared norms occur. -/
theorem witness (x y z a b c : E) :
    0 ≤ 20 * (‖x‖ ^ 2 + ‖y‖ ^ 2 + ‖z‖ ^ 2) +
      5 * (‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2) +
      28 * (⟪x,y⟫ + ⟪y,z⟫ + ⟪z,x⟫) -
      2 * (⟪a,b⟫ + ⟪b,c⟫ + ⟪c,a⟫) -
      12 * (⟪x,b⟫ + ⟪x,c⟫ + ⟪y,a⟫ + ⟪y,c⟫ + ⟪z,a⟫ + ⟪z,b⟫) := by
  let D := 2 * (‖(x+a)-(y+b)‖ ^ 2 + ‖(y+b)-(z+c)‖ ^ 2 + ‖(z+c)-(x+a)‖ ^ 2) +
    ‖(4 : ℝ) • (x+y+z) - (a+b+c)‖ ^ 2
  apply le_trans (b := D) (by unfold D; positivity)
  apply le_of_eq
  unfold D
  simp only [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left,
    inner_sub_right, real_inner_smul_right, real_inner_comm]
  ring

/-- The seven-label moments are inconsistent even with six real Gram vectors. -/
theorem obstruction (x y z a b c : E)
    (hL : ‖x‖ ^ 2 + ‖y‖ ^ 2 + ‖z‖ ^ 2 ≤ 2)
    (hS : ‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 ≤ 2)
    (hLL : ⟪x,y⟫ + ⟪y,z⟫ + ⟪z,x⟫ = -1)
    (hSS : ⟪a,b⟫ + ⟪b,c⟫ + ⟪c,a⟫ = 1)
    (hLS : ⟪x,b⟫ + ⟪x,c⟫ + ⟪y,a⟫ + ⟪y,c⟫ + ⟪z,a⟫ + ⟪z,b⟫ = 2) : False := by
  linarith [witness x y z a b c]

#print axioms witness
#print axioms obstruction
end Seven335
