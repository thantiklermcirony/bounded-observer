import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Transfer210

-- a,b at k,2k with common drift u(k) and D(k)=A(k,k)-u(k)^2.
theorem eliminate {m a b u D : ℝ}
    (one : a^2 - 2*u*a = m^2 + D)
    (two : b^2 - 4*u*b = m^2 + 4*D) :
    4 * (2*a-b)*u = 4*a^2 - 3*m^2 - b^2 := by
  nlinarith only [one,two]

-- Rounded outward from Table 6, KS, three printed errors and half a last digit.
theorem drift_lower {m a b u D : ℝ}
    (hm : 0 ≤ m ∧ m ≤ 0.536)
    (ha : 0.745 ≤ a ∧ a ≤ 0.750)
    (hb : 1.082 ≤ b ∧ b ≤ 1.103)
    (one : a^2 - 2*u*a = m^2 + D)
    (two : b^2 - 4*u*b = m^2 + 4*D) : 0.08 < u := by
  have eq := eliminate one two
  have low : 0.745^2 ≤ a^2 := by nlinarith [ha.1]
  have hi : m^2 ≤ 0.536^2 := by nlinarith [hm.1,hm.2]
  have hi' : b^2 ≤ 1.103^2 := by nlinarith [hb.1,hb.2]
  by_contra! h
  have z := mul_le_mul_of_nonneg_left h (show 0 ≤ 4*(2*a-b) by linarith [ha.1,hb.2])
  nlinarith only [eq,low,hi,hi',z,ha.2,hb.1]

-- The second species cannot share this quadratic form, even with drift free to vary.
theorem ks_incompatible {m a b r x u D : ℝ}
    (hm : 0 ≤ m ∧ m ≤ 0.536)
    (ha : 0.745 ≤ a ∧ a ≤ 0.750)
    (hb : 1.082 ≤ b ∧ b ≤ 1.103)
    (hr : 1.220 ≤ r) (hx : 1.258 ≤ x ∧ x ≤ 1.338)
    (one : a^2 - 2*u*a = m^2 + D)
    (two : b^2 - 4*u*b = m^2 + 4*D)
    (rho : x^2 - 2*u*x = r^2 + D) : False := by
  have hu := drift_lower hm ha hb one two
  have h1 : 2 * 0.08 * (1.258 - 0.750) ≤ 2*u*(x-a) := by
    have h2 : 1.258 - 0.750 ≤ x-a := by linarith [ha.2,hx.1]
    exact mul_le_mul (by linarith only [hu]) h2 (by norm_num) (by linarith only [hu])
  have ma : m^2 ≤ 0.536^2 := by nlinarith [hm.1,hm.2]
  have aa : 0.745^2 ≤ a^2 := by nlinarith [ha.1]
  have rr : 1.220^2 ≤ r^2 := by nlinarith
  have xx : x^2 ≤ 1.338^2 := by nlinarith [hx.1,hx.2]
  nlinarith only [one,rho,h1,ma,aa,rr,xx]

end Transfer210

#print axioms Transfer210.eliminate
#print axioms Transfer210.drift_lower
#print axioms Transfer210.ks_incompatible
