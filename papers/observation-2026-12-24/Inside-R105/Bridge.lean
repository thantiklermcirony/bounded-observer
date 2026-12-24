import Mathlib

/- R105. Exact algebra of two three-pulse tests and the finite apparatus
   error budget. The continuum and spectral estimates are written in Clock. -/
namespace BO105
noncomputable section

def second (a b c : ℝ) (j : ℕ) := a^j+c^j-2*b^j

theorem diagnostic (a b c : ℝ) :
    2*second a b c 3 - 3*b*second a b c 2 =
    (a-b)^2*(2*a+b)+(c-b)^2*(2*c+b) := by unfold second; ring

theorem lower (a b c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    b*((a-b)^2+(c-b)^2) ≤ 2*second a b c 3 - 3*b*second a b c 2 := by
  rw [diagnostic]
  nlinarith [mul_nonneg ha (sq_nonneg (a-b)), mul_nonneg hc (sq_nonneg (c-b))]

theorem two_nulls (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (hc : 0 ≤ c)
    (h₂ : second a b c 2 = 0) (h₃ : second a b c 3 = 0) :
    a = b ∧ c = b := by
  have h := lower a b c ha hc
  rw [h₂,h₃] at h
  have z : (a-b)^2+(c-b)^2 ≤ 0 := by
    apply le_of_mul_le_mul_left _ hb
    linarith
  constructor <;> nlinarith [sq_nonneg (a-b),sq_nonneg (c-b)]

theorem finite_error (a b c e f : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (hc : 0 ≤ c)
    (h₂ : |second a b c 2| ≤ e*b^2) (h₃ : |second a b c 3| ≤ f*b^3) :
    (a-b)^2+(c-b)^2 ≤ (2*f+3*e)*b^2 := by
  apply le_of_mul_le_mul_left _ hb
  linarith [lower a b c ha hc, mul_le_mul_of_nonneg_left (abs_le.mp h₂).1 hb.le,
    (abs_le.mp h₃).2]

theorem unknown_gain (a b c w v : ℝ) (hw : w+v=2) :
    2*(w*a^3+v*c^3-2*b^3)-3*b*(w*a^2+v*c^2-2*b^2) =
    w*(a-b)^2*(2*a+b)+v*(c-b)^2*(2*c+b) := by
  linear_combination -b^3 * hw

theorem cancellation (t r : ℝ) (hr : r ≠ 0) :
    r*(t/r)-2*t+(t*r)/r = 0 := by field_simp; ring

theorem slope_error (t r : ℝ) (hr : r ≠ 0) :
    t/r-2*t+t*r = t*(r-1)^2/r := by field_simp; ring

theorem pulse_scale (x y : ℝ) (hx : 1 < x) (hy : 1 ≤ y) :
    0 < (x+x⁻¹)*y-2 := by
  have hx0 : 0 < x := by linarith
  have h : 2 < x+x⁻¹ := by
    field_simp
    nlinarith [sq_pos_of_pos (show 0 < x-1 by linarith)]
  nlinarith

theorem response (r s : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (bound : (1+s)^2 ≤ 1+(1+r)*r) : s ≤ r := by
  nlinarith

theorem mask_cost (e f : ℝ) (he : 0 ≤ e) (hf : 0 ≤ f)
    (h : e+f ≤ 1) : 1-(1-e)*(1-f) ≤ e+f ∧ 0 ≤ (1-e)*(1-f) := by
  constructor
  · nlinarith
  · exact mul_nonneg (by linarith) (by linarith)

theorem band_error (tail loss interaction root : ℝ)
    (ht : tail ≤ 2/10^9) (hr : root ≤ 4/10^5)
    (hv : interaction ≤ 1900) (h0 : 0 ≤ tail)
    (hl : loss ≤ (2+9/4*interaction)*tail+9/4*root) :
    loss < 1/10000 := by
  linarith [mul_le_mul_of_nonneg_right hv h0]

theorem success (p e f loss : ℝ) (he : e ≤ 23/10000)
    (hf : f ≤ 23/10000) (hl : loss ≤ 1/10000)
    (hp : 1-p ≤ e+f+loss) : 995/1000 < p := by linarith


theorem fixed_weights (electric magnetic : ℝ) (he : 0 < electric) :
    electric * magnetic = 1 ↔ magnetic = electric⁻¹ := by
  constructor
  · intro h
    apply mul_left_cancel₀ he.ne'
    rw [h, mul_inv_cancel₀ he.ne']
  · intro h
    rw [h, mul_inv_cancel₀ he.ne']

theorem contrast (f : ℝ) (hf : 0 ≤ f) :
    f ≤ (1+f) - (1+f)⁻¹ ∧ (1+f) - (1+f)⁻¹ ≤ 2*f := by
  have hp : 0 < 1+f := by linarith
  constructor
  · field_simp
    linarith
  · field_simp
    nlinarith [sq_nonneg f]

theorem finite_mode (beta remainder scaledI : ℝ)
    (response_bound : 6*Real.pi/4096*scaledI/2 - remainder ≤ beta)
    (hI : 3.4 ≤ scaledI) (hR : remainder ≤ 0.00251) :
    0.005 < beta := by
  have h : 3.1 < Real.pi := by linarith [Real.pi_gt_d2]
  nlinarith [mul_le_mul_of_nonneg_right h.le (show 0 ≤ scaledI by linarith)]
end
end BO105

#print axioms BO105.diagnostic
#print axioms BO105.lower
#print axioms BO105.two_nulls
#print axioms BO105.finite_error
#print axioms BO105.unknown_gain
#print axioms BO105.cancellation
#print axioms BO105.slope_error
#print axioms BO105.pulse_scale
#print axioms BO105.response
#print axioms BO105.mask_cost
#print axioms BO105.band_error
#print axioms BO105.success
#print axioms BO105.fixed_weights
#print axioms BO105.contrast
#print axioms BO105.finite_mode
