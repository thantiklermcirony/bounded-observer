import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Cycle

section GroupLaws

variable {G : Type*} [Group G]

/-- The three conjugates telescope before using the order-three laws. -/
theorem telescope (a b : G) :
    (a^2 * (a*b) * (a^2)⁻¹) * (a * (a*b) * a⁻¹) * (a*b) = a^3 * b^3 := by
  rw [pow_succ b 2, pow_two b]
  group

theorem cycle (a b : G) (ha : a^3 = 1) (hb : b^3 = 1) :
    (a^2 * (a*b) * (a^2)⁻¹) * (a * (a*b) * a⁻¹) * (a*b) = 1 := by
  rw [telescope, ha, hb, one_mul]

theorem conjugateSquare (g x : G) (hx : x^2 = 1) : (g*x*g⁻¹)^2 = 1 := by
  have h : (g*x*g⁻¹)^2 = g*x^2*g⁻¹ := by
    simp only [pow_two, mul_assoc, inv_mul_cancel_left]
  rw [h, hx, mul_one, mul_inv_cancel]

/-- Three involutions with reversed product one necessarily commute in
the first two slots, and either product is the third involution. -/
theorem involutions (x y z : G) (hx : x^2 = 1) (hy : y^2 = 1) (hz : z^2 = 1)
    (h : z*y*x = 1) : y*x = z ∧ x*y = z := by
  constructor
  · apply mul_left_cancel (a := z)
    rw [← mul_assoc, h, ← pow_two, hz]
  · calc
      x*y = (z*y*x)*(x*y) := by rw [h, one_mul]
      _ = z*y*x^2*y := by simp only [pow_two, mul_assoc]
      _ = z*y^2 := by rw [hx, mul_one, mul_assoc, pow_two]
      _ = z := by rw [hy, mul_one]

/-- The two order-three elements and one order-two product force the
full commuting relation among the three translated products. -/
theorem translated (a b : G) (ha : a^3 = 1) (hb : b^3 = 1) (hab : (a*b)^2 = 1) :
    (a*(a*b)*a⁻¹)*(a*b) = a^2*(a*b)*(a^2)⁻¹ ∧
    (a*b)*(a*(a*b)*a⁻¹) = a^2*(a*b)*(a^2)⁻¹ := by
  exact involutions _ _ _ hab (conjugateSquare a _ hab)
    (conjugateSquare (a^2) _ hab) (cycle a b ha hb)

end GroupLaws

/-- The unconstrained parabola has its maximum at t = 4/7. -/
theorem continuousBound (a c t : ℝ) (ha : a ≤ t^2) (hc : c = ((4*t-1)/3)^2) :
    a-c ≤ 1/7 := by
  linarith only [ha, hc, sq_nonneg (7*t-4)]

theorem discreteBound (a c t : ℝ) (ha : a ≤ t^2) (hc : c = ((4*t-1)/3)^2)
    (ht : t = 1 ∨ t = 1/4) : a-c ≤ 1/16 := by
  rcases ht with h | h <;> rw [h] at ha hc <;> linarith

theorem triangle (p q r : ℝ) (sum : p+q+r = 1) :
    ((p-(q+r)/2)^2 + 3*(q-r)^2/4)/4 = 1/4 - 3*(p*q+q*r+r*p)/4 := by
  have square := congrArg (fun t : ℝ => t^2) sum
  linarith only [square]

/-- The certificate equals the sum of the three squared weights, which
is bounded by any common upper bound on the weights. -/
theorem dominant (p q r D m : ℝ) (sum : p+q+r = 1)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (mp : p ≤ m) (mq : q ≤ m) (mr : r ≤ m)
    (hd : D = 1/4 - 3*(p*q+q*r+r*p)/4) :
    1 - 8*(1/4-D)/3 ≤ m := by
  have square := congrArg (fun t : ℝ => t^2) sum
  have total := congrArg (fun t : ℝ => m*t) sum
  linarith only [hd, square, total, mul_le_mul_of_nonneg_right mp hp,
    mul_le_mul_of_nonneg_right mq hq, mul_le_mul_of_nonneg_right mr hr]

theorem readout (p q r D m : ℝ) (sum : p+q+r = 1)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (mp : p ≤ m) (mq : q ≤ m) (mr : r ≤ m)
    (hd : D = ((p-(q+r)/2)^2 + 3*(q-r)^2/4)/4) :
    D = 1/4 - 3*(p*q+q*r+r*p)/4 ∧ 1 - 8*(1/4-D)/3 ≤ m := by
  have eq := hd.trans (triangle p q r sum)
  exact ⟨eq, dominant p q r D m sum hp hq hr mp mq mr eq⟩

theorem forceScores (a c u v : ℝ) (hu : 4*a = 5*u-1) (hv : 4*c = 5*v-1)
    (cases : a-c ≤ 1/16 ∨ (a = 1/4 ∧ c = 0)) (gap : 1/20 < u-v) :
    u = 2/5 ∧ v = 1/5 := by
  rcases cases with small | ⟨ha, hc⟩
  · linarith
  · constructor <;> linarith

theorem pooled (p D : ℝ) (hd : D ≤ p/16 + (1-p)/4) : p ≤ (1/4-D)*16/3 := by
  linarith

end Inside519.Cycle

#print axioms Inside519.Cycle.telescope
#print axioms Inside519.Cycle.cycle
#print axioms Inside519.Cycle.conjugateSquare
#print axioms Inside519.Cycle.involutions
#print axioms Inside519.Cycle.translated
#print axioms Inside519.Cycle.continuousBound
#print axioms Inside519.Cycle.discreteBound
#print axioms Inside519.Cycle.triangle
#print axioms Inside519.Cycle.dominant
#print axioms Inside519.Cycle.readout
#print axioms Inside519.Cycle.forceScores
#print axioms Inside519.Cycle.pooled
