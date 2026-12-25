import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Triangle
noncomputable section

def ratio (ab ac bc w : ℝ) := ac*bc/(ab*w^2)

theorem cancel (a b c k v : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hk : k ≠ 0) (hv : v ≠ 0) :
    ratio (k*a*b) (k*a*c) (k*b*c) (v*c) = k/v^2 := by
  unfold ratio
  field_simp

theorem logarithm (scale h J t : ℝ)
    (hs : scale ≠ 0) (hh : h ≠ 0) (ht : t ≠ 0) :
    (J*scale*h^2/t^2)/(scale*h/t)^2 = J/scale := by
  field_simp

theorem root_changes (J s t : ℝ)
    (hj : J ≠ 0) (hs : s ≠ 0) (ht : t ≠ 0) (hne : s ≠ t) :
    J/s ≠ J/t := by
  intro h
  apply hne
  field_simp at h
  linarith

theorem matching (ab ac bc w k v a b c : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hk : k ≠ 0)
    (p : ab = k*a*b) (q : ac = k*a*c) (r : bc = k*b*c) :
    w^2 = (v*c)^2 ↔ ac*bc*v^2 = ab*w^2*k := by
  rw [p,q,r]
  constructor
  · intro h
    rw [h]
    ring
  · intro h
    apply mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (mul_ne_zero hk ha) hb) hk)
    linear_combination -h

theorem counterfeit (ab ac bc w k v c : ℝ) (hab : ab ≠ 0)
    (hc : c ≠ 0) (hk : k ≠ 0) (hv : v ≠ 0) (sq : c^2 = ac*bc/(k*ab)) :
    let a := ac/(k*c)
    let b := bc/(k*c)
    let gain := w/(v*c)
    k*a*b = ab ∧ k*a*c = ac ∧ k*b*c = bc ∧ gain*v*c = w := by
  dsimp
  have h := (eq_div_iff (mul_ne_zero hk hab)).mp sq
  refine ⟨?_,?_,?_,?_⟩
  · field_simp
    linarith
  · field_simp
  · field_simp
  · field_simp

end
end Triangle

#print axioms Triangle.cancel
#print axioms Triangle.logarithm
#print axioms Triangle.root_changes
#print axioms Triangle.matching
#print axioms Triangle.counterfeit
