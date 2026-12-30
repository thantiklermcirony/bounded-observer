import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Marker445

-- t is the magnitude of the quiet off-diagonal multiplier AFTER loss.
-- q0, q1 are conditional survival on a mark, u is coherence without one.
def realizes (f p0 p1 t q0 q1 u : ℝ) : Prop :=
  0 ≤ q0 ∧ q0 ≤ 1 ∧ 0 ≤ q1 ∧ q1 ≤ 1 ∧ 0 ≤ u ∧ u ≤ 1 ∧
  (1-f) + f*q0 = p0 ∧ (1-f) + f*q1 = p1 ∧ (1-f)*u = t

def possible (f p0 p1 t : ℝ) : Prop :=
  ∃ q0 q1 u, realizes f p0 p1 t q0 q1 u

theorem feasible {f p0 p1 t : ℝ} (hf : 0 < f) (hg : f < 1) :
    possible f p0 p1 t ↔
    1 - f ≤ p0 ∧ p0 ≤ 1 ∧ 1 - f ≤ p1 ∧ p1 ≤ 1 ∧ 0 ≤ t ∧ t ≤ 1-f := by
  constructor
  · rintro ⟨q0,q1,u,h0,h0',h1,h1',hu,hu',e0,e1,et⟩
    have a := mul_nonneg hf.le h0
    have b := mul_le_mul_of_nonneg_left h0' hf.le
    have c := mul_nonneg hf.le h1
    have d := mul_le_mul_of_nonneg_left h1' hf.le
    have e := mul_nonneg (sub_nonneg.mpr hg.le) hu
    have j := mul_le_mul_of_nonneg_left hu' (sub_nonneg.mpr hg.le)
    refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith
  · rintro ⟨a,b,c,d,e,j⟩
    have h : 0 < 1-f := sub_pos.mpr hg
    refine ⟨(p0-(1-f))/f,(p1-(1-f))/f,t/(1-f),?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
    · exact div_nonneg (sub_nonneg.mpr a) hf.le
    · apply (div_le_iff₀ hf).mpr
      linarith
    · exact div_nonneg (sub_nonneg.mpr c) hf.le
    · apply (div_le_iff₀ hf).mpr
      linarith
    · exact div_nonneg e h.le
    · exact (div_le_iff₀ h).mpr (by linarith)
    · rw [mul_div_cancel₀ _ hf.ne']
      ring
    · rw [mul_div_cancel₀ _ hf.ne']
      ring
    · exact mul_div_cancel₀ _ h.ne'

theorem forced {f p0 p1 t q0 q1 u : ℝ} (hf : 0 < f) (hg : f < 1)
    (a : realizes f p0 p1 t q0 q1 u) :
    q0 = (p0-(1-f))/f ∧ q1 = (p1-(1-f))/f ∧ u = t/(1-f) := by
  obtain ⟨_,_,_,_,_,_,a,b,c⟩ := a
  refine ⟨(eq_div_iff hf.ne').mpr ?_,(eq_div_iff hf.ne').mpr ?_,
    (eq_div_iff (sub_pos.mpr hg).ne').mpr ?_⟩ <;> linarith

theorem warning {f q p : ℝ} (he : (1-f) + f*q = p) (x : ℝ) :
    f * ((1-q)*x) = (1-p)*x := by
  rw [← he]
  ring

-- The same marked and unmarked choices apply to both bra and ket.
theorem action {f p0 p1 t q0 q1 u : ℝ} (a : realizes f p0 p1 t q0 q1 u)
    (x y z : ℝ) :
    ((1-f)*x + f*(q0*x), (1-f)*y + f*(q1*y), (1-f)*(u*z)) =
      (p0*x, p1*y, t*z) := by
  obtain ⟨_,_,_,_,_,_,h0,h1,ht⟩ := a
  rw [← h0,← h1,← ht]
  simp only [add_mul, mul_assoc]

-- A charge accumulated at a marked visit need not be paid on every visit.
theorem drift {f α β d e h k : ℝ}
    (hf : 0 ≤ f) (hb : 0 ≤ β) (hh : 0 ≤ h)
    (budget : h ≤ α + β*d + e) (mean : d - e ≤ f*k) :
    (1-f)*h - f*(β*k) ≤ α + e + β*e := by
  have a := mul_nonneg hf hh
  have b := mul_le_mul_of_nonneg_left mean hb
  nlinarith

theorem allocation {R a : ℝ} (hR : 0 ≤ R) (ha : R ≤ 2*a) :
    0 ≤ max (R-a) 0 ∧ max (R-a) 0 ≤ R/2 ∧
    max (max (R-a) 0) (R-max (R-a) 0) ≤ a := by
  rcases le_total (R-a) 0 with h|h
  · rw [max_eq_right h]
    exact ⟨le_rfl, by linarith, max_le (by linarith) (by linarith)⟩
  · rw [max_eq_left h]
    exact ⟨h, by linarith, max_le (by linarith) (by linarith)⟩

end Marker445

#print axioms Marker445.feasible
#print axioms Marker445.forced
#print axioms Marker445.warning
#print axioms Marker445.action
#print axioms Marker445.drift
#print axioms Marker445.allocation
