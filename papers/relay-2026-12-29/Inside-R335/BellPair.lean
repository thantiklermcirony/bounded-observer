import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R335. A finite score map, parity events and the two-qubit curve.
The shared state, local measurements and Born rule are physical inputs.
-/

namespace Pair335
noncomputable section

open Real

def aL (i : Bool) : ℕ := if i then 0 else 8
def aS (i : Bool) : ℕ := if i then 6 else 2
def bL (i : Bool) : ℕ := if i then 1 else 9
def bS (i : Bool) : ℕ := if i then 7 else 3

def middle (x y z : ℕ) : Prop := (y < x ∧ x < z) ∨ (z < x ∧ x < y)

theorem reduction (i j : Bool) :
    (middle 4 (aL i) (bL j) ↔ i ≠ j) ∧
    (middle (bS j) (aL i) 4 ↔ i ≠ j) ∧
    (middle (aS i) (bL j) 4 ↔ i ≠ j) ∧
    (¬middle 4 (aS i) (bS j) ↔ i = j) ∧
    ¬middle (aL i) (bS j) 4 ∧ ¬middle (bL j) (aS i) 4 := by
  cases i <;> cases j <;> unfold middle <;> decide

/-- Expanded expectation of M(a) tensor M(b) in (|00> + |11>) / sqrt(2). -/
def corr (a b : ℝ) : ℝ :=
  (cos a * cos b + sin a * sin b + sin a * sin b + (-cos a) * (-cos b))/2

theorem corrEq (a b : ℝ) : corr a b = cos (a-b) := by
  rw [corr, cos_sub]
  ring

def different (a b : ℝ) : ℝ := (1-corr a b)/2

def z (d : ℝ) : ℝ := (1 + cos d)/2
def v (d : ℝ) : ℝ := (1 + cos (3*d))/6

theorem rates (d : ℝ) :
    different 0 (π+d) = z d ∧
    different 0 (π-d) = z d ∧
    different (2*d) (π+d) = z d ∧
    different (2*d) (π-d) = 3*v d := by
  have hp : cos (π+d) = -cos d := by rw [add_comm, cos_add_pi]
  simp only [different, z, v, corrEq, zero_sub, cos_neg, hp, cos_pi_sub]
  rw [show 2*d - (π+d) = -(π-d) by ring,
      show 2*d - (π-d) = -(π-3*d) by ring]
  simp only [cos_neg, cos_pi_sub]
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem cubic (d : ℝ) : v d = z d*(4*z d-3)^2/3 := by
  rw [v, z, cos_three_mul]
  ring

theorem score (d : ℝ) :
    (different 0 (π+d) + different 0 (π-d) + different (2*d) (π+d)
      + (1-different (2*d) (π-d)) + 2)/6 = (1+z d-v d)/2 := by
  obtain ⟨h1,h2,h3,h4⟩ := rates d
  rw [h1,h2,h3,h4]
  ring

theorem quarter : (1+z (π/4)-v (π/4))/2 = (4+√2)/6 := by
  rw [z, v, show 3*(π/4) = π-π/4 by ring, cos_pi_sub, cos_pi_div_four]
  ring

theorem advantage : (5:ℝ)/6 < (1+z (π/4)-v (π/4))/2 := by
  rw [quarter]
  have h : (1:ℝ) < √2 := by
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2]
  linarith

#print axioms reduction
#print axioms corrEq
#print axioms rates
#print axioms cubic
#print axioms score
#print axioms quarter
#print axioms advantage

end
end Pair335
