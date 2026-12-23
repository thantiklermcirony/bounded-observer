import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R55. Binary operational separation for a partial SWAP. The packet, geometry,
and generator-error estimates in the accompanying calculation are inputs.
-/

noncomputable section
namespace Signal
open Real

/-- For binary effects the distance in total variation is the absolute
difference in the probability of one. A constant-output model predicts c
for both inputs. -/
def uniformError (p q c : ℝ) : ℝ := max |p-c| |q-c|

theorem half_contrast (p q c : ℝ) : |p-q|/2 ≤ uniformError p q c := by
  have h := abs_sub_le p c q
  rw [abs_sub_comm c q] at h
  unfold uniformError
  linarith only [h, le_max_left |p-c| |q-c|, le_max_right |p-c| |q-c|]

theorem midpoint (p q : ℝ) : uniformError p q ((p+q)/2) = |p-q|/2 := by
  unfold uniformError
  rw [show p-(p+q)/2 = (p-q)/2 by ring, show q-(p+q)/2 = (q-p)/2 by ring,
      abs_div, abs_div, abs_sub_comm q p, max_self, abs_of_pos (by norm_num : (0:ℝ) < 2)]

theorem exact_minimum {p q : ℝ} (hp : p ∈ Set.Icc 0 1) (hq : q ∈ Set.Icc 0 1) :
    IsLeast (uniformError p q '' Set.Icc 0 1) (|p-q|/2) := by
  refine ⟨⟨(p+q)/2, ⟨?_,?_⟩, midpoint p q⟩, ?_⟩
  · linarith [hp.1, hq.1]
  · linarith [hp.2, hq.2]
  · rintro _ ⟨c,_,rfl⟩
    exact half_contrast p q c

/-- Even a comparison model with residual input dependence d must
pay half the remaining contrast. -/
theorem approximate {u v d : ℝ} (p q : ℝ) (he : |u-v| ≤ d) :
    (|p-q|-d)/2 ≤ max |p-u| |q-v| := by
  have hv := abs_sub_le u v q
  rw [abs_sub_comm v q] at hv
  linarith only [abs_sub_le p u q, hv, he, le_max_left |p-u| |q-v|, le_max_right |p-u| |q-v|]

theorem midpoint_separation {p q : ℝ} (h : 9999/10^8 ≤ |p-q|) (c : ℝ) :
    49995/10^9 ≤ uniformError p q c := by
  linarith only [h, half_contrast p q c]

/-- Full exchange. The false-positive and false-negative probabilities
include any misses of the receiver's local measurement. -/
theorem full_separation {p q : ℝ} (hp : 1-p ≤ 3/10^10) (hq : q ≤ 3/10^10) (c : ℝ) :
    4999999997/10^10 ≤ uniformError p q c := by
  linarith only [hp,hq,le_abs_self (p-q),half_contrast p q c]

/-- With P = (I - SWAP)/2, the coefficient taking |10> into |01>
in (I-P) + exp(-i*pi*f) P, for a pulse fraction f. -/
def transfer (f : ℝ) : ℂ :=
  (1 - Complex.exp (((-(π*f) : ℝ) : ℂ) * Complex.I))/((2:ℝ) : ℂ)

theorem transfer_probability (f : ℝ) :
    ‖transfer f‖^2 = sin (π*f/2)^2 := by
  unfold transfer
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.div_ofReal_re,
    Complex.div_ofReal_im, Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im,
    Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im, cos_neg, sin_neg]
  have h := cos_two_mul' (π*f/2)
  rw [show 2*(π*f/2) = π*f by ring] at h
  linarith only [h, sin_sq_add_cos_sq (π*f), sin_sq_add_cos_sq (π*f/2)]

theorem partial_lower {f : ℝ} (hf : 0 ≤ f) (h₁ : f ≤ 1) :
    f^2 ≤ sin (π*f/2)^2 := by
  rw [show π*f/2 = π/2*f by ring]
  exact pow_le_pow_left₀ hf (le_sin_mul hf h₁) 2

theorem transfer_lower {f : ℝ} (hf : 1/100 ≤ f) (h₁ : f ≤ 1) :
    1/10000 ≤ ‖transfer f‖^2 := by
  rw [transfer_probability]
  have h : (1/100:ℝ)^2 ≤ f^2 := pow_le_pow_left₀ (by norm_num) hf 2
  linarith only [h, partial_lower (by linarith : 0 ≤ f) h₁]

