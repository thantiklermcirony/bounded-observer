import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Supply424

theorem insertion (count rank count' rank' : ℝ)
    (hc : count ≤ count') (hu : count' ≤ count+1)
    (hr : rank' = rank+1) :
    count-rank-1 ≤ count'-rank' ∧ count'-rank' ≤ count-rank := by
  constructor <;> linarith

theorem lowSignal (m Q B N edits : ℝ) (size : 100 ≤ m)
    (q : (2/3-1/16)*m ≤ Q) (b : B ≤ (41/100 + 1/16)*m)
    (n : N ≤ m/10) (e : edits ≤ m/100) :
    0 < Q-N-B-1-edits := by linarith

theorem highSignal (m Q B N edits : ℝ) (size : 100 ≤ m)
    (q : Q ≤ (1/5+1/16)*m) (b : (2/5 - 1/16)*m ≤ B)
    (n : 0 ≤ N) (e : edits ≤ m/100) :
    Q-N-B+edits < 0 := by linarith

theorem reciprocalFailure (p e u v : ℝ) (hp : 0 < p) (hu : p*(1-e) ≤ u)
    (hv : v ≤ e) (he : u = v) : p/(1+p) ≤ e := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith

theorem entropyCost (p e L H cost : ℝ) (hp : 1/4 ≤ p)
    (he : e ≤ 1/40) (hL : 0 ≤ L) (hH : H ≤ L/40)
    (hcost : p*(1-e)*L - H ≤ cost) :
    L/5 ≤ cost := by
  have h : 9/40 ≤ p*(1-e) := by nlinarith
  have := mul_le_mul_of_nonneg_right h hL
  linarith

theorem densityCost (μ γ δ L : ℝ)
    (hμ : 0 ≤ μ) (hδ : 0 ≤ δ) (hγ : γ ≤ 16/3*δ)
    (entropy : L/5 ≤ γ*μ*δ) :
    (3/80)*L ≤ μ*δ^2 := by
  have := mul_le_mul_of_nonneg_right hγ (mul_nonneg hμ hδ)
  nlinarith

theorem symmetricMode (p lam z : ℝ) (hp : p ≤ 1) (h : lam ≤ 1)
    (hl : 0 ≤ z) (hz : z ≤ 1) :
    1/2 + (lam*(1-p)-1/2)*z ≤ 1-min p (1/2) := by
  have a : lam*(1-p) ≤ 1-p := by nlinarith
  have b := mul_le_mul_of_nonneg_right a hl
  rcases le_total p (1/2) with h'|h'
  · rw [min_eq_left h']
    nlinarith
  · rw [min_eq_right h']
    nlinarith

theorem distanceCost (ell A S : ℝ) (hl : ell/8 ≤ A+2*S)
    (hA : 0 < A) (hs : S ≤ (17/12)*A) :
    ell < 31*A := by linarith

theorem twoCosts (a b t : ℝ) (ha : a ≤ t) (hb : b ≤ t) :
    a+b ≤ 2*t := by linarith

end Supply424

#print axioms Supply424.insertion
#print axioms Supply424.lowSignal
#print axioms Supply424.highSignal
#print axioms Supply424.reciprocalFailure
#print axioms Supply424.entropyCost
#print axioms Supply424.densityCost
#print axioms Supply424.symmetricMode
#print axioms Supply424.distanceCost
#print axioms Supply424.twoCosts
