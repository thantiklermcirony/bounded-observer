import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Coupled317
noncomputable section

def mean (p a b : ℝ) : ℝ := p*a + (1-p)*b
def other (p a b : ℝ) : ℝ := (1-p)*a + p*b
def contrast (p a b : ℝ) : ℝ := p*(1-p)*(a-b)^2

theorem determinant (p a b : ℝ) :
    mean p a b * other p a b - contrast p a b = a*b := by
  unfold mean other contrast
  ring

theorem traced (p a b : ℝ) :
    mean p a b + other p a b = a+b := by
  unfold mean other
  ring

theorem complement_pos (p a b : ℝ) (hp : 0 < p) (hp' : p < 1) (ha : 0 < a)
    (hb : 0 < b) : 0 < other p a b := by
  unfold other
  have hu : 0 < 1-p := by linarith
  positivity

theorem effective (p a b : ℝ) (hp : 0 < p) (hp' : p < 1)
    (ha : 0 < a) (hb : 0 < b) :
    mean p a b - contrast p a b / other p a b = 1/(p/a+(1-p)/b) := by
  have hv := complement_pos p a b hp hp' ha hb
  have hi : p/a+(1-p)/b = other p a b / (a*b) := by
    unfold other
    field_simp
    ring
  rw [hi, one_div, inv_div]
  rw [sub_div' hv.ne']
  rw [determinant]

theorem contrast_from_rates (p a b : ℝ) :
    (a-mean p a b)*(mean p a b-b) = contrast p a b := by
  unfold mean contrast
  ring

theorem relaxed (μ ν d x y : ℝ) (hv : 0 < ν) :
    μ*x^2+2*d*x*y+ν*y^2 = (μ-d^2/ν)*x^2 + (ν*y+d*x)^2/ν := by
  field_simp
  ring

theorem susceptibility (μ ν d ω Ω : ℝ)
    (hv : ν ≠ 0) (hr : Ω^2*ν^2 - ω^2 ≠ 0) :
    (μ - d^2 * Ω^2 * ν / (Ω^2*ν^2 - ω^2)) - (μ - d^2/ν) =
      -(d^2*ω^2)/(ν * (Ω^2*ν^2 - ω^2)) := by
  field_simp
  ring

def kernel (w Ω : ℝ) : ℝ := w*Ω/(w+Ω)

theorem kernel_bounds (w Ω W : ℝ) (hw : 0 ≤ w) (hΩ : 0 < Ω) (hb : w ≤ W) :
    w*Ω/(W+Ω) ≤ kernel w Ω ∧ kernel w Ω ≤ w ∧ kernel w Ω ≤ Ω := by
  have h : 0 < w+Ω := by linarith
  have h' : 0 < W+Ω := by linarith
  unfold kernel
  refine ⟨?_,?_,?_⟩
  · exact div_le_div_of_nonneg_left (by positivity) h (by linarith)
  · rw [div_le_iff₀ h]
    nlinarith [sq_nonneg w]
  · rw [div_le_iff₀ h]
    nlinarith [sq_nonneg Ω]

theorem kernel_increases (w a b : ℝ) (hw : 0 < w) (ha : 0 < a) (hb : a < b) :
    kernel w a < kernel w b := by
  have h : 0 < b := by linarith
  unfold kernel
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos (sq_pos_of_pos hw) (sub_pos.mpr hb)]

theorem aggregate {ι : Type*} [Fintype ι] (w : ι → ℝ) (Ω W : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hΩ : 0 < Ω) (hb : ∀ i, w i ≤ W) :
    (∑ i, w i)*Ω/(W+Ω) ≤ ∑ i, kernel (w i) Ω := by
  rw [Finset.sum_mul, div_eq_mul_inv, Finset.sum_mul]
  simp_rw [← div_eq_mul_inv]
  exact Finset.sum_le_sum fun i _ => (kernel_bounds _ _ _ (hw i) hΩ (hb i)).1

theorem sign (R g K : ℝ) (hr : 0 ≤ R) (hg : 0 < g) (hk : 0 < K) :
    -R-g*K/3 < 0 := by nlinarith [mul_pos hg hk]

theorem no_fit (e Ω B : ℝ) (hi : -e/8 = -B/2) (hp : e/4-3*Ω/4 = B) :
    Ω = 0 := by linarith

theorem longitudinal_price (A Ω : ℝ) (ha : 0 < A) (hc : A-Ω/4 = 0) :
    0 < Ω ∧ 3*Ω/4 = 3*A := by constructor <;> linarith

theorem denominators (ω Ω : ℝ) (hω : 0 ≤ ω) (h : ω < Ω) :
    1/(Ω-ω) + 1/(Ω+ω) = 2*Ω/(Ω^2-ω^2) := by
  have hm : 0 < Ω-ω := by linarith
  have hp : 0 < Ω+ω := by linarith
  rw [sq_sub_sq]
  field_simp
  ring

theorem rank_one (x y t : ℝ) :
    x^2*t^2 + 2*t*x*y + y^2 = (x*t+y)^2 := by ring

theorem cancellation (F a : ℝ) (hf : F < 1) :
    (a-1)-a*F=0 ↔ a=1/(1-F) := by
  rw [eq_div_iff (show 1-F ≠ 0 by linarith)]
  constructor <;> intro h <;> linarith

theorem over_one (F a : ℝ) (hf : 0 < F) (hf' : F < 1)
    (h : (a-1)-a*F=0) : 1 < a := by
  rw [(cancellation _ _ hf').mp h, lt_div_iff₀ (show 0 < 1-F by linarith)]
  linarith

theorem fixed_difference (x iso step : ℝ) :
    (x-step) - (iso-3*step)/3 = x-iso/3 := by ring

theorem lapse_ratio (e J : ℝ) :
    (e/12-J/4)-(e/4)/3 = -J/4 := by ring

theorem rate_from_split (a b Ω s t : ℝ) (ha : s = a*Ω) (hb : t = b*Ω)
    (ho : 0 < Ω) : (s-t)/Ω = a-b := by
  rw [ha, hb]
  field_simp

end

#print axioms determinant
#print axioms traced
#print axioms complement_pos
#print axioms effective
#print axioms contrast_from_rates
#print axioms relaxed
#print axioms susceptibility
#print axioms kernel_bounds
#print axioms kernel_increases
#print axioms aggregate
#print axioms sign
#print axioms no_fit
#print axioms longitudinal_price
#print axioms denominators
#print axioms rank_one
#print axioms cancellation
#print axioms over_one
#print axioms fixed_difference
#print axioms lapse_ratio
#print axioms rate_from_split

end Coupled317
