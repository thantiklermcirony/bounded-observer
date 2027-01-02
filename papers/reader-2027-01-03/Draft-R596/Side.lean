import Mathlib

namespace Side
open Finset

theorem independent {L G M : Type*} [Fintype L] [DecidableEq M]
    (p : G → L → ℝ) (q : L → M) (j k : G)
    (same : ∀ x, p j x = p k x) (s : M) :
    ∑ x, (if q x=s then p j x else 0) = ∑ x, (if q x=s then p k x else 0) := by
  simp_rw [same]

theorem feedforward (x y r t : ℝ) :
    t*((x+r)^2-(y+r)^2) = t*(x^2+2*r*x)-t*(y^2+2*r*y) := by ring

theorem split (x y r s k t : ℝ) :
    k*((x+r)^2-(y+r)^2)-t*((x+s)^2-(y+s)^2) =
    (k-t)*(x^2-y^2)+2*(x-y)*(k*r-t*s) := by ring

/-- Maximum of the squared clipping error divided by the tenth moment. -/
theorem clipped (z a : ℝ) (ha : 0 < a) (hz : a ≤ z) :
    5^10*a^8*(z-a)^2 ≤ 4^8*z^10 := by
  have hp : 0 ≤ 5^5*a^4*(z-a) := by
    have h : 0 ≤ z-a := by linarith
    positivity
  have hpoly : 4^4*z^5-5^5*a^4*(z-a) =
      (4*z-5*a)^2*(16*z^3+40*a*z^2+75*a^2*z+125*a^3) := by ring
  have hpos : 0 ≤ z := by linarith
  have hle : 5^5*a^4*(z-a) ≤ 4^4*z^5 := sub_nonneg.mp (by rw [hpoly]; positivity)
  nlinarith only [pow_le_pow_left₀ hp hle 2]

theorem comparison (n a b : ℝ) (hn : 0 < n)
    (lower : 289 ≤ n*a) (upper : n*b ≤ 232) : b < a := by
  apply lt_of_mul_lt_mul_left _ hn.le
  linarith

theorem limitGap (a b : ℝ) (ha : 569 ≤ a) (hb : b ≤ 501) : b < a := by linarith

end Side

#print axioms Side.independent
#print axioms Side.feedforward
#print axioms Side.split
#print axioms Side.clipped
#print axioms Side.comparison
#print axioms Side.limitGap
