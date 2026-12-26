import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Endpoint220

theorem mixture {p q a b : ℝ} (h : p+q ≠ 0) :
    p*a^2+q*b^2-(p*a+q*b)^2/(p+q)=p*q/(p+q)*(a-b)^2 := by
  field_simp
  ring

theorem variation (m d j : ℝ) :
    -(4*d-5*m)*j=j*(5*m-4*d) := by ring

-- The derivative symbols W2 and the scaling 12*c^4 are supplied by the chain rule.
theorem scaling (x c W W2 : ℝ) (hc : c ≠ 0) :
    2*(12*c^4*W2)-(12*c^2*W)^2=6*c^5*(5-4*x) ↔
    W2=6*W^2+c*(5/4-x) := by
  have h : 2*(12*c^4*W2)-(12*c^2*W)^2-6*c^5*(5-4*x) =
      24*c^4*(W2-(6*W^2+c*(5/4-x))) := by ring
  have hn : 24*c^4 ≠ 0 := by positivity
  rw [← sub_eq_zero, h, mul_eq_zero, or_iff_right hn, sub_eq_zero]

theorem dual_square (g h f : ℝ) :
    f*h^2-(2*g*(f*h)-f*g^2)=f*(h-g)^2 := by ring

theorem trial_bound {cost a b mass mean error : ℝ}
    (hm : mass=1) (hu : mean=1) (h : cost-(a*mass+b*mean)=error)
    (he : 0 ≤ error) : a+b ≤ cost := by
  rw [hm,hu] at h
  linarith

theorem upper {α : Type} (test : α → ℝ) {J L : ℝ}
    (approx : ∀ ε : ℝ, 0 < ε → ∃ a, test a < J+ε)
    (dual : ∀ a, L ≤ test a) : L ≤ J := by
  by_contra! h
  obtain ⟨a,ha⟩ := approx ((L-J)/2) (by linarith)
  linarith [dual a]

-- Conditional extremality theorem. The analytic inputs are parameters.
theorem farthest {α : Type} (test : α → ℝ) (regular : ℝ → Prop) {J z : ℝ}
    (approx : ∀ ε : ℝ, 0 < ε → ∃ a, test a < J+ε)
    (dual : ∀ t, 0 < t → regular t → ∀ a, 6*(4*t/5)^5 ≤ test a)
    (attained : regular z) (hz : 0 < z) (h : 6*(4*z/5)^5=J) :
    regular z ∧ ∀ t, regular t → t ≤ z := by
  refine ⟨attained, ?_⟩
  intro t ht
  by_contra! htz
  have hm := upper test approx (dual t (by linarith) ht)
  have hp := pow_lt_pow_left₀ (show 4*z/5 < 4*t/5 by linarith)
    (show 0 ≤ 4*z/5 by linarith) (by decide : (5 : ℕ) ≠ 0)
  linarith only [hp,hm,h]

theorem interval {J z : ℝ} (hz : 0 < z) (h : 6*(4*z/5)^5=J)
    (hl : 47789/100 ≤ J) (hr : J < 47791/100) :
    300016/100000 < z ∧ z < 300020/100000 := by
  constructor
  · by_contra! h0
    have hp := pow_le_pow_left₀ (show 0 ≤ 4*z/5 by linarith)
      (show 4*z/5 ≤ 4*(300016/100000)/5 by linarith) 5
    linarith only [hp,h,hl]
  · by_contra! h0
    have hp := pow_le_pow_left₀ (show (0 : ℝ) ≤ 4*(300020/100000)/5 by norm_num)
      (show 4*(300020/100000)/5 ≤ 4*z/5 by linarith) 5
    linarith only [hp,h,hr]

end Endpoint220

#print axioms Endpoint220.mixture
#print axioms Endpoint220.variation
#print axioms Endpoint220.scaling
#print axioms Endpoint220.dual_square
#print axioms Endpoint220.trial_bound
#print axioms Endpoint220.upper
#print axioms Endpoint220.farthest
#print axioms Endpoint220.interval