/-- Integral from zero of the normalized 140*s^3*(1-s)^3 profile on [0,1]. -/
def cumulative (s : ℝ) : ℝ := 35*s^4 - 84*s^5 + 70*s^6 - 20*s^7

theorem profile_derivative (s : ℝ) : HasDerivAt cumulative (140*s^3*(1-s)^3) s := by
  have h (n : ℕ) (a : ℝ) := ((hasDerivAt_id' s).pow n).const_mul a
  unfold cumulative
  convert (((h 4 35).sub (h 5 84)).add (h 6 70)).sub (h 7 20) using 1
  ring

theorem profile_integral (a b : ℝ) :
    (∫ s in a..b, 140*s^3*(1-s)^3) = cumulative b - cumulative a := by
  have h : Continuous (fun s : ℝ => 140*s^3*(1-s)^3) := by fun_prop
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt (fun s _ => profile_derivative s)
    (h.intervalIntegrable a b)

theorem central_fraction :
    1/100 < cumulative (201/400) - cumulative (199/400) ∧
    cumulative (201/400) - cumulative (199/400) < 1 := by
  norm_num [cumulative]

/-- The bounds used for the short central slice, allowing a separate
binary probability error of two parts in a billion for each input. -/
theorem central_contrast {f p q tail err : ℝ} (hf : 1/100 ≤ f) (h₁ : f ≤ 1)
    (ht : 0 ≤ tail) (ht' : tail ≤ 8/10^17) (he : err ≤ 2/10^9)
    (hp : (1-tail^2)*‖transfer f‖^2 - err ≤ p) (hq : q ≤ err) :
    9999/10^8 < |p-q| := by
  have ht₂ := pow_le_pow_left₀ ht ht' 2
  have scale := mul_le_mul_of_nonneg_left (transfer_lower hf h₁)
    (by linarith only [ht₂] : 0 ≤ 1-tail^2)
  linarith only [scale, ht₂, hp, hq, he, le_abs_self (p-q)]

theorem central_separation {p q tail err : ℝ}
    (ht : 0 ≤ tail) (ht' : tail ≤ 8/10^17) (he : err ≤ 2/10^9)
    (hp : (1-tail^2)*‖transfer (cumulative (201/400) - cumulative (199/400))‖^2 - err ≤ p)
    (hq : q ≤ err) (c : ℝ) : 49995/10^9 < uniformError p q c := by
  have h := central_contrast central_fraction.1.le central_fraction.2.le ht ht' he hp hq
  linarith only [h, half_contrast p q c]

/-- The exact polynomial fraction and the cubic lower sine bound improve
the separation at the prescribed midpoint. -/
theorem sharper_separation {p q tail err : ℝ}
    (ht : 0 ≤ tail) (ht' : tail ≤ 8/10^17) (he : err ≤ 2/10^9)
    (hp : (1-tail^2)*‖transfer (cumulative (201/400) - cumulative (199/400))‖^2 - err ≤ p)
    (hq : q ≤ err) (c : ℝ) : 147/10^6 < uniformError p q c := by
  let x := π*(cumulative (201/400) - cumulative (199/400))/2
  have hx : 1717/10^5 < x ∧ x < 18/1000 := by
    unfold x cumulative
    constructor <;> linarith only [pi_gt_d2, pi_lt_d2]
  have hx₀ : 0 ≤ x := by linarith only [hx.1]
  have hs : 1715/10^5 ≤ sin x := by
    linarith only [sin_ge_sub_cube hx₀, hx.1, pow_le_pow_left₀ hx₀ hx.2.le 3]
  rw [transfer_probability] at hp
  change (1-tail^2)*sin x^2 - err ≤ p at hp
  have ht₂ := pow_le_pow_left₀ ht ht' 2
  have scale := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1715/10^5) hs 2)
    (by linarith only [ht₂] : 0 ≤ 1-tail^2)
  linarith only [scale, ht₂, hp, hq, he, le_abs_self (p-q), half_contrast p q c]

#print axioms profile_derivative
#print axioms profile_integral
#print axioms sharper_separation
#print axioms half_contrast
#print axioms midpoint
#print axioms exact_minimum
#print axioms approximate
#print axioms midpoint_separation
#print axioms full_separation
#print axioms transfer_probability
#print axioms partial_lower
#print axioms transfer_lower
#print axioms central_fraction
#print axioms central_contrast
#print axioms central_separation

end Signal
end
