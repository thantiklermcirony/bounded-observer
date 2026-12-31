import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside521.Delay

/-- Evaluate the signed moment. A true bit marks the sign whose value enters
the product, false means summing over both signs at this step. -/
def pulse (r : ℕ) (g : ℝ) : List Bool → Option ℕ → ℝ
  | [], none => 1
  | [], some _ => 0
  | false :: w, none => pulse r g w none
  | true :: w, none => g * pulse r g w (some 1)
  | false :: w, some j =>
      if j+1 < r then g * pulse r g w (some (j+1)) else 0
  | true :: w, some j => g^(r-j) * pulse r g w none

/-- Static paired signs. A completed pair pays b. -/
def pair (b : ℝ) : List Bool → Bool → ℝ
  | [], false => 1
  | [], true => 0
  | false :: w, s => pair b w s
  | true :: w, false => pair b w true
  | true :: w, true => b * pair b w false

theorem short (r : ℕ) (g : ℝ) (w : List Bool) :
    (w.length ≤ r → pulse r g w none = pair (g^r) w false) ∧
    (∀ j : ℕ, w.length + j ≤ r →
      g^j * pulse r g w (some j) = pair (g^r) w true) := by
  induction w with
  | nil => simp [pulse, pair]
  | cons i w ih =>
    simp only [List.length_cons]
    cases i
    · constructor
      · intro h
        exact ih.1 (by omega)
      · intro j h
        rw [pulse, pair]
        split
        · rw [← mul_assoc, ← pow_succ]
          exact ih.2 _ (by omega)
        · have hw : w.length = 0 := by omega
          rw [List.length_eq_zero_iff.mp hw]
          simp [pair]
    · constructor
      · intro h
        simpa only [pulse, pair, pow_one] using ih.2 1 (by omega)
      · intro j h
        rw [pulse, pair, ← mul_assoc, ← pow_add, Nat.add_sub_of_le (show j ≤ r by omega),
          ih.1 (by omega)]

theorem allMasks (r : ℕ) (g : ℝ) (w : List Bool) (hw : w.length ≤ r) :
    pulse r g w none = pair (g^r) w false := by
  exact (short r g w).1 hw

theorem cut (r : ℕ) (g : ℝ) (k j : ℕ) (hj : k+j = r) (hk : 0 < k) :
    pulse r g (List.replicate k false ++ [true]) (some j) = 0 := by
  induction k generalizing j with
  | zero => omega
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append, pulse]
    split
    · rw [ih (j+1) (by omega) (by omega), mul_zero]
    · rfl

theorem staticGap (b : ℝ) (k : ℕ) :
    pair b (List.replicate k false ++ [true]) true = b := by
  induction k with
  | zero => simp [pair]
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append, pair, ih]

theorem endpoints (r : ℕ) (g : ℝ) (hr : 2 ≤ r) :
    pulse r g (true :: (List.replicate (r-1) false ++ [true])) none = 0 ∧
    pair (g^r) (true :: (List.replicate (r-1) false ++ [true])) false = g^r := by
  constructor
  · rw [pulse, cut r g (r-1) 1 (by omega) (by omega), mul_zero]
  · rw [pair, staticGap]

theorem separates (r : ℕ) (g : ℝ) (hr : 2 ≤ r) (hg : 0 < g) :
    pulse r g (true :: (List.replicate (r-2) false ++ [true])) none >
    pulse r g (true :: (List.replicate (r-1) false ++ [true])) none := by
  rw [allMasks r g _ (by simp; omega), pair, staticGap, (endpoints r g hr).1]
  exact pow_pos hg r

theorem qubit :
    (1 + (1 / 3 : ℝ)^4)/2 - 1/2 = 1/162 := by
  norm_num

end Inside521.Delay

#print axioms Inside521.Delay.short
#print axioms Inside521.Delay.allMasks
#print axioms Inside521.Delay.cut
#print axioms Inside521.Delay.staticGap
#print axioms Inside521.Delay.endpoints
#print axioms Inside521.Delay.separates
#print axioms Inside521.Delay.qubit
