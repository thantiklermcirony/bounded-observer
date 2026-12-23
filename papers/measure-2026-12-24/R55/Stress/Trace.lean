import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
R55. Trace response of a general barotrope and an integrated scalar mode estimate.
The background identity, linear Raychaudhuri equation and mode equations are
hypotheses. The proof includes the zero spatial mode and zeros of the energy.
-/

namespace ClockTrace
noncomputable section

/-- Pointwise equal-clock transformation. Here lam = 3 h c_s²,
u = q' - lam q and L = u + K q. The argument lap is the spatial Laplacian of q. -/
theorem trace_jet (h K lam a q u lap s : ℝ) :
    (-2*h*u + h*K*q + a^2*lap - s) + (K-3*h-lam)*K*q + K*(u+lam*q) =
    (K-2*h)*(u+K*q) + a^2*lap - s := by
  ring

/-- Differentiating the whole observable needs no derivative of the sound speed. -/
theorem clock_derivative {q u K : ℝ → ℝ} {t h lam a lap s : ℝ}
    (hq : HasDerivAt q (u t + lam*q t) t)
    (hu : HasDerivAt u (-2*h*u t + h*K t*q t + a^2*lap - s) t)
    (hK : HasDerivAt K ((K t-3*h-lam)*K t) t) :
    HasDerivAt (fun x => u x + K x*q x)
      ((K t-2*h)*(u t+K t*q t) + a^2*lap - s) t := by
  rw [← trace_jet h (K t) lam a (q t) (u t) lap s, add_assoc]
  exact hu.fun_add (hK.fun_mul hq)

/-- The forcing has coefficient one in the norm inequality. The two
dissipative terms have independent signs, and the mixed terms cancel. -/
theorem energy_rate {h K lam a da k q L s : ℝ}
    (ha : 0 ≤ a) (hK : K ≤ 2*h) (hd : da + a*(lam-K) ≤ 0) :
    2*L*((K-2*h)*L-a^2*k^2*q-s) +
    2*(a*k*q)*(da*k*q+a*k*(L+(lam-K)*q)) ≤ 2 * |L| * |s| := by
  have d₁ := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hK) (sq_nonneg L)
  have d₂ := mul_nonpos_of_nonpos_of_nonneg hd (mul_nonneg ha (sq_nonneg (k*q)))
  have f : -(L*s) ≤ |L| * |s| := by
    rw [← abs_mul]
    exact neg_le_abs _
  linarith only [d₁, d₂, f]

/-- A scalar comparison lemma. Regularize by eps² and remove it by
an elementary square comparison, with no division at an energy zero. -/
theorem integrated_energy {E L s : ℝ → ℝ} {t₀ t₁ : ℝ} (ht : t₀ ≤ t₁)
    (hs : Continuous s)
    (hle : ∀ t ∈ Set.Icc t₀ t₁, (L t)^2 ≤ E t)
    (hrate : ∀ t ∈ Set.Icc t₀ t₁, ∃ r, HasDerivAt E r t ∧ r ≤ 2 * |L t| * |s t|) :
    Real.sqrt (E t₁) ≤ Real.sqrt (E t₀) + ∫ t in t₀..t₁, |s t| := by
  apply le_of_forall_pos_le_add
  intro eps heps
  let U : ℝ → ℝ := fun x => (∫ t in t₀..x, |s t|) - Real.sqrt (E x + eps^2)
  have hU : ∀ x ∈ Set.Icc t₀ t₁, ∃ d, HasDerivAt U d x ∧ 0 ≤ d := by
    intro x hx
    obtain ⟨r, dr, h⟩ := hrate x hx
    have he : 0 < E x + eps^2 :=
      add_pos_of_nonneg_of_pos ((sq_nonneg _).trans (hle x hx)) (pow_pos heps 2)
    have hc : Continuous (fun t => |s t|) := hs.abs
    have di := intervalIntegral.integral_hasDerivAt_right
      (hc.intervalIntegrable t₀ x) hc.aestronglyMeasurable.stronglyMeasurableAtFilter
      hc.continuousAt
    refine ⟨_, di.fun_sub ((dr.add_const (eps^2)).sqrt he.ne'), sub_nonneg.mpr ?_⟩
    have hroot := Real.sqrt_pos.mpr he
    apply (div_le_iff₀ (by positivity : 0 < 2 * Real.sqrt (E x + eps^2))).mpr
    have hl : |L x| ≤ Real.sqrt (E x + eps^2) := by
      rw [← Real.sqrt_sq_eq_abs]
      exact Real.sqrt_le_sqrt ((hle x hx).trans (le_add_of_nonneg_right (sq_nonneg eps)))
    linarith only [h, mul_le_mul_of_nonneg_right hl (abs_nonneg (s x))]
  have hmono : MonotoneOn U (Set.Icc t₀ t₁) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc t₀ t₁)
    · intro x hx
      obtain ⟨_,hd,_⟩ := hU x hx
      exact hd.continuousAt.continuousWithinAt
    · intro x hx
      obtain ⟨_,hd,_⟩ := hU x (interior_subset hx)
      exact hd.differentiableAt.differentiableWithinAt
    · intro x hx
      obtain ⟨_,hd,hpos⟩ := hU x (interior_subset hx)
      exact hd.deriv.symm ▸ hpos
  have hc := hmono (Set.left_mem_Icc.mpr ht) (Set.right_mem_Icc.mpr ht) ht
  simp only [U, intervalIntegral.integral_same] at hc
  have h₀ : 0 ≤ E t₀ := (sq_nonneg _).trans (hle t₀ (Set.left_mem_Icc.mpr ht))
  have hl : Real.sqrt (E t₀ + eps^2) ≤ Real.sqrt (E t₀) + eps := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    linarith only [Real.sq_sqrt h₀, mul_nonneg (Real.sqrt_nonneg (E t₀)) heps.le]
  have hu := Real.sqrt_le_sqrt (le_add_of_nonneg_right (a := E t₁) (sq_nonneg eps))
  linarith only [hl, hu, hc]

