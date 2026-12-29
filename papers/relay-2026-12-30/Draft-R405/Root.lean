import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Scalar identities behind Root.md, Control.md and Steps.md.
The overlap t is the real inner product with the normalized target. -/
namespace Root405

theorem finite (k r z t e : ℝ) :
    k/4*(1-r)^2 - (r*t-r + k/4*(r^2+z-2*r*t) - e) =
    e+(k+(2-k)*r)/4*(1-z)+(2-k)*r/4*(1+z-2*t) := by ring

theorem signBound (k r z t e : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1) (hr : 0 ≤ r)
    (hz : z ≤ 1) (he : 0 ≤ e) (ht : 0 ≤ 1+z-2*t) :
    r*t-r + k/4*(r^2+z-2*r*t)-e ≤ k/4*(1-r)^2 := by
  apply sub_nonneg.mp
  rw [finite]
  have h : 0 ≤ 2-k := by linarith
  have u : 0 ≤ 1-z := by linarith
  positivity

theorem deficit (v e r a m : ℝ) (hv : 0 ≤ v) (he : 0 ≤ e)
    (hr : 0 ≤ r) (hm : 0 ≤ m) (h : a=e+(1+m)*v+r/2) :
    v+r ≤ 2*a ∧ (a=0 ↔ e=0 ∧ v=0 ∧ r=0) := by
  have p := mul_nonneg hm hv
  refine ⟨by linarith, ?_⟩
  constructor
  · intro n
    exact ⟨by linarith, by linarith, by linarith⟩
  · rintro ⟨u,w,y⟩
    rw [h,u,w,y]
    ring

theorem commuting (m x y : ℝ) :
    (m^2+2)*(x^2+y^2/2)-(y+m*x)^2 = (2*x-m*y)^2/2 := by ring

theorem residual (a r t b c : ℝ) (ha : r ≤ 2*a)
    (hb : b ≤ r*t^4/24) (hc : c ≤ r*t^4/4) :
    2*b+c ≤ 2*a*t^4/3 := by
  linarith [mul_le_mul_of_nonneg_right ha (show 0 ≤ t^4 by positivity)]

theorem banks (a b : ℝ) (ha : a=(11*(-1)^2+3*15^2)/14)
    (hb : b=(11*(-1)^4+3*15^4)/14) :
    a=7^2 ∧ b-a^2=8448 := by
  rw [ha,hb]
  norm_num


section Labels

variable {I E : Type} [DecidableEq I] [Zero E] [SMul ℝ E]
  (V : I → E → E) (P : E → Prop) (r : ℝ)
  (B : E → E → ℝ)
  (self : ∀ i x y, B (V i x) y = B x (V i y))
  (right : ∀ x y, B x (r • y) = r*B x y)
  (product : ∀ i j x, P x → V i (V j x) = if i=j then r • x else 0)

include self right product in
theorem orthogonalCopies (zero : ∀ x, B x 0=0) (i j : I) (x y : E) (p : P y) :
    B (V i x) (V j y) = if i=j then r*B x y else 0 := by
  rw [self, product i j y p]
  split
  · exact right _ _
  · exact zero _

include self right product in
theorem rootOrthogonal (zero : ∀ x, B 0 x=0) (hr : 0 < r)
    (i j : I) (different : i ≠ j) (x y : E) (p : P x) (q : P y) :
    B (V i x) y = 0 := by
  have h : r*B (V i x) y = 0 := by
    have e : V j (V j y) = r • y := by rw [product j j y q, ite_eq_left rfl]
    rw [← right, ← e, ← self, product j i x p, ite_eq_right (Ne.symm different), zero]
  exact (mul_eq_zero.mp h).resolve_left hr.ne'

include product in
theorem actionOnCopy (i j : I) (x : E) (p : P x) :
    (V i (V i x) = r • x) ∧ (i ≠ j → V j (V i x)=0) := by
  constructor
  · rw [product i i x p, ite_eq_left rfl]
  · intro h
    rw [product j i x p, ite_eq_right (Ne.symm h)]

end Labels

end Root405

#print axioms Root405.finite
#print axioms Root405.signBound
#print axioms Root405.deficit
#print axioms Root405.commuting
#print axioms Root405.residual
#print axioms Root405.banks
#print axioms Root405.orthogonalCopies
#print axioms Root405.rootOrthogonal
#print axioms Root405.actionOnCopy
