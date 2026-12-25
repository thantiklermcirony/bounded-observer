import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Doppler

/-- If left and right energies are L,R then the measured ratios obey a balance. -/
theorem shares (h k L R : ℝ) (balance : L*h = R*k) (total : L+R=1) :
    L*(h+k)=k ∧ R*(h+k)=h := by
  constructor
  · linear_combination balance + k * total
  · linear_combination -balance + h * total

/-- b is the new distance from the favoured endpoint in signed momentum per energy.
    The other endpoint lies at h+k. We divide all gains by the other gain. -/
noncomputable def pos (h k a : ℝ) := h*(h+k)/(k*a+h)

theorem receipt (h k a b : ℝ) (hh : 0<h) (hk : 0<k) (ha : 0<a)
    (ledger : b*(k*a+h)=h*(h+k)) : b = pos h k a := by
  unfold pos
  exact (eq_div_iff (by positivity)).mpr ledger

theorem shift (h k a : ℝ) (hh : 0<h) (hk : 0<k) (ha : 0<a) :
    h - pos h k a = h*k*(a-1)/(k*a+h) := by
  unfold pos
  field_simp
  ring

theorem gap (h k a : ℝ) (hh : 0<h) (hk : 0<k) (ha : 1<a) :
    0 < pos h k a ∧ pos h k a < h := by
  have ht : 0<a := by linarith
  constructor
  · unfold pos
    positivity
  · have s := shift h k a hh hk ht
    have : 0 < h*k*(a-1)/(k*a+h) := by
      have : 0 < a-1 := by linarith
      positivity
    linarith

theorem forbidden (h k a : ℝ) (hh : 0<h) (hk : 0<k) (ha : 1<a)
    (S : Set ℝ) (none : ∀ t ∈ S, t ≤ 0 ∨ h ≤ t) : pos h k a ∉ S := by
  intro hS
  have v := gap h k a hh hk ha
  rcases none _ hS with e | e <;> linarith [v.1,v.2]

theorem best (h k a : ℝ) : min (pos h k a) (h-pos h k a) ≤ h/2 := by
  rcases le_total (pos h k a) (h/2) with ht | ht
  · exact le_trans (min_le_left _ _) ht
  · exact le_trans (min_le_right _ _) (by linarith)

theorem optimum (h k : ℝ) (hh : 0<h) (hk : 0<k) :
    1 < 2+h/k ∧ pos h k (2+h/k)=h/2 := by
  constructor
  · linarith [show 0 < h/k by positivity]
  · unfold pos
    field_simp
    ring

theorem unique (h k a : ℝ) (hh : 0<h) (hk : 0<k) (ha : 0<a)
    (mid : pos h k a = h/2) : a = 2+h/k := by
  unfold pos at mid
  have h0 : 0<k*a+h := by positivity
  rw [div_eq_div_iff h0.ne' (by norm_num)] at mid
  have hk' : h*(k*a-2*k-h) = 0 := by linarith
  have hcancel := (mul_eq_zero.mp hk').resolve_left hh.ne'
  field_simp
  linarith

theorem robust (h b t r ε δ : ℝ) (outside : t ≤ 0 ∨ h ≤ t)
    (spread : |r-b| ≤ δ) (agree : |r-t| ≤ ε) : min b (h-b) ≤ ε+δ := by
  rw [abs_le] at spread agree
  rcases outside with ht|ht
  · exact (min_le_left _ _).trans (by linarith)
  · exact (min_le_right _ _).trans (by linarith)

theorem instanceTest : pos (3/4) (9/4) (7/3) = 3/8 ∧
    pos (3/4) (9/4) 2 = 3/7 := by norm_num [pos]

/-- The split itself prices the required third ray, with arbitrary relabelling. -/
theorem separation (h k W r ε : ℝ) (hr : 0 < r) (span : h+k ≤ W)
    (approx : |h*r-k| ≤ ε) : h ≤ (W+ε)/(1+r) := by
  rw [le_div_iff₀ (by positivity)]
  linarith [(abs_le.mp approx).2]

theorem ratioTest (h k W r ε δ : ℝ) (hr : 0<r) (span : h+k ≤ W)
    (approx : |h*r-k| ≤ ε) (gapMin : δ ≤ h) :
    δ*(1+r) ≤ W+ε := by
  apply (le_div_iff₀ (by positivity : 0 < 1+r)).mp
  exact gapMin.trans (separation h k W r ε hr span approx)

theorem balancedRatio (h k r : ℝ) (hh : 0 < h) (bal : h*r=k) : r = k/h := by
  exact (eq_div_iff hh.ne').mpr (by linarith)

end Doppler
#print axioms Doppler.shares
#print axioms Doppler.receipt
#print axioms Doppler.shift
#print axioms Doppler.gap
#print axioms Doppler.forbidden
#print axioms Doppler.best
#print axioms Doppler.optimum
#print axioms Doppler.unique
#print axioms Doppler.robust
#print axioms Doppler.instanceTest
#print axioms Doppler.separation
#print axioms Doppler.ratioTest
#print axioms Doppler.balancedRatio
