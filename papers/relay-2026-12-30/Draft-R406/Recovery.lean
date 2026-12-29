import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Return406

theorem leadingPopulation (p w a : ℝ) (hi : 1/2 < p) (hw : p ≤ w) (hu : w ≤ 1)
    (mixture : p ≤ w*a+(1-w)*(1-a)) : p ≤ a := by
  have h : 1/2 < a := by
    by_contra! ha
    nlinarith [mul_nonneg (show 0 ≤ w-1/2 by linarith) (show 0 ≤ 1/2-a by linarith)]
  nlinarith [mul_nonneg (show 0 ≤ 1-w by linarith) (show 0 ≤ 2*a-1 by linarith)]

theorem singularLoss (s c : ℝ) (low : c ≤ s) (high : s ≤ 1) :
    (1+c)*(1-s) ≤ 1-s^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr low) (sub_nonneg.mpr high)]

theorem projectionImprovement (u v c l b : ℝ) (hu : c ≤ u) (hv : c ≤ v)
    (hu1 : u ≤ 1) (hv1 : v ≤ 1) (hc : 0 ≤ c)
    (err : 4*((1-u^2)+(1-v^2)) ≤ l^2)
    (target : b^2*(1+c) = 2*l^2) :
    8*((1-u)+(1-v)) ≤ b^2 := by
  have h : (1+c)*(8*((1-u)+(1-v))-b^2) ≤ 0 := by
    linarith [singularLoss u c hu hu1, singularLoss v c hv hv1]
  by_contra! hn
  have hh := mul_pos (show 0 < 1+c by linarith) (sub_pos.mpr hn)
  linarith

theorem mixturePass (p w q total cost : ℝ) (hq : 0 ≤ q) (hp : 0 ≤ p)
    (hw : p ≤ w) (ht : w*q ≤ total) (hm : 1-cost ≤ q) :
    p*(1-cost) ≤ total :=
  le_trans (mul_le_mul_of_nonneg_left hm hp)
    (le_trans (mul_le_mul_of_nonneg_right hw hq) ht)

theorem coarseParity (same diff : ℝ) (mass : same+diff=1) (sign : same-diff=1/4) :
    same=5/8 := by linarith

theorem twoStage (p p0 first second joint level : ℝ) (hf : joint ≤ first)
    (hs : joint ≤ second) (a : p < p0 → first ≤ level)
    (b : p0 ≤ p → second ≤ level) : joint ≤ level := by
  rcases lt_or_ge p p0 with h | h
  · exact le_trans hf (a h)
  · exact le_trans hs (b h)

end Return406

#print axioms Return406.leadingPopulation
#print axioms Return406.singularLoss
#print axioms Return406.projectionImprovement
#print axioms Return406.mixturePass
#print axioms Return406.coarseParity
#print axioms Return406.twoStage
