import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! R346. The three observable combinations in a mixture of independent
wait sequences. Per-setting identities and the inversion after averaging.
The projection rule and conditional independence are hypotheses. -/
namespace Mixture346
noncomputable section

def first (c a : ℝ) := c*a
def second (c a b : ℝ) := c*(2*a-a^2+b^2)
def third (c a b : ℝ) := c*(3*a-3*a^2+a^3+3*b^2-3*a*b^2)
def identified (d i j : ℝ) := 8*d / (3*i+Real.sqrt (9*i^2-8*d*j))

theorem single (c a b : ℝ) :
    3*first c a-3*second c a b+third c a b = c*(a^3-3*a*b^2) ∧
    2*(first c a)^2-(first c a)*(second c a b) = c^2*(a^3-a*b^2) ∧
    (first c a)^3 = c^3*a^3 := by
  unfold first second third
  exact ⟨by ring, by ring, by ring⟩

variable {c x y d i j : ℝ}

def Data (c x y d i j : ℝ) : Prop :=
  d = c^3*x ∧ i = c^2*(x-y) ∧ j = c*(x-3*y)

theorem mix {c x' y' d' i' j' u v : ℝ}
    (h : Data c x y d i j) (g : Data c x' y' d' i' j') :
    Data c (u*x+v*x') (u*y+v*y') (u*d+v*d') (u*i+v*i') (u*j+v*j') := by
  rw [h.1,h.2.1,h.2.2,g.1,g.2.1,g.2.2]
  exact ⟨by ring, by ring, by ring⟩

theorem square (h : Data c x y d i j) :
    9*i^2-8*d*j = (c^2*(x+3*y))^2 := by
  rw [h.1,h.2.1,h.2.2]
  ring

theorem recover (hc : 0 < c) (hx : 0 < x) (hy : 0 ≤ y)
    (h : Data c x y d i j) : identified d i j = 2*c := by
  unfold identified
  rw [square h, Real.sqrt_sq (by positivity), h.2.1, h.1]
  have pos : 0 < 3*(c^2*(x-y))+c^2*(x+3*y) := by
    convert (show 0 < 4*c^2*x by positivity) using 1
    ring
  apply (div_eq_iff pos.ne').mpr
  ring

theorem unique {c' x' y' : ℝ}
    (hc : 0 < c) (hx : 0 < x) (hy : 0 ≤ y) (h : Data c x y d i j)
    (hc' : 0 < c') (hx' : 0 < x') (hy' : 0 ≤ y') (g : Data c' x' y' d i j) :
    c = c' := by
  linarith only [recover hc hx hy h, recover hc' hx' hy' g]

theorem matching (r : ℝ) :
    (21/50 : ℝ) * (3/7) * (1-r) = (9/50)*(1-r) := by ring

theorem midpoint :
    (9/50 : ℝ)^2 = 81/2500 ∧
    (3/7 : ℝ)*(21/50)^2 = 189/2500 ∧ (81/2500 : ℝ) < 189/2500 := by
  norm_num

end
end Mixture346

#print axioms Mixture346.single
#print axioms Mixture346.mix
#print axioms Mixture346.square
#print axioms Mixture346.recover
#print axioms Mixture346.unique
#print axioms Mixture346.matching
#print axioms Mixture346.midpoint
