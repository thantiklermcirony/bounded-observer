import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Energy328
noncomputable section

/-- The symbol 0 is off, 1 is a correct readable record, 2 is a wrong record. -/
def word (w : ℕ → ℕ) (d L t : ℕ) : Prop :=
  (∀ k, t ≤ k → k < t+d → w k = 0) ∧
  (∀ k, t+d ≤ k → k < t+d+L → w k = 1)

/-- Two accepted words cannot overlap at a positive shift. -/
theorem separate (w : ℕ → ℕ) (d L t u : ℕ) (hd : 0 < d) (hl : 0 < L)
    (h1 : word w d L t) (h2 : word w d L u) (lt : t < u) :
    t+d+L ≤ u := by
  by_contra hn
  have on := h1.2 (max u (t+d)) (by omega) (by omega)
  have off := h2.1 (max u (t+d)) (by omega) (by omega)
  omega

/-- Starting inside an off segment cannot give another full quiet window. -/
theorem quiet_start (w : ℕ → ℕ) (d L t u : ℕ) (hl : 0 < L)
    (h1 : word w d L t) (le : t ≤ u) (lt : u < t+d)
    (hq : ∀ k, u ≤ k → k < u+d → w k = 0) : u=t := by
  by_contra hn
  have on := h1.2 (t+d) (by omega) (by omega)
  have off := hq (t+d) (by omega) (by omega)
  omega

theorem capacity (d L c r b eta : ℝ) (hc : 0<c)
    (off : b+d*r ≤ 1-eta) (on : L*r ≤ eta*c) :
    b+(d+L/c)*r ≤ 1 := by
  have h : L/c*r ≤ eta := by
    rw [div_mul_eq_mul_div]
    exact (div_le_iff₀ hc).mpr on
  linarith

theorem conditional (m r b : ℝ) (hm : 0<m) (hb : b<1)
    (h : b+m*r ≤ 1) : r/(1-b) ≤ 1/m := by
  rw [div_le_div_iff₀ (by linarith : 0<1-b) hm]
  linarith

theorem one_bin (x y : ℝ) (hx : 0<x) (hy : 0<y) :
    x-y ≤ x*Real.log (x/y) := by
  have h := Real.log_le_sub_one_of_pos (show 0<y/x by positivity)
  rw [Real.log_div hy.ne' hx.ne'] at h
  have w := mul_le_mul_of_nonneg_left h hx.le
  have e : x*(y/x-1)=y-x := by field_simp
  rw [e] at w
  rw [Real.log_div hx.ne' hy.ne']
  linarith

/-- Exact off window with positive probabilities in both occupied bins. -/
theorem price (m q r b : ℝ) (hm : 0<m) (hq : 0<q) (hs : q<1)
    (hr : 0<r) (hb : 0<b) (h : b+m*r ≤ 1) :
    q*Real.log m ≤ q*Real.log (q/r)+(1-q)*Real.log ((1-q)/b) := by
  have ha := one_bin q (m*r) hq (by positivity)
  have hc := one_bin (1-q) b (by linarith) hb
  rw [Real.log_div hq.ne' (by positivity), Real.log_mul hm.ne' hr.ne'] at ha
  rw [Real.log_div hq.ne' hr.ne']
  linarith

theorem certain (m r : ℝ) (hm : 0<m) (hr : 0<r) (h : m*r ≤ 1) :
    Real.log m ≤ Real.log (1/r) :=
  Real.log_le_log hm ((le_div_iff₀ hr).mpr h)

/-- Mass of one clock stage and total on probability at saturation. -/
theorem attain (d L c q : ℝ) (hz : 0<d+L/c) :
    (1-q)+d*(q/(d+L/c))+L/c*(q/(d+L/c)) = 1 := by
  have e : (d+L/c)*(q/(d+L/c)) = q := mul_div_cancel₀ q hz.ne'
  linarith

end

#print axioms separate
#print axioms quiet_start
#print axioms capacity
#print axioms conditional
#print axioms one_bin
#print axioms price
#print axioms certain
#print axioms attain

end Energy328
