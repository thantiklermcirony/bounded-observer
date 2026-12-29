import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R402. Timing contrast and the obstruction to a second scalar return. -/
namespace Cause402

theorem toggle (j b2 d2 : ℝ) (a : 8*b2=2*j+1) (b : d2=j^2-b2) :
    d2+9*b2=(j+1)^2 ∧ d2+b2=j^2 := by
  constructor <;> linarith

theorem late (e slow fast off : ℝ) (he : 0 ≤ e) (ht : e ≤ 1/16)
    (hs : 3/4 ≤ slow) (hf : 0 ≤ fast) (ho : off ≤ 3/8) :
    21/64 ≤ (1-e)*slow+e*fast-off := by
  linarith [mul_nonneg he hf,
    mul_nonneg (show 0 ≤ 1-e by linarith) (show 0 ≤ slow-3/4 by linarith)]

theorem twoSpectators (n m k h x y : ℤ)
    (s : n^2+m^2=2*x+1) (d : n^2-m^2=2*y+1)
    (freq : 4*(n^2+m^2-2*k^2)*(n^2+m^2-2*h^2)=(n^2-m^2)^2) : False := by
  have w : 4*((2*x+1-2*k^2)*(2*x+1-2*h^2)-y^2-y)=1 := by
    rw [s, d] at freq
    linarith
  generalize (2*x+1-2*k^2)*(2*x+1-2*h^2)-y^2-y = z at w
  omega

end Cause402

#print axioms Cause402.toggle
#print axioms Cause402.late
#print axioms Cause402.twoSpectators
