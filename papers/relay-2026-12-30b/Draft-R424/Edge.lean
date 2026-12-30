import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Edge424

noncomputable def low (a k z : ℝ) := k*a - z/a
noncomputable def high (b k z : ℝ) := z/b-k*b

theorem balance (a b k : ℝ) (ha : 0 < a) (hb : 0 < b) :
    low a k (k*a*b) = k*(a-b) ∧ high b k (k*a*b) = k*(a-b) := by
  have ea : k*a*b/a = k*b := (div_eq_iff ha.ne').mpr (by ring)
  have eb : k*a*b/b = k*a := (div_eq_iff hb.ne').mpr (by ring)
  unfold low high
  rw [ea, eb]
  constructor <;> ring

theorem lowDecreases (a k x y : ℝ) (ha : 0 < a) (h : x ≤ y) :
    low a k y ≤ low a k x :=
  sub_le_sub_left (div_le_div_of_nonneg_right h ha.le) _

theorem highIncreases (b k x y : ℝ) (hb : 0 < b) (h : x ≤ y) :
    high b k x ≤ high b k y :=
  by
    unfold high
    have := div_le_div_of_nonneg_right h hb.le
    linarith

theorem optimum (a b k z : ℝ) (ha : 0 < a) (hb : 0 < b) :
    min (low a k z) (high b k z) ≤ k*(a-b) := by
  obtain ⟨ea,eb⟩ := balance a b k ha hb
  rcases le_total (k*a*b) z with h|h
  · exact (min_le_left _ _).trans ((lowDecreases _ _ _ _ ha h).trans ea.le)
  · exact (min_le_right _ _).trans ((highIncreases _ _ _ _ hb h).trans eb.le)

theorem constrained (a b k z d : ℝ) (ha : 0 < a) (hb : 0 < b) (hd : d ≤ z) :
    min (low a k z) (high b k z) ≤
    min (low a k (max d (k*a*b))) (high b k (max d (k*a*b))) := by
  obtain ⟨ea,eb⟩ := balance a b k ha hb
  rcases le_total d (k*a*b) with h|h
  · rw [max_eq_right h, ea, eb, min_self]
    exact optimum _ _ _ _ ha hb
  · rw [max_eq_left h]
    apply le_min
    · exact (min_le_left _ _).trans (lowDecreases _ _ _ _ ha hd)
    · exact (optimum _ _ _ _ ha hb).trans (eb.ge.trans (highIncreases _ _ _ _ hb h))

end Edge424

#print axioms Edge424.balance
#print axioms Edge424.lowDecreases
#print axioms Edge424.highIncreases
#print axioms Edge424.optimum
#print axioms Edge424.constrained
