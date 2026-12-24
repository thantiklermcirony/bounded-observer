import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Rival
noncomputable section
open Complex

/- Restrict three lines to the sector with one 1, or with one 0.
   The index of that exceptional bit labels the three basis states.
   X,Y are imaginary rapidity differences. a,b,c are equal-bit entries.
   All three common denominators cancel from the Yang--Baxter equation. -/
abbrev M := Matrix (Fin 3) (Fin 3) ℂ
def A (X a : ℂ) : M := !![X, 1, 0; 1, X, 0; 0, 0, a]
def B (Z b : ℂ) : M := !![Z, 0, 1; 0, b, 0; 1, 0, Z]
def C (Y c : ℂ) : M := !![c, 0, 0; 0, Y, 1; 0, 1, Y]
def braid (X Y a b c : ℂ) : Prop :=
  A X a * B (X+Y) b * C Y c = C Y c * B (X+Y) b * A X a

theorem constraints {X Y a b c : ℂ} (h : braid X Y a b c) :
    X*(b-1) = (X+Y)*(a-1) ∧ a*c = b + X*Y := by
  unfold braid at h
  have l := congrArg (fun m : M => m 1 2) h
  have q := congrArg (fun m : M => m 2 0) h
  simp [Matrix.mul_apply, Fin.sum_univ_three, A, B, C] at l q
  constructor
  · linear_combination l
  · linear_combination q

set_option maxHeartbeats 1600000 in
theorem branches (X Y k : ℂ) (hk : k^2 = 1) :
    braid X Y (1+k*X) (1+k*(X+Y)) (1+k*Y) := by
  unfold braid
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_three, A, B, C] <;>
    ring_nf <;> simp [hk]

def allBraid (f : ℝ → ℂ) : Prop :=
  ∀ x y : ℝ, braid (x*I) (y*I) (f x) (f (x+y)) (f y)

-- No continuity or polynomial hypothesis on f.
theorem classify (f : ℝ → ℂ) : allBraid f ↔
    (∀ t : ℝ, f t = 1 + t*I) ∨ (∀ t : ℝ, f t = 1 - t*I) := by
  constructor
  · intro h
    have line (t : ℝ) : f t = 1 + t*(f 1-1) := by
      have l := (constraints (h 1 (t-1))).1
      rw [show (1:ℝ)+(t-1)=t by ring] at l
      push_cast at l
      apply mul_right_cancel₀ I_ne_zero
      linear_combination l
    have q := (constraints (h 1 1)).2
    rw [line (1+1)] at q
    push_cast at q
    have quad : (f 1-1-I)*(f 1-1+I)=0 := by linear_combination q
    rcases mul_eq_zero.mp quad with h₁ | h₂
    · left
      intro t
      rw [line t, sub_eq_zero.mp h₁]
    · right
      intro t
      rw [line t]
      linear_combination (t:ℂ)*h₂
  · rintro (hp|hm) x y
    · simpa [hp, add_mul] using branches (x*I) (y*I) 1 (by norm_num)
    · simpa [hm, add_mul, sub_eq_add_neg] using
        branches (x*I) (y*I) (-1) (by norm_num)

-- Twice the unnormalized singlet return amplitude. The exceptional bit
-- is on line 2 or 3, with opposite signs in the singlet.
def contrast (m : M) : ℂ := m 1 1 - m 1 2 - m 2 1 + m 2 2

theorem singlet_amplitude (X Y k : ℂ) :
    contrast (A X (1+k*X) * B (X+Y) (1+k*(X+Y)) * C Y (1+k*Y)) =
    (1-Y)*(1-(2*X+Y)-2*k*X*(X+Y)) := by
  simp [contrast, A, B, C, Matrix.mul_apply, Fin.sum_univ_three]
  ring

-- Same preparation as the fair-order singlet test, on equally spaced lines.
def equalRun (X s : ℂ) : M :=
  A X (1+s*X) * B (X+X) (1+s*(X+X)) * C X (1+s*X)

def test13 (m : M) : ℂ := m 0 0 - m 0 1 - m 2 0 + m 2 1
def test12 (m : M) : ℂ := m 0 0 - m 0 1 - m 1 0 + m 1 1

theorem null_amplitude (X s : ℂ) (h : s^2=1) :
    test13 (equalRun X s) = (X^2-1)*(1+2*s*X) := by
  simp [test13, equalRun, A, B, C, Matrix.mul_apply, Fin.sum_univ_three]
  linear_combination (-X^2)*h

theorem null_product (X s : ℂ) (h : s^2=1) :
    test13 (equalRun X s) * test13 (equalRun (-X) s) =
      (1-X^2)^2*(1-4*X^2) := by
  rw [null_amplitude X s h, null_amplitude (-X) s h]
  linear_combination (-4*X^2*(1-X^2)^2)*h

