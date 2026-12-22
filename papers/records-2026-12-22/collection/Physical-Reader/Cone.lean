import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
namespace Cone

theorem center (a b x : ℝ) : (a+b)/2 ≤ max (a+x) (b-x) := by
  have h := le_max_left (a+x) (b-x)
  have k := le_max_right (a+x) (b-x)
  linarith

theorem center_at (a b : ℝ) :
    max (a+(b-a)/2) (b-(b-a)/2) = (a+b)/2 := by
  have h : a+(b-a)/2 = (a+b)/2 := by ring
  have k : b-(b-a)/2 = (a+b)/2 := by ring
  rw [h,k,max_self]

theorem reserve (d u c : ℝ) (bound : c ≤ u^2+2*u*d+d^2) :
    c ≤ (u+d)^2 := by linarith

theorem need (d u w : ℝ) (hd : 0 ≤ d) (hu : 0 ≤ u)
    (bound : w^2 ≤ (u+d)^2) : (max 0 (w-u))^2 ≤ d^2 := by
  have h : w ≤ u+d := by nlinarith
  have k : max 0 (w-u) ≤ d := max_le hd (by linarith)
  gcongr

theorem redesign (v e : ℝ) (hv : (978 : ℝ)/1000 ≤ v)
    (he : e ≤ (134 : ℝ)/1000 * (85 / 100)) :
    (73 : ℝ)/100 / (v-e) ≤ 85/100 ∧
    ((73 : ℝ)/100)*(134/1000)/(v-e)^2 ≤ 14/100 := by
  have hp : (864 : ℝ)/1000 ≤ v-e := by linarith
  constructor
  · rw [div_le_iff₀ (by linarith : 0 < v-e)]
    linarith
  · have h : ((864 : ℝ)/1000)^2 ≤ (v-e)^2 := by gcongr
    rw [div_le_iff₀ (by linarith : 0 < (v-e)^2)]
    linarith

theorem contrast (D A H w : ℝ) (hH : 0 < H)
    (x : ℝ) (hx : D ≤ A+2*x) (hc : x^2 ≤ H*w) :
    (max 0 (D-A))^2/(4*H) ≤ w := by
  rw [div_le_iff₀ (by linarith : 0 < 4*H)]
  rcases le_total (D-A) 0 with h|h
  · rw [max_eq_left h]
    nlinarith
  · rw [max_eq_right h]
    have h' : (D-A)^2 ≤ (2*x)^2 := by gcongr; linarith
    nlinarith

#print axioms center
#print axioms center_at
#print axioms reserve
#print axioms need
#print axioms redesign
#print axioms contrast

end Cone
