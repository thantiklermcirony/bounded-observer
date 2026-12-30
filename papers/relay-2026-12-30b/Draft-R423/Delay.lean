import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Delay423

theorem stableLaunch (loss g2 h p e : ℝ)
    (p2 : 0 < p^2)
    (chord : 4*g2*h^2/p^2 ≤ loss)
    (twoTimes : loss ≤ 4*e) : g2*h^2 ≤ p^2*e := by
  have := (div_le_iff₀ p2).mp (chord.trans twoTimes)
  nlinarith

theorem passBand (g2 h p e dL T : ℝ) (p0 : 0 ≤ p) (t0 : 0 ≤ T)
    (power : dL ≤ p * g2 * T)
    (stable : g2 * h^2 ≤ p^2 * e) :
    dL*h^2 ≤ p^3*e*T := by
  calc
    _ ≤ p*g2*T*h^2 := mul_le_mul_of_nonneg_right power (sq_nonneg _)
    _ = (p*T)*(g2*h^2) := by ring
    _ ≤ (p*T)*(p^2*e) := mul_le_mul_of_nonneg_left stable (mul_nonneg p0 t0)
    _ = _ := by ring

theorem minimumTime (g2 p e J dL T : ℝ) (p0 : 0 < p) (j0 : 0 < J)
    (e0 : 0 < e) (t0 : 0 ≤ T) (power : dL ≤ p*g2*T)
    (stable : g2*(p/(2*J))^2 ≤ p^2*e) :
    dL / (4*p*J^2*e) ≤ T := by
  rw [div_pow, ← mul_div_assoc] at stable
  have s := (div_le_iff₀ (by positivity : 0 < (2*J)^2)).mp stable
  have s' : g2 ≤ 4*J^2*e := by
    apply le_of_mul_le_mul_left _ (by positivity : 0 < p^2)
    nlinarith
  rw [div_le_iff₀ (by positivity)]
  exact power.trans (by
    have := mul_le_mul_of_nonneg_left s' (mul_nonneg p0.le t0)
    nlinarith)

theorem lowTail (K KD q D R : ℝ) (hk : K ≤ KD + D - 1)
    (hD : D ≤ R/10) (hq : q ≤ 2*R/5 + 1)
    (near : KD ≤ q) : K ≤ R/2 := by linarith

theorem highTail (K KD q R : ℝ) (hk : KD ≤ K)
    (hq : 2*R/5 ≤ q) (near : q - 1 ≤ KD) :
    2*R/5 - 1 ≤ K := by linarith

theorem manyReaders (error first later eps h U : ℝ)
    (hfirst : first ≤ eps)
    (hlater : later ≤ 2*eps*(h*U/4)^2)
    (prob : error = first + later) :
    error ≤ (1 + 2*(h*U/4)^2)*eps := by linarith

theorem addCosts (a b t : ℝ) (ha : a ≤ t) (hb : b ≤ t) :
    (a+b)/2 ≤ t := by linarith

end Delay423

#print axioms Delay423.stableLaunch
#print axioms Delay423.passBand
#print axioms Delay423.minimumTime
#print axioms Delay423.lowTail
#print axioms Delay423.highTail
#print axioms Delay423.manyReaders
#print axioms Delay423.addCosts