/-- The real Fourier-mode readout bound, uniform in the frequency k.
No derivative of h, K or lam is needed once the mode equations are supplied. -/
theorem mode_bound {q L a da h K lam s : ℝ → ℝ} {t₀ t₁ k : ℝ} (ht : t₀ ≤ t₁)
    (hs : Continuous s)
    (hq : ∀ t ∈ Set.Icc t₀ t₁, HasDerivAt q (L t + (lam t-K t)*q t) t)
    (hL : ∀ t ∈ Set.Icc t₀ t₁,
      HasDerivAt L ((K t-2*h t)*L t-(a t)^2*k^2*q t-s t) t)
    (ha : ∀ t ∈ Set.Icc t₀ t₁, HasDerivAt a (da t) t)
    (ha₀ : ∀ t ∈ Set.Icc t₀ t₁, 0 ≤ a t)
    (hK : ∀ t ∈ Set.Icc t₀ t₁, K t ≤ 2*h t)
    (hd : ∀ t ∈ Set.Icc t₀ t₁, da t + a t*(lam t-K t) ≤ 0) :
    |L t₁| ≤ Real.sqrt ((L t₀)^2 + (a t₀*k*q t₀)^2) + ∫ t in t₀..t₁, |s t| := by
  let E : ℝ → ℝ := fun t => (L t)^2 + (a t*k*q t)^2
  have hle : ∀ t ∈ Set.Icc t₀ t₁, (L t)^2 ≤ E t :=
    fun _ _ => le_add_of_nonneg_right (sq_nonneg _)
  have hr : ∀ t ∈ Set.Icc t₀ t₁, ∃ r, HasDerivAt E r t ∧ r ≤ 2 * |L t| * |s t| := by
    intro t hmem
    have hp := ((ha t hmem).mul_const k).fun_mul (hq t hmem)
    refine ⟨_, ((hL t hmem).fun_pow 2).fun_add (hp.fun_pow 2), ?_⟩
    norm_num
    exact energy_rate (ha₀ t hmem) (hK t hmem) (hd t hmem)
  have final := integrated_energy ht hs hle hr
  have hfinish := Real.sqrt_le_sqrt (hle t₁ (Set.right_mem_Icc.mpr ht))
  rw [Real.sqrt_sq_eq_abs] at hfinish
  exact hfinish.trans final

/-- The composed theorem starts directly with a real-mode Raychaudhuri
equation, the density-clock velocity and the background identity for K.
The source s is half the sum of density and spatial stress trace. -/
theorem trace_bound {q u a da h K lam s : ℝ → ℝ} {t₀ t₁ k : ℝ} (ht : t₀ ≤ t₁)
    (hs : Continuous s)
    (hq : ∀ t ∈ Set.Icc t₀ t₁, HasDerivAt q (u t + lam t*q t) t)
    (hu : ∀ t ∈ Set.Icc t₀ t₁,
      HasDerivAt u (-2*h t*u t + h t*K t*q t + (a t)^2*(-k^2*q t) - s t) t)
    (hbg : ∀ t ∈ Set.Icc t₀ t₁,
      HasDerivAt K ((K t-3*h t-lam t)*K t) t)
    (ha : ∀ t ∈ Set.Icc t₀ t₁, HasDerivAt a (da t) t)
    (ha₀ : ∀ t ∈ Set.Icc t₀ t₁, 0 ≤ a t)
    (hK : ∀ t ∈ Set.Icc t₀ t₁, K t ≤ 2*h t)
    (hd : ∀ t ∈ Set.Icc t₀ t₁, da t + a t*(lam t-K t) ≤ 0) :
    |u t₁ + K t₁*q t₁| ≤
      Real.sqrt ((u t₀ + K t₀*q t₀)^2 + (a t₀*k*q t₀)^2) +
        ∫ t in t₀..t₁, |s t| := by
  refine mode_bound (L := fun t => u t + K t*q t) (q := q) (k := k)
    ht hs ?_ ?_ ha ha₀ hK hd
  · intro t hm
    convert hq t hm using 1
    ring
  · intro t hm
    convert clock_derivative (hq t hm) (hu t hm) (hbg t hm) using 1
    ring

#print axioms trace_jet
#print axioms clock_derivative
#print axioms energy_rate
#print axioms integrated_energy
#print axioms mode_bound
#print axioms trace_bound
end
end ClockTrace
