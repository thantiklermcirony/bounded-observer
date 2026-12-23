import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Finite bounds for threshold decisions. All inputs below are real.
The expectation inequalities, oscillator estimates and Gaussian arguments
in README.md supply the hypotheses. z = sqrt(m) and m = 2^L.
-/
namespace ReadLimit

/-- On the event of zero wrong-way extremes, the squared centered count
equals (n*q)^2. Bound that probability by the supplied second moment. -/
theorem rare_count {n q r p V : ℝ} (hn : 0 < n) (hq : 0 < q)
    (hzero : p*(n*q)^2 ≤ V) (hvar : V ≤ n*q + n^2*(2*r*q)) :
    p ≤ 1/(n*q) + 2*r/q := by
  have he : (1/(n*q) + 2*r/q)*(n*q)^2 = n*q + n^2*(2*r*q) := by
    field_simp
  exact le_of_mul_le_mul_right (hzero.trans (hvar.trans he.symm.le)) (by positivity)

/-- Use at least half the sparse sites, the Gaussian tail lower bound
and the largest allowed correlation. -/
theorem sparse_count {n q r p z L : ℝ} (hz : 0 < z) (hL : 0 < L)
    (hn : z^2/2 ≤ n) (hq : 1/(9*z) ≤ q)
    (hr : r ≤ 76/(L*z^2)) (hp : p ≤ 1/(n*q)+2*r/q) :
    p ≤ 9*(2+152/L)/z := by
  have hq' : 0 < q := lt_of_lt_of_le (by positivity) hq
  have hn' : 0 < n := lt_of_lt_of_le (by positivity) hn
  have hb : 1/(n*q) ≤ 1/((z^2/2)*(1/(9*z))) :=
    one_div_le_one_div_of_le (by positivity)
      (mul_le_mul hn hq (by positivity) hn'.le)
  have hc : 2*r/q ≤ 2*(76/(L*z^2))/(1/(9*z)) := by
    apply (div_le_div_iff₀ hq' (by positivity)).mpr
    exact mul_le_mul (by linarith) hq (by positivity) (by positivity)
  apply hp.trans
  apply (add_le_add hb hc).trans
  exact le_of_eq (by field_simp; ring)

/-- Compress the low-mode second moment into the resource budget. -/
theorem cost {W E J η L : ℝ} (he : 0 ≤ E) (hη : 0 < η) (hL : 0 < L)
    (hw : W ≤ 2*J + E + 2*η*L) :
    2*W / ((η*L^2)/576) ≤ 2304*((E+J)/(η*L^2) + 1/L) := by
  field_simp
  linarith

/-- A freely calibrated uniform position has a separate cost.
m is the initial RMS and J the final mean-square offset. -/
theorem mean_cost {J m e : ℝ} (hm : 0 ≤ m) (he : 0 ≤ e)
    (h : J ≤ (m+e)^2) : J ≤ 2*m^2+2*e^2 ∧ 0 ≤ m+e := by
  exact ⟨by nlinarith [sq_nonneg (m-e)], add_nonneg hm he⟩

#print axioms rare_count
#print axioms sparse_count
#print axioms cost
#print axioms mean_cost

end ReadLimit
