import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Arithmetic constraints on a finite experiment, and scalar identities
for a repeat-until-certified experiment. The signal and memory may be
flattened to a single list of terminal amplitudes. The signs and amplitudes
in the first part are already reduced in a nontrivial coefficient ring. -/

namespace Pointer351

section Reduced
variable {R I J : Type*} [CommRing R]

def liftStep [Fintype I] (M : J → I → R) (x : I → R) (j : J) := ∑ i, M j i * x i

/-- Each coherent or recorded operation intertwines signed coordinates.
The output index may include an outcome label. -/
theorem propagate [Fintype I] {M N : J → I → R} {x y s : I → R} {t : J → R}
    (gate : ∀ j i, N j i * s i = t j * M j i)
    (input : ∀ i, y i = s i * x i) (j : J) :
    liftStep N y j = t j * liftStep M x j := by
  unfold liftStep
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [input,← mul_assoc,gate,mul_assoc]

/-- The two accumulated sign factors cancel in a squared norm. -/
theorem event (s x y u v : I → R) (sq : ∀ i, s i ^ 2 = 1)
    (state : ∀ i, y i = s i * x i) (bar : ∀ i, v i = s i * u i) (A : Finset I) :
    ∑ i ∈ A, v i * y i = ∑ i ∈ A, u i * x i := by
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [state,bar]
  calc
    _ = s i ^ 2 * (u i * x i) := by ring
    _ = _ := by rw [sq,one_mul]

/-- x is the star state, u its conjugate, y the triangle state.
A signed cross overlap cannot vanish if the squared norm is one. -/
theorem overlap [Fintype I] [Nontrivial R] (s x y u : I → R) (sq : ∀ i, s i ^ 2 = 1)
    (state : ∀ i, y i = s i * x i) (total : ∑ i, u i * x i = 1) :
    ∑ i, s i * (u i * y i) ≠ 0 := by
  suffices h : ∑ i, s i * (u i * y i) = ∑ i, u i * x i by rw [h,total];exact one_ne_zero
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [state]
  calc
    _ = s i ^ 2 * (u i * x i) := by ring
    _ = _ := by rw [sq,one_mul]

end Reduced

/-- The signed overlap is bounded above by u + v where u and v are
the square roots of the two conditional error probabilities. -/
theorem error_floor (gap u v : ℝ) (ng : 0 ≤ gap) (h : gap ≤ u + v) :
    gap^2 ≤ 2 * (u^2 + v^2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (add_nonneg (ng.trans h) ng),sq_nonneg (u-v)]

def loss (a b d : ℚ) : ℚ := ((3*a+d*b)^2 + (3*b+d*a)^2)/32

theorem common_loss (a b d : ℚ) (ha : a^2=1) (hb : b^2=1) (hd : d^2=1) :
    loss a b d = (5 + 3*a*b*d)/8 := by
  unfold loss
  linear_combination ((9+d^2)/32) * ha + ((9+d^2)/32) * hb + (1/16 : ℚ) * hd

theorem opposite_zeros (a b d : ℚ) (ha : a^2=1) (hb : b^2=1) (hd : d^2=1)
    (mark : a*b*d = 1 ∨ a*b*d = -1) :
    ((1/4 - loss a b d)^2, (1 - loss a b d)^2) =
      if a*b*d = 1 then (9/16,0) else (0,9/16) := by
  rw [common_loss a b d ha hb hd]
  have e : 3*a*b*d = 3*(a*b*d) := by ring
  rcases mark with h|h <;> rw [e,h] <;> norm_num

/-- Inconclusive, two agreements, and failed restoration. -/
theorem paired (p : ℚ) :
    (1-p)^2 + p^2 + 2*p*(1-p) = 1 := by ring

/-- r is the number of additional 24-tick pairs expected from a failed
restoration. a and b start at the active and inactive test, respectively.
Only the exact first-step equations are used here. -/
theorem expected (r a b : ℚ)
    (restore : r = 1 + (1 - 126/256) * r)
    (active : a = 1 + (49/256)*b + (126/256)*r)
    (inactive : b = 1 + a) :
    18 + 24*a = 18 + 24*(561/207 : ℚ) ∧
    18 + 24*b = 18 + 24*(768/207 : ℚ) := by
  constructor <;> linarith

/-- A finite deadline always retains a positive probability of no evidence. -/
theorem survives (n : ℕ) : (0 : ℚ) < (49/256 : ℚ)^n := by
  exact pow_pos (by norm_num) n

end Pointer351
#print axioms Pointer351.propagate
#print axioms Pointer351.event
#print axioms Pointer351.overlap
#print axioms Pointer351.error_floor
#print axioms Pointer351.common_loss
#print axioms Pointer351.opposite_zeros
#print axioms Pointer351.paired
#print axioms Pointer351.expected
#print axioms Pointer351.survives
