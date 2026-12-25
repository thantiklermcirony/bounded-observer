import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Blind
noncomputable section

-- Entries are sines and cosines of three half-cell angles.
theorem matching (a b c d e f s t : ℝ) (unit : t^2+s^2=1) :
    (t*(a*f+b*e))*(t*(e*d+f*c)) - (-s*(e*f+f*e))*(s*(a*d+b*c)) =
    (a*f+b*e)*(e*d+f*c)-s^2*(a*f-b*e)*(c*f-d*e) := by
  calc
    _ = (t^2+s^2)*(a*f+b*e)*(e*d+f*c)-s^2*(a*f-b*e)*(c*f-d*e) := by ring
    _ = _ := by rw [unit,one_mul]

theorem projector (s t x y : ℝ) (unit : t^2+s^2=1) :
    (s^2*x+s*t*y)^2+(s*t*x-s^2*y)^2 = s^2*(x^2+y^2) := by
  calc
    _ = (t^2+s^2)*(s^2*(x^2+y^2)) := by ring
    _ = _ := by rw [unit,one_mul]

theorem baseline (s a b : ℝ) (hs : s^2 < 1) (ha : 0 < a) (hb : 0 < b) :
    0 < a*b-s^2*a*b := by
  linarith [mul_pos (sub_pos.mpr hs) (mul_pos ha hb)]

theorem avoided (s a b x : ℝ) (hs : 0 < s) (ha : 0 < a) (hb : 0 < b) :
    x*0-s^2*a*b < 0 := by
  rw [mul_zero,zero_sub]
  exact neg_neg_of_pos (mul_pos (mul_pos (pow_pos hs _) ha) hb)

theorem split (s b x : ℝ) : x*x-s^2*b*b = (x-s*b)*(x+s*b) := by ring

theorem lowerBranch (q a b u v : ℝ) (hq : 0 < q) (ha : 0 < a)
    (hu : 0 < u) (h : u*v = q*a*b) (hm : b ≤ 2*u) :
    v ≤ 2*q*a := by
  apply le_of_mul_le_mul_left _ hu
  linarith [mul_le_mul_of_nonneg_left hm (mul_pos hq ha).le]

theorem displacement (L E₀ E₁ E₂ E : ℝ) (hl : 0 < L) (he : E ≤ E₁)
    (h1 : L*(E₁-E₀) ≤ 1.01) (h2 : 1.99 ≤ L*(E₂-E₀)) :
    0.98 ≤ L*(E₂-E) := by
  linarith [mul_le_mul_of_nonneg_left he hl.le]

theorem overlap (z d : ℝ) (h : d^2 + z^2 ≤ 1) :
    d^2 ≤ 2*(1-z) := by
  nlinarith [sq_nonneg (1-z)]

theorem budget (s d z B : ℝ) (hs : 0 < s) (h : d^2 ≤ 2*(1-z))
    (hb : 1-z ≤ s*B) : d^2/(2*s) ≤ B := by
  apply (div_le_iff₀ (by linarith : 0 < 2*s)).mpr
  linarith

theorem dwell (s d z L T : ℝ) (hs : 0 < s) (hl : 0 < L)
    (h : d^2 ≤ 2*(1-z)) (hb : L*(1-z) ≤ s*5*T) :
    L*d^2/(10*s) ≤ T := by
  apply (div_le_iff₀ (by linarith : 0 < 10*s)).mpr
  linarith [mul_le_mul_of_nonneg_left h hl.le]

theorem portWeight (L a m : ℝ) (hl : 0 < L) (hm : 0 < m)
    (h1 : 0.49*L ≤ m) (h2 : a ≤ 1.01) :
    a/m ≤ 3/L := by
  apply (div_le_div_iff₀ hm hl).mpr
  linarith [mul_le_mul_of_nonneg_right h2 hl.le]

theorem slope (r u : ℝ) (hr : 0.70 < r) (hR : r < 0.72)
    (hu : 0.64 < u) (hU : u < 0.661) :
    0.87 < u/r ∧ u/r < 0.96 := by
  constructor
  · apply (lt_div_iff₀ (by linarith : 0 < r)).mpr
    linarith
  · apply (div_lt_iff₀ (by linarith : 0 < r)).mpr
    linarith

theorem resonance (w₁ w₂ u v : ℝ)
    (hu : 0.87 < w₁) (hv : w₁ < 0.96)
    (hs : 0.87 < w₂) (ht : w₂ < 0.96)
    (h1 : u < 22/7) (h2 : 0 < u) (h3 : v=(w₁+w₂)*u/4) :
    0 ≤ u/2-v ∧ u/2-v < 0.205 := by
  have hn := mul_pos h2 (by linarith : 0 < 2-w₁-w₂)
  have hp := mul_lt_mul_of_pos_right (by linarith : 2-w₁-w₂ < 0.26) h2
  constructor <;> linarith

theorem leakage (r x L s : ℝ) (hl : 1 ≤ L) (hs : 0 < s) (hc : s*L ≤ 1/100)
    (hr : r ≤ 14*s^2*L) (hx : 0 ≤ x) (ht : x ≤ 0.205+s+2*r) :
    x^2 < 0.05 := by
  have a : s ≤ 1/100 := by nlinarith
  have b : s^2*L ≤ 1/10000 := by
    linarith [mul_le_mul_of_nonneg_left hc hs.le]
  have c : x < 0.22 := by linarith
  nlinarith

theorem residence (p r L s : ℝ) (hl : 0 < L) (hs : 0 < s) (hc : s*L ≤ 1/100)
    (h1 : p^2*L ≤ 6) (h2 : r^2 ≤ 62*s^2*L) :
    (p+r)^2 * L < 7 := by
  have hr' : r^2*L ≤ 0.0062 := by
    have hsq : (s*L)^2 ≤ 0.0001 := by nlinarith [mul_pos hs hl]
    linarith [mul_le_mul_of_nonneg_right h2 hl.le]
  have hsq := mul_nonneg (sq_nonneg (p-20*r)) hl.le
  linarith

end
end Blind

#print axioms Blind.matching
#print axioms Blind.projector
#print axioms Blind.baseline
#print axioms Blind.avoided
#print axioms Blind.split
#print axioms Blind.lowerBranch
#print axioms Blind.displacement
#print axioms Blind.overlap
#print axioms Blind.budget
#print axioms Blind.dwell
#print axioms Blind.portWeight
#print axioms Blind.slope
#print axioms Blind.resonance
#print axioms Blind.leakage
#print axioms Blind.residence
