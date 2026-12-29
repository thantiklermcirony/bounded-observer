import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Scalar checks for Ledger.lean. Coordinates of norms are real.
These checks do not assume the conclusions of the operator reconstruction. -/
namespace Ledger404

theorem lowerOfInterval (m r q z p v w : ℝ)
    (hm : 1 ≤ m) (hw : 0 ≤ w)
    (mass : m*r=v+q^2+(m-1)*z^2)
    (upper : m*w ≤ q+(m-1)*z) :
    m*p+v ≤ m*(p+r-w^2) := by
  have h : 0 < m := by linarith
  have h1 : (m*w)^2 ≤ (q+(m-1)*z)^2 := by
    nlinarith [mul_nonneg h.le hw]
  have h2 := mul_nonneg (sub_nonneg.mpr hm) (sq_nonneg (q-z))
  have h3 := congrArg (fun x : ℝ => m*x) mass
  apply le_of_mul_le_mul_left _ h
  linarith

theorem cone (m w q z : ℝ) :
    (m*w-q)^2 ≤ ((m-1)*z)^2 ↔
    m^2*w^2+q^2-(m-1)^2*z^2 ≤ 2*m*(w*q) := by
  constructor <;> intro h <;> linarith

theorem chooseResidual (m w q z : ℝ) (h : 1<m)
    (budget : (m*w-q)^2 ≤ ((m-1)*z)^2) :
    ∃ l : ℝ, l^2 ≤ z^2 ∧ q+(m-1)*l=m*w := by
  have hn : 0 < m-1 := by linarith
  let l := (m*w-q)/(m-1)
  have eq : (m-1)*l=m*w-q := mul_div_cancel₀ _ hn.ne'
  refine ⟨l, ?_, by linarith⟩
  rw [← eq, mul_pow, mul_pow] at budget
  exact le_of_mul_le_mul_left budget (by positivity)

theorem totalSurvival (a b u v z m : ℝ)
    (hu : u ≤ a) (hv : v ≤ b) (hz : z ≤ b) (hm : 1<m)
    (full : m*(a+b)=m*u+v+(m-1)*z) : u=a ∧ v=b ∧ z=b := by
  have h1 : 0 < m-1 := by linarith
  have h2 : 0 < m := by linarith
  have t := mul_le_mul_of_nonneg_left hu h2.le
  have k := mul_le_mul_of_nonneg_left hz h1.le
  refine ⟨?_, by linarith, ?_⟩
  · apply le_antisymm hu
    apply le_of_mul_le_mul_left _ h2
    linarith
  · apply le_antisymm hz
    apply le_of_mul_le_mul_left _ h1
    linarith

theorem complement (m f g : ℝ) :
    m*(m-1)*(m*f) - (m-1)*g - m*((m-2)*g+f) =
      (m*(m-1)-1)*(m*f-g) := by ring

end Ledger404

#print axioms Ledger404.lowerOfInterval
#print axioms Ledger404.cone
#print axioms Ledger404.chooseResidual
#print axioms Ledger404.totalSurvival
#print axioms Ledger404.complement
