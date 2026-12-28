import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! An orientation record forced by a negative square.
Boolean false is an ordinary link and true a reversed link.
e is relative error on expectations, twice sqrt 3 times probability error.
The lower bound for each favourable sector follows from the signed-channel
argument in R358. Here we formalize the joined scalar and parity step. -/
namespace Record359

theorem opposite (a b c d x y z w : Bool)
    (odd : xor (xor a b) (xor c d) = true)
    (first : Bool) (second : Bool)
    (r₁ : x = xor a first) (r₂ : y = xor b first)
    (r₃ : z = xor c second) (r₄ : w = xor d second) :
    x ≠ z ∨ y ≠ w := by
  subst x
  subst y
  subst z
  subst w
  revert odd
  cases first <;> cases second <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem weight {e t v good : ℝ} (corner : 9*(1-e) ≤ v)
    (matrix : v ≤ 3*t) (bell : t ≤ 1+2*good) : 1-3*e/2 ≤ good := by
  linarith

theorem distinguish {e p r : ℝ} (a : 1-3*e/2 ≤ p)
    (b : 1-3*e/2 ≤ 1-r) :
    1-3*e ≤ p-r ∧ 1-3*e/2 ≤ (p+1-r)/2 := by
  constructor <;> linarith

theorem no_record {e p r : ℝ} (a : 1-3*e/2 ≤ p)
    (b : 1-3*e/2 ≤ 1-r) (same : p = r) : 1/3 ≤ e := by
  linarith

theorem perfect {p r : ℝ} (a : 1 ≤ p) (b : 1 ≤ 1-r)
    (u : p ≤ 1) (v : 0 ≤ r) : p=1 ∧ r=0 := by
  constructor <;> linarith

theorem every_input {e hi lo : ℝ} (upper : hi ≤ 1)
    (center : 1-3*e/2 ≤ (hi+lo)/2) : 1-3*e ≤ lo := by linarith

theorem matched {e : ℝ} (he : 0 ≤ e) (small : e ≤ 1/3) :
    let p := 1-3*e/2
    1/2 ≤ p ∧ p ≤ 1 ∧ p+(1-p)/3=1-e ∧ p-(1-p)=1-3*e := by
  dsimp
  exact ⟨by linarith,by linarith,by ring,by ring⟩

theorem odds {d c k a : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1)
    (top : a ≤ c*d) (bottom : k*(1-d) ≤ 1-a) :
    a*k*(1-d) ≤ c*d*(1-a) := by
  nlinarith only [mul_le_mul_of_nonneg_left bottom ha,
    mul_le_mul_of_nonneg_right top (sub_nonneg.mpr hb)]

end Record359

#print axioms Record359.opposite
#print axioms Record359.weight
#print axioms Record359.distinguish
#print axioms Record359.no_record
#print axioms Record359.perfect
#print axioms Record359.every_input
#print axioms Record359.matched
#print axioms Record359.odds
