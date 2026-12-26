import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Witness

-- Opposite momenta remove any fixed drift.
theorem paired {x d y z a b e : ℝ}
    (ya : y ≤ a) (za : z ≤ a) (yb : b ≤ y) (zb : b ≤ z)
    (yp : x+d ≤ y+e) (zp : x-d ≤ z+e) (ym : y-e ≤ x+d) (zm : z-e ≤ x-d) :
    b-e ≤ x ∧ x ≤ a+e := by
  constructor <;> linarith

theorem upper {m q p x u : ℝ} (hm : 0 ≤ m) (hx : 0 ≤ x)
    (energy : (m+x)^2 = m^2+q*p^2) (bound : x ≤ u) :
    q*p^2 ≤ u^2+2*u*m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr bound) (show 0 ≤ u+x+2*m by linarith)]

theorem lower {m q p x l : ℝ} (hm : 0 ≤ m) (hl : 0 ≤ l)
    (energy : (m+x)^2 = m^2+q*p^2) (bound : l ≤ x) :
    l^2+2*l*m ≤ q*p^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr bound) (show 0 ≤ x+l+2*m by linarith)]

def Fits (m q p x : ℝ) : Prop := 0 ≤ x ∧ (m+x)^2 = m^2+q*p^2

theorem moderate {m q x y z : ℝ} (hm : 0 ≤ m)
    (a : Fits m q 0.51 x) (b : Fits m q 1.075 y) (c : Fits m q 1.58 z)
    (lo : x ≤ 0.0775+0.0002) (mid : 0.33462-0.0002 ≤ y)
    (hi : z ≤ 0.69127+0.0002) : False := by
  have h1 := upper hm a.1 a.2 lo
  have h2 := lower hm (by norm_num : (0:ℝ) ≤ 0.33462-0.0002) b.2 mid
  have h3 := upper hm c.1 c.2 hi
  linarith only [h1,h2,h3]

theorem wide {m q x y z : ℝ} (hm : 0 ≤ m)
    (a : Fits m q 1 x) (b : Fits m q 4 y) (c : Fits m q 24 z)
    (lo : x ≤ 0.3056+0.02) (mid : 2.995-0.02 ≤ y)
    (hi : z ≤ 24.005+0.02) : False := by
  have h1 := upper hm a.1 a.2 lo
  have h2 := lower hm (by norm_num : (0:ℝ) ≤ 2.995-0.02) b.2 mid
  have h3 := upper hm c.1 c.2 hi
  linarith only [h1,h2,h3]

theorem fourth {M K m : ℝ} (hM : 0 < M) (hK : 0 ≤ K)
    (rest : m = M+2*K/3) : K/5 < 3*m/8 := by
  linarith

theorem budget {P v M S D E F : ℝ} (stationary : P = M*v + D)
    (legendre : E = v*P-(M*v^2/2+S)) (field : v*D-S = F) :
    E = M*v^2/2+F := by
  rw [legendre,stationary,← field]
  ring

noncomputable def dual (p b h : ℝ) := p*b-(b^2+1-(1-b^2)*h)/2
noncomputable def shift (b h : ℝ) := b+((1+b^2)*h-1)/(2*b)
noncomputable def trial (p b h : ℝ) := dual p b h + (p-shift b h)^2/2 + 0.00005*h

theorem test {m q x y z a b c : ℝ} (hm : 0 ≤ m)
    (ha : 1.031732 ≤ a ∧ a ≤ 1.031733)
    (hb : 1.155245 ≤ b)
    (hc : 1.373265 ≤ c ∧ c ≤ 1.373266)
    (f : Fits m q 0.51 x) (g : Fits m q 1.075 y) (h : Fits m q 1.58 z)
    (lo : x ≤ trial 0.51 0.3 a + 0.0002)
    (mid : dual 1.075 0.6 b - 0.00005 - 0.0002 ≤ y)
    (hi : z ≤ trial 1.58 0.8 c + 0.0002) : False := by
  apply moderate hm f g h
  · unfold trial dual shift at lo
    norm_num at lo
    linarith only [lo, ha.2, mul_nonneg (sub_nonneg.mpr ha.1) (sub_nonneg.mpr ha.2)]
  · unfold dual at mid
    linarith only [mid, hb]
  · unfold trial dual shift at hi
    norm_num at hi
    linarith only [hi, hc.2, mul_nonneg (sub_nonneg.mpr hc.1) (sub_nonneg.mpr hc.2)]

#print axioms paired
#print axioms upper
#print axioms lower
#print axioms moderate
#print axioms wide
#print axioms fourth
#print axioms budget
#print axioms test
end Witness
