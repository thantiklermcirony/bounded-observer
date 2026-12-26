import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum

namespace Echo218

-- Diagonal response of the two coupled fields.
theorem first_visit (a b g : ℝ) (ha : a ≠ 0) (h : a*b-g^2 ≠ 0) :
    b/(a*b-g^2) - 1/a = g^2/(a*(a*b-g^2)) := by
  have hh : b*a-g^2 ≠ 0 := by rwa [mul_comm b a]
  field_simp [hh,h]
  ring

theorem sign_unknown (a b g : ℝ) : b/(a*b-(-g)^2)=b/(a*b-g^2) := by
  rw [neg_sq]

theorem cubic (t b r : ℝ) (hb : b ≠ 0) (ht : t ≠ 0) (hr : r ≠ 0) :
    t^2*(b-r/t)^3/(b*(r/t))=b^2*(t-r/b)^3/r := by
  field_simp

theorem precursor {d L G : ℝ} (hd : d ≤ 3/4) (hl : 0 < L)
    (h : (1-d/4)*L ≤ G) : 13/16*L ≤ G ∧ 0<G := by
  have hp := mul_le_mul_of_nonneg_right hd hl.le
  constructor <;> linarith

theorem remainder {c C ρ : ℝ} (hc : 0 < c) (hu : 0 < C) (hr : ρ < 1)
    (small : ρ ≤ c/(2*C+c)) : C*ρ/(1-ρ) ≤ c/2 := by
  have hs := (le_div_iff₀ (show 0 < 2*C+c by linarith)).mp small
  apply (div_le_iff₀ (show 0 < 1-ρ by linarith)).mpr
  linarith

theorem received {a r c h : ℝ} (ha : c*h ≤ a) (hr : -(c/2)*h ≤ r) :
    (c/2)*h ≤ a+r := by linarith

theorem decision {a r d : ℝ} (ha : d ≤ a) (hr : -d < r) : 0 < a+r := by
  linarith

theorem kinetic (x y b : ℝ) :
    x^2+y^2+2*b*x*y=(x+b*y)^2+(1-b^2)*y^2 := by ring

end Echo218

#print axioms Echo218.first_visit
#print axioms Echo218.sign_unknown
#print axioms Echo218.cubic
#print axioms Echo218.precursor
#print axioms Echo218.remainder
#print axioms Echo218.received
#print axioms Echo218.decision
#print axioms Echo218.kinetic