theorem alternate_readout (X s : ℂ) :
    test12 (equalRun X s) = contrast (equalRun X s) := by
  simp [test12, contrast, equalRun, A, B, C, Matrix.mul_apply, Fin.sum_univ_three]
  ring

-- Three crossing singlet return, after cancelling the common 23 denominator.
def singlet (x y : ℝ) (s : ℝ) :=
  ((2*x*(x+y)+s)^2 + (2*x+y)^2) / (4*(1+x^2)*(1+(x+y)^2))

theorem singlet_gap (x y : ℝ) :
    singlet x y 1 - singlet x y (-1) =
      2*x*(x+y)/((1+x^2)*(1+(x+y)^2)) := by
  unfold singlet
  field_simp
  ring

-- In spatial order, track the entire weight-two subspace.
-- The letters denote 0011, 0101, 0110, 1001, 1010, 1100 in sequence.
structure Six where
  a : ℂ
  b : ℂ
  c : ℂ
  d : ℂ
  e : ℂ
  f : ℂ

def leftGate (X s r : ℂ) (v : Six) : Six :=
  ⟨(1+s*X)*v.a, v.b+X*v.d, v.c+X*v.e, v.d+X*v.b, v.e+X*v.c, (1+r*X)*v.f⟩
def midGate (X s r : ℂ) (v : Six) : Six :=
  ⟨v.a+X*v.b, v.b+X*v.a, (1+r*X)*v.c, (1+s*X)*v.d, v.e+X*v.f, v.f+X*v.e⟩
def rightGate (X s r : ℂ) (v : Six) : Six :=
  ⟨(1+r*X)*v.a, v.b+X*v.c, v.c+X*v.b, v.d+X*v.e, v.e+X*v.d, (1+s*X)*v.f⟩

def reversal (X s r : ℂ) : ℂ :=
  let v := leftGate X s r ⟨0,1,0,0,0,0⟩
  let v := midGate (2*X) s r v
  let v := rightGate (3*X) s r v
  let v := leftGate X s r v
  let v := midGate (2*X) s r v
  (leftGate X s r v).b

theorem four_amplitude (X s r : ℂ) :
    reversal X s r = 1+7*X^2+12*(s+r)*X^3+(4*s^2+12*r*s)*X^4 := by
  simp [reversal, leftGate, midGate, rightGate]
  ring

theorem mixed_amplitude (X s : ℂ) (h : s^2=1) :
    reversal X s (-s) = (1-X^2)*(1+8*X^2) := by
  rw [four_amplitude]
  linear_combination (-8*X^4)*h

theorem mixed_zero (X s : ℂ) (h : s^2=1) (d : 8*X^2 = -1) :
    reversal X s (-s) = 0 := by
  rw [mixed_amplitude X s h, d]
  ring

-- For imaginary X and a real sign, reversing X conjugates the amplitude.
theorem same_product (X s : ℂ) (h : s^2=1) :
    reversal X s s * reversal (-X) s s =
      (1-X^2)*(1+15*X^2+96*X^4-256*X^6) := by
  rw [four_amplitude, four_amplitude]
  have h4 : s^4=1 := by rw [show s^4=(s^2)^2 by ring,h]; ring
  ring_nf
  simp [h,h4]
  ring

-- z is the square of the adjacent spacing in units of pi.
def same (z : ℝ) :=
  (256*z^3 + 96*z^2 - 15*z + 1) / ((z+1)^2*(4*z+1)^2*(9*z+1))
def mixed (z : ℝ) :=
  (8*z-1)^2 / ((z+1)*(4*z+1)^2*(9*z+1))

theorem four_gap (z : ℝ) (h : 0 ≤ z) :
    same z - mixed z = 48*z^2 / ((z+1)^2*(4*z+1)*(9*z+1)) := by
  unfold same mixed
  field_simp
  ring

theorem dark_return : mixed (1/8) = 0 ∧ same (1/8) = 256/1377 := by
  norm_num [mixed, same]

end
end Rival

#print axioms Rival.constraints
#print axioms Rival.branches
#print axioms Rival.classify
#print axioms Rival.singlet_amplitude
#print axioms Rival.null_amplitude
#print axioms Rival.null_product
#print axioms Rival.alternate_readout
#print axioms Rival.singlet_gap
#print axioms Rival.four_amplitude
#print axioms Rival.mixed_amplitude
#print axioms Rival.mixed_zero
#print axioms Rival.same_product
#print axioms Rival.four_gap
#print axioms Rival.dark_return
