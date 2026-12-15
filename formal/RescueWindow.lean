import Mathlib

/-!
# Finite rescue windows: machine-checked core

Formal statements and proofs, in Lean 4 with Mathlib, of the exact relations in

  D. J. Murray, "Finite rescue windows in NRF2-active cancer: an exact relation between recovery
  and commitment", Advances in Redox Research, manuscript ARRES-D-26-00128
  (equations as in revision R1 and in the response to the reviewer).

## Model

Local normal form  dx/dt = M (mu - x^2).
* Viable side (mu > 0): stable equilibrium sqrt mu, return rate lambda = 2 M sqrt mu.
* Failing side (mu = -a with a > 0): passage from the entry section x = A down to the commitment
  section x = -B.

## Scope

Everything here is conditional on that model. Nothing in this file says that cells obey it.
Not covered: the stochastic statements themselves (Section 5 and Appendix B.3; only the calculus
steps inside them are checked), the approximate phase integral of Eq. (20), the simulations and
benchmarks (Appendix C), the data reanalysis (Appendix A), and the decimal values quoted in the
paper, except the 9.54 percent of Section 4.4 and the fractions of Appendix D.

## Where each statement of the paper is proved

* Section 3.1, rescaling of the coordinate: scaling_invariance
* Eq. (4), passage time T_c = C / (M sqrt a): traj_zero, traj_hasDerivAt, traj_passageTime,
  traj_gt, integral_passage, normal_form_passage_time
* Section 3.3, shallow and deep asymptotes: passageTime_shallow, passageTime_deep
* Eq. (5), effective exponent, its bounds and its limits: passageTime_hasDerivAt, div_lt_arctan,
  effExponent_mem, effExponent_tendsto_half, effExponent_tendsto_one, effExponent_not_monotone
* Eq. (6), return rate lambda = 2 M sqrt mu: drift_eq_zero_iff, drift_hasDerivAt_stable
* Eq. (7), product, ceiling and limit: product_eq, mirror_product, product_mem,
  product_tendsto_two_pi
* Eqs. (8) to (10), (B1), (B2), affine criterion: affine_identity, affine_admissible,
  sections_of_line, sections_unique, affine_converse, affine_criterion, line_of_two_points
* Eq. (11), error amplification: transform_hasDerivAt
* Eq. (12), interval and sharpness: passageTime_bounds, passageTime_sharp,
  same_rate_different_time
* Eq. (13), held-out forecast: passageAngle_eq_atan2, forecast_eq_atan2
  (the same without atan2: passageAngle_eq, forecast_eq)
* Eq. (14), three-rate forecast and its line: three_rate, line_of_rates, three_rate_line
* Eq. (15), transit offset: passageTime_offset_bound (explicit remainder), passageTime_offset
* Section 4.4: rate_sq_linear, rate_sq_not_identifying, product_unequal_mobility,
  product_linear_mobility, product_tendsto_two_pi_of_mobility, product_kink, kink_example
* Section 4.5, Eq. (16): riccati_ratio, riccati_eigen, riccati_rotation, gap_mul_half_turn
* Section 5.1 and Appendix B.3, calculus steps only: rescaled_flow, reporter_branch_slope,
  slope_sq_scaling, noise_diagnostic, cubic_reporter_rate, backward_first_order,
  mean_correction_coefficient
* Section 5.3, rescue latency: product_latency, product_latency_tendsto
* Appendix B.2, rescue basin, Eq. (B3), time-dependent mobility: rescue_coordinate,
  rescue_relaxation, rescue_drift_sign, known_mobility, clock_hasDerivAt, clock_passage
* Appendix B.2, counterexample and speed bound: counterexample, contDiff_mult, mult_flat,
  counterexample_smooth, counterexample_arrives_early, positive_region_trajectory,
  modified_shallow, passage_speed_bound
* Appendix C.2, derivative used in the section fit: product_hasDerivAt_section,
  log_product_hasDerivAt
* Appendix D, pulse order: generator_sq, pulse_det, pulse_solves, pulseL_eq, pulseC_eq,
  pulseH_eq, endpoint_LCH, endpoint_LHC, endpoint_ratios, pulse_summaries, LCH_never_crosses,
  LHC_ends_below, LHC_crosses, rev_rev, rev_mul, rev_pulse, rev_prod, crossing_neg_iff,
  crossing_rev, crossing_reverse
* Response to the reviewer: mobility_bias, product_threshold_error, three_rate_threshold_error,
  two_effExponent, three_rate_sensitivity, product_sensitivity

Checked on 8 December 2026 at live.lean-lang.org with Lean 4 v4.37.0-rc2 and Mathlib commit
6ab08a033f29692d52a38863426c26b85ddbd89e.
-/

open Real Filter Topology

noncomputable section

namespace RescueWindow

/-! ## Definitions -/

/-- Passage angle C(a) = arctan (A / sqrt a) + arctan (B / sqrt a), for entry section A,
commitment section B and failing-side margin a. -/
def passageAngle (A B a : ℝ) : ℝ := arctan (A / √a) + arctan (B / √a)

/-- Finite-section passage time T_c = C(a) / (M sqrt a). -/
def passageTime (M A B a : ℝ) : ℝ := passageAngle A B a / (M * √a)

/-- Viable-side return rate lambda = 2 M sqrt mu. -/
def returnRate (M μ : ℝ) : ℝ := 2 * M * √μ

theorem passageAngle_pos {A B a : ℝ} (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    0 < passageAngle A B a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have h1 : 0 < arctan (A / √a) := arctan_pos.mpr (div_pos hA hs)
  have h2 : 0 < arctan (B / √a) := arctan_pos.mpr (div_pos hB hs)
  unfold passageAngle
  linarith

theorem passageAngle_lt_pi (A B a : ℝ) : passageAngle A B a < π := by
  have h1 := arctan_lt_pi_div_two (A / √a)
  have h2 := arctan_lt_pi_div_two (B / √a)
  unfold passageAngle
  linarith

theorem returnRate_pos {M μ : ℝ} (hM : 0 < M) (hμ : 0 < μ) : 0 < returnRate M μ := by
  have hs : 0 < √μ := sqrt_pos.mpr hμ
  unfold returnRate
  positivity

/-! ## The exact product (Eq. 7) and its ceiling -/

/-- Eq. (7). The return rate at margin +a times the passage time at margin -a equals 2 C(a).
The mobility M cancels. -/
theorem product_eq {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    returnRate M a * passageTime M A B a = 2 * passageAngle A B a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold returnRate passageTime
  field_simp

/-- For finite positive sections the product lies strictly between 0 and 2 pi. -/
theorem product_mem {M A B a : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    0 < returnRate M a * passageTime M A B a ∧ returnRate M a * passageTime M A B a < 2 * π := by
  rw [product_eq A B hM ha]
  have h1 := passageAngle_pos hA hB ha
  have h2 := passageAngle_lt_pi A B a
  constructor <;> linarith

/-! ## What the return rate alone determines (Eq. 12) -/

/-- Eq. (12), bounds. With positive but otherwise unknown sections, 0 < T_c < 2 pi / lambda. -/
theorem passageTime_bounds {M A B a : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    0 < passageTime M A B a ∧ passageTime M A B a < 2 * π / returnRate M a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hden : 0 < M * √a := mul_pos hM hs
  have hpos := passageAngle_pos hA hB ha
  have hlt := passageAngle_lt_pi A B a
  have e : 2 * π / returnRate M a = π / (M * √a) := by
    unfold returnRate
    field_simp
  constructor
  · exact div_pos hpos hden
  · rw [e]
    unfold passageTime
    gcongr

/-- Eq. (12), sharpness. Every t in that interval is the passage time for the equal sections
A = B = sqrt a * tan (lambda t / 4). So the return rate alone fixes no finite point forecast. -/
theorem passageTime_sharp {M a t : ℝ} (hM : 0 < M) (ha : 0 < a) (ht0 : 0 < t)
    (ht : t < 2 * π / returnRate M a) :
    ∃ A : ℝ, 0 < A ∧ passageTime M A A a = t := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hlam : 0 < returnRate M a := returnRate_pos hM ha
  have h2 : t * returnRate M a < 2 * π := (lt_div_iff₀ hlam).mp ht
  have hθ0 : 0 < returnRate M a * t / 4 := by positivity
  have hθ1 : returnRate M a * t / 4 < π / 2 := by linarith
  refine ⟨√a * tan (returnRate M a * t / 4),
    mul_pos hs (tan_pos_of_pos_of_lt_pi_div_two hθ0 hθ1), ?_⟩
  unfold passageTime passageAngle
  have h1 : √a * tan (returnRate M a * t / 4) / √a = tan (returnRate M a * t / 4) := by
    field_simp
  rw [h1, arctan_tan (by linarith) hθ1]
  unfold returnRate
  field_simp
  ring

/-! ## The straight-line form -/

/-- Affine diagnostic. With scaled sections alpha, beta and forcing distance Delta,
sqrt Delta * cot (Lambda / 2) = (Delta - alpha beta) / (alpha + beta), where Lambda / 2 = C(Delta).
The cotangent is written as cos / sin. -/
theorem affine_identity {α β Δ : ℝ} (hα : 0 < α) (hβ : 0 < β) (hΔ : 0 < Δ) :
    √Δ * (cos (passageAngle α β Δ) / sin (passageAngle α β Δ)) = (Δ - α * β) / (α + β) := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ Δ = s ^ 2 :=
    ⟨√Δ, sqrt_pos.mpr hΔ, (sq_sqrt hΔ.le).symm⟩
  unfold passageAngle
  rw [sqrt_sq hs.le, cos_add, sin_add, cos_arctan, sin_arctan, cos_arctan, sin_arctan]
  have h1 : √(1 + (α / s) ^ 2) ≠ 0 := by positivity
  have h2 : √(1 + (β / s) ^ 2) ≠ 0 := by positivity
  have h3 : α + β ≠ 0 := by positivity
  field_simp

/-- The line Y = m Delta + b with m = 1 / (alpha + beta) and b = - alpha beta / (alpha + beta)
is admissible: m > 0, b < 0 and 1 + 4 m b = ((alpha - beta) / (alpha + beta))^2, which is >= 0. -/
theorem affine_admissible {α β : ℝ} (hα : 0 < α) (hβ : 0 < β) :
    0 < 1 / (α + β) ∧ -(α * β) / (α + β) < 0 ∧
      1 + 4 * (1 / (α + β)) * (-(α * β) / (α + β)) = ((α - β) / (α + β)) ^ 2 := by
  have h : 0 < α + β := by positivity
  refine ⟨by positivity, div_neg_of_neg_of_pos (neg_neg_of_pos (mul_pos hα hβ)) h, ?_⟩
  field_simp
  ring

/-- Conversely, every admissible line comes from positive sections, which it determines:
alpha, beta = (1 ± sqrt (1 + 4 m b)) / (2 m). -/
theorem sections_of_line {m b : ℝ} (hm : 0 < m) (hb : b < 0) (hD : 0 ≤ 1 + 4 * m * b) :
    ∃ α β : ℝ, 0 < β ∧ β ≤ α ∧ 1 / (α + β) = m ∧ -(α * β) / (α + β) = b := by
  have hr0 : 0 ≤ √(1 + 4 * m * b) := sqrt_nonneg _
  have hr2 : √(1 + 4 * m * b) ^ 2 = 1 + 4 * m * b := sq_sqrt hD
  have hmb : m * b < 0 := mul_neg_of_pos_of_neg hm hb
  have hr1 : √(1 + 4 * m * b) < 1 := by nlinarith
  have hsum : (1 + √(1 + 4 * m * b)) / (2 * m) + (1 - √(1 + 4 * m * b)) / (2 * m) = 1 / m := by
    field_simp
    ring
  have hprod : (1 + √(1 + 4 * m * b)) / (2 * m) * ((1 - √(1 + 4 * m * b)) / (2 * m)) = -b / m := by
    field_simp
    linear_combination (-1 : ℝ) * hr2
  refine ⟨(1 + √(1 + 4 * m * b)) / (2 * m), (1 - √(1 + 4 * m * b)) / (2 * m),
    div_pos (by linarith) (by positivity), ?_, ?_, ?_⟩
  · gcongr
    linarith
  · rw [hsum]
    field_simp
  · rw [hsum, hprod]
    field_simp

/-! ## The held-out forecast (Eq. 13) -/

/-- Scaling. With margin a = kappa * Delta only the scaled sections A / sqrt kappa and
B / sqrt kappa enter. -/
theorem passageAngle_scale {A B κ Δ : ℝ} (hκ : 0 < κ) :
    passageAngle A B (κ * Δ) = passageAngle (A / √κ) (B / √κ) Δ := by
  unfold passageAngle
  rw [sqrt_mul hκ.le Δ, div_div, div_div]

/-- The passage angle is the angle in (0, pi) whose cotangent is (m Delta + b) / sqrt Delta.
For sqrt Delta > 0 this angle is atan2 (sqrt Delta, m Delta + b), written here as
pi / 2 - arctan ((m Delta + b) / sqrt Delta). -/
theorem passageAngle_eq {α β Δ : ℝ} (hα : 0 < α) (hβ : 0 < β) (hΔ : 0 < Δ) :
    passageAngle α β Δ =
      π / 2 - arctan ((1 / (α + β) * Δ + -(α * β) / (α + β)) / √Δ) := by
  have hs : 0 < √Δ := sqrt_pos.mpr hΔ
  have hC0 := passageAngle_pos hα hβ hΔ
  have hCπ := passageAngle_lt_pi α β Δ
  have haff := affine_identity hα hβ hΔ
  have h3 : α + β ≠ 0 := by positivity
  have hcot : cos (passageAngle α β Δ) / sin (passageAngle α β Δ) =
      (1 / (α + β) * Δ + -(α * β) / (α + β)) / √Δ := by
    rw [eq_div_iff hs.ne', mul_comm, haff]
    field_simp
    ring
  have htan : tan (π / 2 - passageAngle α β Δ) =
      cos (passageAngle α β Δ) / sin (passageAngle α β Δ) := by
    rw [tan_eq_sin_div_cos, sin_pi_div_two_sub, cos_pi_div_two_sub]
  rw [← hcot, ← htan, arctan_tan (by linarith) (by linarith)]
  ring

/-- Eq. (13). After the line (m, b) has been fixed, the recovery rate at a new depth forecasts
the passage time there: T_c = 2 * atan2 (sqrt Delta, m Delta + b) / lambda. -/
theorem forecast_eq {M κ A B Δ : ℝ} (hM : 0 < M) (hκ : 0 < κ) (hA : 0 < A) (hB : 0 < B)
    (hΔ : 0 < Δ) :
    passageTime M A B (κ * Δ) =
      2 * (π / 2 - arctan ((1 / (A / √κ + B / √κ) * Δ +
        -(A / √κ * (B / √κ)) / (A / √κ + B / √κ)) / √Δ)) / returnRate M (κ * Δ) := by
  have hsκ : 0 < √κ := sqrt_pos.mpr hκ
  have ha : 0 < κ * Δ := mul_pos hκ hΔ
  have hlam := returnRate_pos hM ha
  rw [← passageAngle_eq (div_pos hA hsκ) (div_pos hB hsκ) hΔ, ← passageAngle_scale hκ,
    ← product_eq A B hM ha]
  field_simp

/-! ## The three-rate forecast (Eq. 14) and known mobility ratios (Eq. B3) -/

/-- A cell held at the stable equilibrium of margin mu sits at sqrt mu = lambda / (2 M). -/
theorem sqrt_eq_rate_div {M μ : ℝ} (hM : 0 < M) : √μ = returnRate M μ / (2 * M) := by
  unfold returnRate
  field_simp

/-- Eq. (14). Preparation at the stable equilibrium of margin mu_i gives A = sqrt mu_i, and a
rescue to margin mu_R gives B = sqrt mu_R. With one common mobility the passage time at pulse
margin -a is fixed by three return rates. -/
theorem three_rate {M μi a μR : ℝ} (hM : 0 < M) (ha : 0 < a) :
    passageTime M (√μi) (√μR) a =
      2 / returnRate M a *
        (arctan (returnRate M μi / returnRate M a) +
          arctan (returnRate M μR / returnRate M a)) := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have e1 : returnRate M μi / returnRate M a = √μi / √a := by
    unfold returnRate
    field_simp
  have e2 : returnRate M μR / returnRate M a = √μR / √a := by
    unfold returnRate
    field_simp
  rw [e1, e2]
  unfold passageTime passageAngle returnRate
  field_simp

/-- Eq. (B3). The same forecast when the pulse (Mp), preparation (Mi), mirror (Mm) and rescue (MR)
mobilities differ. -/
theorem known_mobility {Mp Mi Mm MR μi a μR : ℝ} (hMp : 0 < Mp) (hMi : 0 < Mi) (hMm : 0 < Mm)
    (hMR : 0 < MR) (ha : 0 < a) :
    passageTime Mp (√μi) (√μR) a =
      2 * Mm / (Mp * returnRate Mm a) *
        (arctan (Mm * returnRate Mi μi / (Mi * returnRate Mm a)) +
          arctan (Mm * returnRate MR μR / (MR * returnRate Mm a))) := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have e1 : Mm * returnRate Mi μi / (Mi * returnRate Mm a) = √μi / √a := by
    unfold returnRate
    field_simp
  have e2 : Mm * returnRate MR μR / (MR * returnRate Mm a) = √μR / √a := by
    unfold returnRate
    field_simp
  rw [e1, e2]
  unfold passageTime passageAngle returnRate
  field_simp

/-- If the mirror rate obeys lambda_m^2 = L * Delta, the three rates fix the whole line:
m = sqrt L / (lambda_i + lambda_R) and b = - lambda_i lambda_R / (sqrt L (lambda_i + lambda_R)). -/
theorem line_of_rates {L li lR : ℝ} (hL : 0 < L) (hi : 0 < li) (hR : 0 < lR) :
    1 / (li / √L + lR / √L) = √L / (li + lR) ∧
      -(li / √L * (lR / √L)) / (li / √L + lR / √L) = -(li * lR) / (√L * (li + lR)) := by
  have hs : 0 < √L := sqrt_pos.mpr hL
  have h : li + lR ≠ 0 := by positivity
  constructor <;> field_simp

/-- Bias of the equal-mobility forecast. If each mobility is the mirror mobility times 1 + eps,
then Eq. (14) applied to the measured rates equals the true passage time multiplied by
(1 + eps_p) (arctan r_i + arctan r_R) / (arctan (r_i / (1 + eps_i)) + arctan (r_R / (1 + eps_R))),
where r_i and r_R are the measured rate ratios. -/
theorem mobility_bias {Mm εp εi εR μi a μR : ℝ} (hMm : 0 < Mm) (hp : 0 < 1 + εp)
    (hi : 0 < 1 + εi) (hR : 0 < 1 + εR) (hμi : 0 < μi) (ha : 0 < a) (hμR : 0 < μR) :
    2 / returnRate Mm a *
        (arctan (returnRate (Mm * (1 + εi)) μi / returnRate Mm a) +
          arctan (returnRate (Mm * (1 + εR)) μR / returnRate Mm a)) =
      (1 + εp) *
          ((arctan (returnRate (Mm * (1 + εi)) μi / returnRate Mm a) +
              arctan (returnRate (Mm * (1 + εR)) μR / returnRate Mm a)) /
            (arctan (returnRate (Mm * (1 + εi)) μi / returnRate Mm a / (1 + εi)) +
              arctan (returnRate (Mm * (1 + εR)) μR / returnRate Mm a / (1 + εR)))) *
        passageTime (Mm * (1 + εp)) (√μi) (√μR) a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have e1 : returnRate (Mm * (1 + εi)) μi / returnRate Mm a / (1 + εi) = √μi / √a := by
    unfold returnRate
    field_simp
  have e2 : returnRate (Mm * (1 + εR)) μR / returnRate Mm a / (1 + εR) = √μR / √a := by
    unfold returnRate
    field_simp
  have hC : passageAngle (√μi) (√μR) a ≠ 0 :=
    (passageAngle_pos (sqrt_pos.mpr hμi) (sqrt_pos.mpr hμR) ha).ne'
  rw [e1, e2]
  unfold passageTime
  unfold passageAngle at hC ⊢
  generalize arctan (returnRate (Mm * (1 + εi)) μi / returnRate Mm a) +
    arctan (returnRate (Mm * (1 + εR)) μR / returnRate Mm a) = S
  generalize arctan (√μi / √a) + arctan (√μR / √a) = C at hC ⊢
  unfold returnRate
  field_simp

/-! ## A misplaced threshold (response letter, Appendix C.3) -/

/-- Paired route. If the estimated threshold is off by delta, the recovery arm sits at margin
Delta - delta and the passage arm at depth Delta + delta, and the observed product is
2 C(Delta + delta) sqrt ((Delta - delta) / (Delta + delta)). -/
theorem product_threshold_error {M A B Δ δ : ℝ} (hM : 0 < M) (h1 : 0 < Δ - δ) (h2 : 0 < Δ + δ) :
    returnRate M (Δ - δ) * passageTime M A B (Δ + δ) =
      2 * passageAngle A B (Δ + δ) * √((Δ - δ) / (Δ + δ)) := by
  have hs : 0 < √(Δ + δ) := sqrt_pos.mpr h2
  rw [sqrt_div h1.le]
  unfold returnRate passageTime
  field_simp

/-- Three-rate route. With the mirror placed from the estimated threshold, the mirror rate is
measured at margin Delta - delta, and Eq. (14) returns exactly the passage time at depth
Delta - delta, whereas the pulse acts at depth Delta + delta. -/
theorem three_rate_threshold_error {M μi μR Δ δ : ℝ} (hM : 0 < M) (h1 : 0 < Δ - δ) :
    2 / returnRate M (Δ - δ) *
        (arctan (returnRate M μi / returnRate M (Δ - δ)) +
          arctan (returnRate M μR / returnRate M (Δ - δ))) =
      passageTime M (√μi) (√μR) (Δ - δ) :=
  (three_rate hM h1).symm

/-! ## The viable side: equilibria and return rate -/

/-- For mu >= 0 the equilibria of the drift M (mu - x^2) are exactly sqrt mu and - sqrt mu. -/
theorem drift_eq_zero_iff {M μ x : ℝ} (hM : M ≠ 0) (hμ : 0 ≤ μ) :
    M * (μ - x ^ 2) = 0 ↔ x = √μ ∨ x = -√μ := by
  rw [mul_eq_zero, or_iff_right hM, sub_eq_zero]
  constructor
  · intro h
    have h2 : x ^ 2 = √μ ^ 2 := by rw [sq_sqrt hμ]; exact h.symm
    exact sq_eq_sq_iff_eq_or_eq_neg.mp h2
  · rintro (h | h) <;> rw [h] <;> simp [sq_sqrt hμ]

/-- The drift has slope -lambda at the stable equilibrium sqrt mu, so lambda = 2 M sqrt mu is the
exponential return rate of small perturbations. -/
theorem drift_hasDerivAt_stable (M μ : ℝ) :
    HasDerivAt (fun x : ℝ => M * (μ - x ^ 2)) (-returnRate M μ) (√μ) := by
  have h := ((hasDerivAt_pow 2 (√μ)).const_sub μ).const_mul M
  convert h using 1
  unfold returnRate
  norm_num
  ring

/-- At the other equilibrium - sqrt mu the slope is +lambda: it is unstable and bounds the basin. -/
theorem drift_hasDerivAt_unstable (M μ : ℝ) :
    HasDerivAt (fun x : ℝ => M * (μ - x ^ 2)) (returnRate M μ) (-√μ) := by
  have h := ((hasDerivAt_pow 2 (-√μ)).const_sub μ).const_mul M
  convert h using 1
  unfold returnRate
  norm_num
  ring

/-! ## The failing side: the explicit trajectory -/

/-- Trajectory from the entry section under dx/dt = -M (a + x^2):
x(t) = sqrt a * tan (arctan (A / sqrt a) - M sqrt a t). -/
def traj (M A a t : ℝ) : ℝ := √a * tan (arctan (A / √a) - M * √a * t)

/-- It starts on the entry section. -/
theorem traj_zero {A a : ℝ} (M : ℝ) (ha : 0 < a) : traj M A a 0 = A := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold traj
  rw [mul_zero, sub_zero, tan_arctan]
  field_simp

/-- M sqrt a T_c = C(a). -/
theorem mul_passageTime {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    M * √a * passageTime M A B a = passageAngle A B a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold passageTime
  field_simp

/-- Up to the passage time the angle stays inside (-pi/2, pi/2), so the trajectory is finite. -/
theorem traj_angle_mem {M A B a t : ℝ} (hM : 0 < M) (ha : 0 < a) (ht0 : 0 ≤ t)
    (ht : t ≤ passageTime M A B a) :
    arctan (A / √a) - M * √a * t ∈ Set.Ioo (-(π / 2)) (π / 2) := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hden : 0 < M * √a := mul_pos hM hs
  have h1 : M * √a * t ≤ passageAngle A B a := by
    rw [← mul_passageTime A B hM ha]
    exact mul_le_mul_of_nonneg_left ht hden.le
  have h0 : 0 ≤ M * √a * t := mul_nonneg hden.le ht0
  unfold passageAngle at h1
  have hA := arctan_lt_pi_div_two (A / √a)
  have hB := arctan_lt_pi_div_two (B / √a)
  constructor <;> linarith

/-- The trajectory solves dx/dt = -M (a + x^2) on [0, T_c]. -/
theorem traj_hasDerivAt {M A B a t : ℝ} (hM : 0 < M) (ha : 0 < a) (ht0 : 0 ≤ t)
    (ht : t ≤ passageTime M A B a) :
    HasDerivAt (traj M A a) (-M * (a + traj M A a t ^ 2)) t := by
  have hsq : √a ^ 2 = a := sq_sqrt ha.le
  have hmem := traj_angle_mem (A := A) (B := B) hM ha ht0 ht
  have hcos : cos (arctan (A / √a) - M * √a * t) ≠ 0 := (cos_pos_of_mem_Ioo hmem).ne'
  have hθ : HasDerivAt (fun t : ℝ => arctan (A / √a) - M * √a * t) (-(M * √a)) t := by
    simpa using ((hasDerivAt_id t).const_mul (M * √a)).const_sub (arctan (A / √a))
  have h := ((hasDerivAt_tan hcos).comp t hθ).const_mul (√a)
  have h1 : 1 / cos (arctan (A / √a) - M * √a * t) ^ 2 =
      1 + tan (arctan (A / √a) - M * √a * t) ^ 2 := by
    rw [← inv_one_add_tan_sq hcos, one_div, inv_inv]
  have e : -M * (a + traj M A a t ^ 2) =
      √a * (1 / cos (arctan (A / √a) - M * √a * t) ^ 2 * -(M * √a)) := by
    rw [h1]
    unfold traj
    linear_combination M * hsq
  rw [e]
  exact h

/-- The trajectory reaches the commitment section x = -B exactly at the passage time T_c. -/
theorem traj_passageTime {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    traj M A a (passageTime M A B a) = -B := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold traj
  rw [mul_passageTime A B hM ha]
  unfold passageAngle
  rw [show arctan (A / √a) - (arctan (A / √a) + arctan (B / √a)) = -arctan (B / √a) by ring,
    tan_neg, tan_arctan]
  field_simp

/-- Before the passage time the trajectory is still above the commitment section, so T_c is the
first passage time. -/
theorem traj_gt {M A B a t : ℝ} (hM : 0 < M) (ha : 0 < a) (ht0 : 0 ≤ t)
    (ht : t < passageTime M A B a) : -B < traj M A a t := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hden : 0 < M * √a := mul_pos hM hs
  have hmem := traj_angle_mem (A := A) (B := B) hM ha ht0 ht.le
  have hB1 := neg_pi_div_two_lt_arctan (B / √a)
  have hB2 := arctan_lt_pi_div_two (B / √a)
  have hmemB : -arctan (B / √a) ∈ Set.Ioo (-(π / 2)) (π / 2) := by
    constructor <;> linarith
  have hlt : -arctan (B / √a) < arctan (A / √a) - M * √a * t := by
    have h1 : M * √a * t < passageAngle A B a := by
      rw [← mul_passageTime A B hM ha]
      exact mul_lt_mul_of_pos_left ht hden
    unfold passageAngle at h1
    linarith
  have htan := strictMonoOn_tan hmemB hmem hlt
  rw [tan_neg, tan_arctan] at htan
  have e : -B = √a * (-(B / √a)) := by field_simp
  unfold traj
  rw [e]
  exact mul_lt_mul_of_pos_left htan hs

/-! ## The near-threshold limit -/

/-- As the forcing distance tends to zero from above, the product 2 C(Delta) tends to 2 pi. -/
theorem product_tendsto_two_pi {α β : ℝ} (hα : 0 < α) (hβ : 0 < β) :
    Tendsto (fun Δ : ℝ => 2 * passageAngle α β Δ) (𝓝[>] 0) (𝓝 (2 * π)) := by
  have hsqrt : Tendsto (fun Δ : ℝ => √Δ) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have h := (continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
      simpa using h
    · filter_upwards [self_mem_nhdsWithin] with x hx
      exact sqrt_pos.mpr hx
  have hat : ∀ c : ℝ, 0 < c → Tendsto (fun Δ : ℝ => arctan (c / √Δ)) (𝓝[>] 0) (𝓝 (π / 2)) := by
    intro c hc
    have h1 : Tendsto (fun Δ : ℝ => c / √Δ) (𝓝[>] 0) atTop := by
      have h2 := (tendsto_inv_nhdsGT_zero.comp hsqrt).const_mul_atTop hc
      simpa [div_eq_mul_inv] using h2
    exact (tendsto_arctan_atTop.mono_right nhdsWithin_le_nhds).comp h1
  have h := ((hat α hα).add (hat β hβ)).const_mul 2
  have e : 2 * (π / 2 + π / 2) = 2 * π := by ring
  rw [e] at h
  exact h

/-! ## The effective exponent -/

/-- For r > 0, r / (1 + r^2) < arctan r. -/
theorem div_lt_arctan {r : ℝ} (hr : 0 < r) : r / (1 + r ^ 2) < arctan r := by
  have hcont : ContinuousOn (fun x : ℝ => arctan x - x / (1 + x ^ 2)) (Set.Ici 0) := by
    refine (continuous_arctan.sub (continuous_id.div (by fun_prop) fun x => ?_)).continuousOn
    positivity
  have hmono : StrictMonoOn (fun x : ℝ => arctan x - x / (1 + x ^ 2)) (Set.Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcont fun x hx => ?_
    rw [interior_Ici] at hx
    have hx0 : 0 < x := hx
    have h2 : HasDerivAt (fun x : ℝ => 1 + x ^ 2) (2 * x) x := by
      simpa using (hasDerivAt_pow 2 x).const_add 1
    have h3 : HasDerivAt (fun x : ℝ => x / (1 + x ^ 2))
        ((1 * (1 + x ^ 2) - x * (2 * x)) / (1 + x ^ 2) ^ 2) x :=
      (hasDerivAt_id' x).div h2 (by positivity)
    have hd : HasDerivAt (fun x : ℝ => arctan x - x / (1 + x ^ 2))
        (1 / (1 + x ^ 2) - (1 * (1 + x ^ 2) - x * (2 * x)) / (1 + x ^ 2) ^ 2) x :=
      (hasDerivAt_arctan x).sub h3
    rw [hd.deriv]
    have e : 1 / (1 + x ^ 2) - (1 * (1 + x ^ 2) - x * (2 * x)) / (1 + x ^ 2) ^ 2 =
        2 * x ^ 2 / (1 + x ^ 2) ^ 2 := by
      field_simp
      ring
    rw [e]
    positivity
  have h := hmono (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr hr.le) hr
  simp only [arctan_zero, zero_div, sub_zero] at h
  linarith

/-- Effective exponent p = - d ln T_c / d ln a for finite sections, written out. -/
def effExponent (A B a : ℝ) : ℝ :=
  1 / 2 + √a / (2 * passageAngle A B a) * (A / (a + A ^ 2) + B / (a + B ^ 2))

/-- For finite positive sections the effective exponent lies strictly between 1/2 and 1. -/
theorem effExponent_mem {A B a : ℝ} (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    1 / 2 < effExponent A B a ∧ effExponent A B a < 1 := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  have hC := passageAngle_pos hA hB ha
  have hC' := hC.ne'
  have key : ∀ X : ℝ, 0 < X → s * (X / (s ^ 2 + X ^ 2)) < arctan (X / s) := by
    intro X hX
    have h := div_lt_arctan (div_pos hX hs)
    have e : X / s / (1 + (X / s) ^ 2) = s * (X / (s ^ 2 + X ^ 2)) := by
      field_simp
    rwa [e] at h
  have hsum : s * (A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2)) < passageAngle A B (s ^ 2) := by
    have h1 := key A hA
    have h2 := key B hB
    unfold passageAngle
    rw [sqrt_sq hs.le]
    linarith [mul_add s (A / (s ^ 2 + A ^ 2)) (B / (s ^ 2 + B ^ 2))]
  have hS : 0 < A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2) := by positivity
  unfold effExponent
  rw [sqrt_sq hs.le]
  have e2 : s / (2 * passageAngle A B (s ^ 2)) * (A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2)) =
      s * (A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2)) / passageAngle A B (s ^ 2) / 2 := by
    field_simp
  rw [e2]
  have hq : s * (A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2)) / passageAngle A B (s ^ 2) < 1 := by
    rw [div_lt_one hC]
    exact hsum
  have hq0 : 0 < s * (A / (s ^ 2 + A ^ 2) + B / (s ^ 2 + B ^ 2)) / passageAngle A B (s ^ 2) :=
    div_pos (mul_pos hs hS) hC
  constructor <;> linarith

/-- The effective exponent is the logarithmic slope of the passage time in the margin:
d T_c / d a = - p * T_c / a. -/
theorem passageTime_hasDerivAt {M A B a : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    HasDerivAt (fun a : ℝ => passageTime M A B a)
      (-effExponent A B a * passageTime M A B a / a) a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hsq : √a ^ 2 = a := sq_sqrt ha.le
  have hr := hasDerivAt_sqrt ha.ne'
  have hAd : HasDerivAt (fun x : ℝ => arctan (A / √x))
      (1 / (1 + (A / √a) ^ 2) * ((0 * √a - A * (1 / (2 * √a))) / √a ^ 2)) a :=
    ((hasDerivAt_const a A).div hr hs.ne').arctan
  have hBd : HasDerivAt (fun x : ℝ => arctan (B / √x))
      (1 / (1 + (B / √a) ^ 2) * ((0 * √a - B * (1 / (2 * √a))) / √a ^ 2)) a :=
    ((hasDerivAt_const a B).div hr hs.ne').arctan
  have hden : HasDerivAt (fun y : ℝ => M * √y) (M * (1 / (2 * √a))) a := hr.const_mul M
  have h : HasDerivAt (fun x : ℝ => (arctan (A / √x) + arctan (B / √x)) / (M * √x))
      (((1 / (1 + (A / √a) ^ 2) * ((0 * √a - A * (1 / (2 * √a))) / √a ^ 2) +
            1 / (1 + (B / √a) ^ 2) * ((0 * √a - B * (1 / (2 * √a))) / √a ^ 2)) * (M * √a) -
          (arctan (A / √a) + arctan (B / √a)) * (M * (1 / (2 * √a)))) / (M * √a) ^ 2) a :=
    (hAd.add hBd).div hden (mul_pos hM hs).ne'
  have key : -effExponent A B a * passageTime M A B a / a =
      ((1 / (1 + (A / √a) ^ 2) * ((0 * √a - A * (1 / (2 * √a))) / √a ^ 2) +
            1 / (1 + (B / √a) ^ 2) * ((0 * √a - B * (1 / (2 * √a))) / √a ^ 2)) * (M * √a) -
          (arctan (A / √a) + arctan (B / √a)) * (M * (1 / (2 * √a)))) / (M * √a) ^ 2 := by
    have hC := (passageAngle_pos hA hB ha).ne'
    unfold effExponent passageTime
    unfold passageAngle at hC ⊢
    generalize arctan (A / √a) + arctan (B / √a) = C at hC ⊢
    obtain ⟨s, hs', hss⟩ : ∃ s : ℝ, 0 < s ∧ √a = s := ⟨√a, hs, rfl⟩
    have ha' : a = s ^ 2 := by rw [← hss]; exact hsq.symm
    rw [hss]
    subst ha'
    field_simp
    ring
  rw [key]
  exact h

/-! ## Appendix B.2: agreement on the recoverable side does not fix the passage -/

/-- A modified drift: the normal form M (mu - x^2) times a multiplier m x. -/
def modDrift (m : ℝ → ℝ) (M μ x : ℝ) : ℝ := M * (μ - x ^ 2) * m x

/-- If m = 1 on x >= 0, the modified drift equals the normal form there, for every margin. -/
theorem modDrift_of_nonneg {m : ℝ → ℝ} (hm0 : ∀ x, 0 ≤ x → m x = 1) (M μ : ℝ) {x : ℝ}
    (hx : 0 ≤ x) : modDrift m M μ x = M * (μ - x ^ 2) := by
  unfold modDrift
  rw [hm0 x hx, mul_one]

/-- If m never vanishes, the equilibria are unchanged. -/
theorem modDrift_eq_zero_iff {m : ℝ → ℝ} (hm : ∀ x, m x ≠ 0) {M μ x : ℝ} (hM : M ≠ 0)
    (hμ : 0 ≤ μ) : modDrift m M μ x = 0 ↔ x = √μ ∨ x = -√μ := by
  unfold modDrift
  rw [mul_eq_zero, or_iff_left (hm x)]
  exact drift_eq_zero_iff hM hμ

/-- The slope at each stable equilibrium, hence every viable-side return rate, is unchanged. -/
theorem modDrift_hasDerivAt_stable {m : ℝ → ℝ} (hm0 : ∀ x, 0 ≤ x → m x = 1) (M : ℝ) {μ : ℝ}
    (hμ : 0 < μ) : HasDerivAt (modDrift m M μ) (-returnRate M μ) (√μ) := by
  have hs : 0 < √μ := sqrt_pos.mpr hμ
  refine (drift_hasDerivAt_stable M μ).congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hs] with x hx
  exact modDrift_of_nonneg hm0 M μ (le_of_lt hx)

/-- On the failing side the modified speed is M (a + x^2) m x. -/
theorem modDrift_neg (m : ℝ → ℝ) (M a x : ℝ) :
    modDrift m M (-a) x = -(M * (a + x ^ 2) * m x) := by
  unfold modDrift
  ring

/-- For the normal form, the passage time is the integral of dx / (M (a + x^2)) from -B to A. -/
theorem integral_passage {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    ∫ x in (-B)..A, (M * (a + x ^ 2))⁻¹ = passageTime M A B a := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hsq : √a ^ 2 = a := sq_sqrt ha.le
  have hderiv : ∀ x ∈ Set.uIcc (-B) A,
      HasDerivAt (fun x : ℝ => arctan (x / √a) / (M * √a)) ((M * (a + x ^ 2))⁻¹) x := by
    intro x _
    have h1 : HasDerivAt (fun x : ℝ => x / √a) (1 / √a) x := (hasDerivAt_id' x).div_const (√a)
    have h2 : HasDerivAt (fun x : ℝ => arctan (x / √a))
        (1 / (1 + (x / √a) ^ 2) * (1 / √a)) x := h1.arctan
    have h3 := h2.div_const (M * √a)
    have e : (M * (a + x ^ 2))⁻¹ = 1 / (1 + (x / √a) ^ 2) * (1 / √a) / (M * √a) := by
      obtain ⟨s, hs', hss⟩ : ∃ s : ℝ, 0 < s ∧ √a = s := ⟨√a, hs, rfl⟩
      have ha' : a = s ^ 2 := by rw [← hss]; exact hsq.symm
      rw [hss]
      subst ha'
      field_simp
    rw [e]
    exact h3
  have hint : IntervalIntegrable (fun x : ℝ => (M * (a + x ^ 2))⁻¹) MeasureTheory.volume
      (-B) A := by
    refine Continuous.intervalIntegrable ?_ _ _
    exact (continuous_const.mul (continuous_const.add (continuous_pow 2))).inv₀
      (fun x => (show 0 < M * (a + x ^ 2) by positivity).ne')
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  unfold passageTime passageAngle
  rw [neg_div, arctan_neg]
  ring

/-- A continuous multiplier that equals 1 on x >= 0 and exceeds 1 on x < 0 strictly shortens the
passage from A to -B, although nothing on the viable side has changed. -/
theorem integral_modified_lt {m : ℝ → ℝ} (hmc : Continuous m) (hm0 : ∀ x, 0 ≤ x → m x = 1)
    (hm1 : ∀ x, x < 0 → 1 < m x) {M A B a : ℝ} (hM : 0 < M) (ha : 0 < a) (hA : 0 ≤ A)
    (hB : 0 < B) :
    ∫ x in (-B)..A, (M * (a + x ^ 2) * m x)⁻¹ < passageTime M A B a := by
  rw [← integral_passage A B hM ha]
  have hm1' : ∀ x, 1 ≤ m x := fun x => by
    rcases lt_or_ge x 0 with h | h
    · exact (hm1 x h).le
    · exact (hm0 x h).ge
  have hmpos : ∀ x, 0 < m x := fun x => lt_of_lt_of_le one_pos (hm1' x)
  have hab : -B < A := by linarith
  refine intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt hab ?_ ?_ ?_ ?_
  · refine Continuous.continuousOn ?_
    refine Continuous.inv₀
      ((continuous_const.mul (continuous_const.add (continuous_pow 2))).mul hmc) fun x => ?_
    have h1 := hmpos x
    exact (show 0 < M * (a + x ^ 2) * m x by positivity).ne'
  · exact ((continuous_const.mul (continuous_const.add (continuous_pow 2))).inv₀
      (fun x => (show 0 < M * (a + x ^ 2) by positivity).ne')).continuousOn
  · intro x _
    have hpos : 0 < M * (a + x ^ 2) := by positivity
    exact inv_anti₀ hpos (le_mul_of_one_le_right hpos.le (hm1' x))
  · refine ⟨-B, ⟨le_rfl, hab.le⟩, ?_⟩
    have hpos : 0 < M * (a + (-B) ^ 2) := by positivity
    exact inv_strictAnti₀ hpos (lt_mul_of_one_lt_right hpos (hm1 (-B) (by linarith)))

/-- The Appendix B.2 multiplier: 1 + eps * exp (-d / x^2) for x < 0, and 1 for x >= 0.
It is written with Mathlib's glue function expNegInvGlue y = exp (-1 / y) for y > 0 and 0
otherwise, evaluated at y = -(x |x|) / d. -/
def mult (ε d x : ℝ) : ℝ := 1 + ε * expNegInvGlue (-(x * |x|) / d)

theorem mult_of_nonneg {d x : ℝ} (ε : ℝ) (hd : 0 < d) (hx : 0 ≤ x) : mult ε d x = 1 := by
  have h : -(x * |x|) / d ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (mul_nonneg hx (abs_nonneg x))) hd.le
  unfold mult
  rw [expNegInvGlue.zero_of_nonpos h]
  ring

theorem mult_of_neg {d x : ℝ} (ε : ℝ) (hd : 0 < d) (hx : x < 0) :
    mult ε d x = 1 + ε * exp (-d / x ^ 2) := by
  have hx2 : 0 < x ^ 2 := by nlinarith
  have e : -(x * |x|) / d = x ^ 2 / d := by
    rw [abs_of_neg hx]
    ring
  have hy : 0 < x ^ 2 / d := div_pos hx2 hd
  have e2 : -(x ^ 2 / d)⁻¹ = -d / x ^ 2 := by
    field_simp
  unfold mult
  rw [e, expNegInvGlue]
  split_ifs with h
  · exact absurd h (not_le.mpr hy)
  · rw [e2]

theorem continuous_mult (ε d : ℝ) : Continuous (mult ε d) := by
  have hE : Continuous expNegInvGlue := (expNegInvGlue.contDiff (n := 0)).continuous
  unfold mult
  exact continuous_const.add (continuous_const.mul
    (hE.comp ((continuous_id.mul continuous_abs).neg.div_const d)))

theorem one_lt_mult {ε d x : ℝ} (hε : 0 < ε) (hd : 0 < d) (hx : x < 0) : 1 < mult ε d x := by
  rw [mult_of_neg ε hd hx]
  have := mul_pos hε (exp_pos (-d / x ^ 2))
  linarith

/-- Appendix B.2 with the multiplier 1 + eps exp (-d / x^2) on x < 0, for eps, d > 0. For every
margin the modified drift equals the normal form on x >= 0. It has the same equilibria and the
same slope at each stable equilibrium, so all three return rates and both sections are unchanged.
Yet the passage from A to -B is strictly faster than the normal-form passage time. -/
theorem counterexample {ε d M A B a : ℝ} (hε : 0 < ε) (hd : 0 < d) (hM : 0 < M) (ha : 0 < a)
    (hA : 0 ≤ A) (hB : 0 < B) :
    (∀ μ x : ℝ, 0 ≤ x → modDrift (mult ε d) M μ x = M * (μ - x ^ 2)) ∧
    (∀ μ x : ℝ, 0 ≤ μ → (modDrift (mult ε d) M μ x = 0 ↔ x = √μ ∨ x = -√μ)) ∧
    (∀ μ : ℝ, 0 < μ → HasDerivAt (modDrift (mult ε d) M μ) (-returnRate M μ) (√μ)) ∧
    ∫ x in (-B)..A, (M * (a + x ^ 2) * mult ε d x)⁻¹ < passageTime M A B a := by
  have hm0 : ∀ x, 0 ≤ x → mult ε d x = 1 := fun x hx => mult_of_nonneg ε hd hx
  have hm1 : ∀ x, x < 0 → 1 < mult ε d x := fun x hx => one_lt_mult hε hd hx
  have hmne : ∀ x, mult ε d x ≠ 0 := fun x => by
    rcases lt_or_ge x 0 with h | h
    · exact (lt_trans one_pos (hm1 x h)).ne'
    · rw [hm0 x h]
      exact one_ne_zero
  exact ⟨fun μ x hx => modDrift_of_nonneg hm0 M μ hx,
    fun μ x hμ => modDrift_eq_zero_iff hmne hM.ne' hμ,
    fun μ hμ => modDrift_hasDerivAt_stable hm0 M hμ,
    integral_modified_lt (continuous_mult ε d) hm0 hm1 hM ha hA hB⟩

/-- An auxiliary factor equal to exp ((y - d) / y^2) for y > 0. Below d / 2 it is written with the
glue function, which makes it infinitely differentiable on the whole line. -/
def auxFactor (d y : ℝ) : ℝ :=
  if y < d / 2 then expNegInvGlue (y ^ 2 / (d - y)) else exp ((y - d) / y ^ 2)

theorem auxFactor_of_pos {d y : ℝ} (hy : 0 < y) : auxFactor d y = exp ((y - d) / y ^ 2) := by
  unfold auxFactor
  split_ifs with h
  · have hdy : 0 < d - y := by linarith
    have hdy' : d - y ≠ 0 := hdy.ne'
    have hpos : 0 < y ^ 2 / (d - y) := div_pos (by positivity) hdy
    have e : -(y ^ 2 / (d - y))⁻¹ = (y - d) / y ^ 2 := by
      field_simp
      ring
    rw [expNegInvGlue]
    split_ifs with h'
    · exact absurd h' (not_le.mpr hpos)
    · rw [e]
  · rfl

theorem contDiff_auxFactor {d : ℝ} (hd : 0 < d) {n : ℕ∞} : ContDiff ℝ n (auxFactor d) := by
  rw [contDiff_iff_contDiffAt]
  intro y₀
  rcases lt_or_ge y₀ (d / 2) with h | h
  · have hev : auxFactor d =ᶠ[𝓝 y₀] fun y => expNegInvGlue (y ^ 2 / (d - y)) := by
      filter_upwards [Iio_mem_nhds h] with y hy
      have hy' : y < d / 2 := hy
      simp [auxFactor, hy']
    have hne : d - y₀ ≠ 0 := (by linarith : (0 : ℝ) < d - y₀).ne'
    have hin : ContDiffAt ℝ n (fun y : ℝ => y ^ 2 / (d - y)) y₀ :=
      (contDiffAt_id.pow 2).div (contDiffAt_const.sub contDiffAt_id) hne
    exact (expNegInvGlue.contDiff.contDiffAt.comp y₀ hin).congr_of_eventuallyEq hev
  · have hpos : 0 < y₀ := by linarith
    have hev : auxFactor d =ᶠ[𝓝 y₀] fun y => exp ((y - d) / y ^ 2) := by
      filter_upwards [Ioi_mem_nhds hpos] with y hy
      exact auxFactor_of_pos hy
    have hne : y₀ ^ 2 ≠ 0 := by positivity
    have hin : ContDiffAt ℝ n (fun y : ℝ => (y - d) / y ^ 2) y₀ :=
      (contDiffAt_id.sub contDiffAt_const).div (contDiffAt_id.pow 2) hne
    exact (contDiff_exp.contDiffAt.comp y₀ hin).congr_of_eventuallyEq hev

/-- The Appendix B.2 multiplier as a product of two infinitely differentiable factors. -/
theorem mult_eq_smooth {d : ℝ} (ε : ℝ) (hd : 0 < d) (x : ℝ) :
    mult ε d x = 1 + ε * (expNegInvGlue (-x) * auxFactor d (-x)) := by
  rcases lt_or_ge x 0 with hx | hx
  · have hy : 0 < -x := neg_pos.mpr hx
    have hx0 : x ≠ 0 := hx.ne
    have e : -(-x)⁻¹ + (-x - d) / (-x) ^ 2 = -d / x ^ 2 := by
      field_simp
      ring
    rw [mult_of_neg ε hd hx, auxFactor_of_pos hy, expNegInvGlue]
    split_ifs with h
    · exact absurd h (not_le.mpr hy)
    · rw [← exp_add, e]
  · rw [mult_of_nonneg ε hd hx, expNegInvGlue.zero_of_nonpos (neg_nonpos.mpr hx)]
    ring

/-- The paper's multiplier 1 + eps h(x), with h(x) = exp (-d / x^2) for x < 0 and h(x) = 0 for
x >= 0, is differentiable to every order. -/
theorem contDiff_mult (ε : ℝ) {d : ℝ} (hd : 0 < d) {n : ℕ∞} : ContDiff ℝ n (mult ε d) := by
  have h : ContDiff ℝ n (fun x : ℝ => 1 + ε * (expNegInvGlue (-x) * auxFactor d (-x))) :=
    contDiff_const.add (contDiff_const.mul
      ((expNegInvGlue.contDiff.comp contDiff_neg).mul ((contDiff_auxFactor hd).comp contDiff_neg)))
  have e : mult ε d = fun x : ℝ => 1 + ε * (expNegInvGlue (-x) * auxFactor d (-x)) :=
    funext (mult_eq_smooth ε hd)
  rw [e]
  exact h

/-- Appendix B.2, complete form. The paper's own multiplier is infinitely differentiable and has
every property listed in theorem counterexample. -/
theorem counterexample_smooth {ε d M A B a : ℝ} (hε : 0 < ε) (hd : 0 < d) (hM : 0 < M)
    (ha : 0 < a) (hA : 0 ≤ A) (hB : 0 < B) :
    (∀ n : ℕ∞, ContDiff ℝ n (mult ε d)) ∧
    (∀ μ x : ℝ, 0 ≤ x → modDrift (mult ε d) M μ x = M * (μ - x ^ 2)) ∧
    (∀ μ x : ℝ, 0 ≤ μ → (modDrift (mult ε d) M μ x = 0 ↔ x = √μ ∨ x = -√μ)) ∧
    (∀ μ : ℝ, 0 < μ → HasDerivAt (modDrift (mult ε d) M μ) (-returnRate M μ) (√μ)) ∧
    ∫ x in (-B)..A, (M * (a + x ^ 2) * mult ε d x)⁻¹ < passageTime M A B a :=
  ⟨fun _ => contDiff_mult ε hd, counterexample hε hd hM ha hA hB⟩

/-! ## Why those integrals are passage times -/

/-- For a continuous, strictly negative drift f, a trajectory of dx/dt = f x that starts at A
needs exactly the time given by the integral of dx / (-f x) from x(T) to A to reach x(T). -/
theorem time_eq_integral {f x : ℝ → ℝ} {A T : ℝ} (hf : Continuous f) (hneg : ∀ u, f u < 0)
    (hx0 : x 0 = A) (hx : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (f (x t)) t) :
    ∫ u in (x T)..A, (-f u)⁻¹ = T := by
  have hg : Continuous fun u => (-f u)⁻¹ := hf.neg.inv₀ fun u => (neg_pos.mpr (hneg u)).ne'
  have hG : ∀ y, HasDerivAt (fun y => ∫ u in A..y, (-f u)⁻¹) ((-f y)⁻¹) y := fun y =>
    (hg.integral_hasStrictDerivAt A y).hasDerivAt
  have hφ : ∀ t ∈ Set.uIcc 0 T,
      HasDerivAt (fun t => ∫ u in A..(x t), (-f u)⁻¹) (-1) t := by
    intro t ht
    have h := (hG (x t)).comp t (hx t ht)
    have hne : f (x t) ≠ 0 := (hneg (x t)).ne
    have e : (-f (x t))⁻¹ * f (x t) = -1 := by
      rw [inv_neg, neg_mul, inv_mul_cancel₀ hne]
    rw [e] at h
    exact h
  have hint : IntervalIntegrable (fun _ : ℝ => (-1 : ℝ)) MeasureTheory.volume 0 T :=
    intervalIntegrable_const
  have key := intervalIntegral.integral_eq_sub_of_hasDerivAt hφ hint
  beta_reduce at key
  rw [hx0, intervalIntegral.integral_same, sub_zero, intervalIntegral.integral_const] at key
  rw [intervalIntegral.integral_symm, ← key]
  simp

/-- Passage under a modified drift. A trajectory of dx/dt = modDrift m M (-a) x that starts on the
entry section A and is on the commitment section -B at time T took
T = integral of dx / (M (a + x^2) m x) from -B to A. -/
theorem modified_passage_time {m x : ℝ → ℝ} {M A B a T : ℝ} (hmc : Continuous m)
    (hmpos : ∀ u, 0 < m u) (hM : 0 < M) (ha : 0 < a) (hx0 : x 0 = A) (hxT : x T = -B)
    (hx : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (modDrift m M (-a) (x t)) t) :
    T = ∫ u in (-B)..A, (M * (a + u ^ 2) * m u)⁻¹ := by
  have hf : Continuous fun u => modDrift m M (-a) u := by
    unfold modDrift
    fun_prop
  have hneg : ∀ u, modDrift m M (-a) u < 0 := fun u => by
    have h1 := hmpos u
    rw [modDrift_neg]
    exact neg_neg_of_pos (by positivity)
  have h := time_eq_integral hf hneg hx0 hx
  rw [hxT] at h
  rw [← h]
  refine intervalIntegral.integral_congr fun u _ => ?_
  rw [modDrift_neg, neg_neg]

/-- Appendix B.2 in terms of trajectories. Under a continuous multiplier that equals 1 on x >= 0
and exceeds 1 on x < 0, a trajectory from the entry section reaches the commitment section
strictly earlier than the normal-form passage time, although every viable-side measurement is
unchanged. -/
theorem modified_arrives_early {m x : ℝ → ℝ} {M A B a T : ℝ} (hmc : Continuous m)
    (hm0 : ∀ u, 0 ≤ u → m u = 1) (hm1 : ∀ u, u < 0 → 1 < m u) (hM : 0 < M) (ha : 0 < a)
    (hA : 0 ≤ A) (hB : 0 < B) (hx0 : x 0 = A) (hxT : x T = -B)
    (hx : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (modDrift m M (-a) (x t)) t) :
    T < passageTime M A B a := by
  have hmpos : ∀ u, 0 < m u := fun u => by
    rcases lt_or_ge u 0 with h | h
    · exact lt_trans one_pos (hm1 u h)
    · rw [hm0 u h]
      exact one_pos
  rw [modified_passage_time hmc hmpos hM ha hx0 hxT hx]
  exact integral_modified_lt hmc hm0 hm1 hM ha hA hB

/-- Consistency check on the normal form itself: the explicit trajectory and the integral give
the same passage time. -/
theorem normal_form_consistent {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    traj M A a (passageTime M A B a) = -B ∧
      ∫ x in (-B)..A, (M * (a + x ^ 2))⁻¹ = passageTime M A B a :=
  ⟨traj_passageTime A B hM ha, integral_passage A B hM ha⟩

/-- Any trajectory of the normal form that starts on the entry section A and is on the commitment
section -B at time T has T = T_c. So T_c is the passage time of every solution, not only of the
explicit one. -/
theorem normal_form_passage_time {x : ℝ → ℝ} {M A B a T : ℝ} (hM : 0 < M) (ha : 0 < a)
    (hx0 : x 0 = A) (hxT : x T = -B)
    (hx : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (-M * (a + x t ^ 2)) t) :
    T = passageTime M A B a := by
  have hf : Continuous fun u : ℝ => -M * (a + u ^ 2) := by fun_prop
  have hneg : ∀ u : ℝ, -M * (a + u ^ 2) < 0 := fun u => by
    have h1 : 0 < M * (a + u ^ 2) := by positivity
    linarith
  have h := time_eq_integral hf hneg hx0 hx
  rw [hxT] at h
  rw [← h, ← integral_passage A B hM ha]
  refine intervalIntegral.integral_congr fun u _ => ?_
  show (-(-M * (a + u ^ 2)))⁻¹ = (M * (a + u ^ 2))⁻¹
  rw [neg_mul, neg_neg]

/-- Trajectories that stay in the region x >= 0 are trajectories of the modified field too. -/
theorem positive_region_trajectory {m x : ℝ → ℝ} (hm0 : ∀ u, 0 ≤ u → m u = 1) {M μ t : ℝ}
    (hpos : 0 ≤ x t) (hx : HasDerivAt x (M * (μ - x t ^ 2)) t) :
    HasDerivAt x (modDrift m M μ (x t)) t := by
  rw [modDrift_of_nonneg hm0 M μ hpos]
  exact hx

/-- Appendix B.2, headline form. Under the multiplier 1 + eps exp (-d / x^2) on x < 0, a trajectory
from the entry section that is on the commitment section at time T has T < T_c, while every
viable-side quantity is unchanged (theorem counterexample). -/
theorem counterexample_arrives_early {x : ℝ → ℝ} {ε d M A B a T : ℝ} (hε : 0 < ε) (hd : 0 < d)
    (hM : 0 < M) (ha : 0 < a) (hA : 0 ≤ A) (hB : 0 < B) (hx0 : x 0 = A) (hxT : x T = -B)
    (hx : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (modDrift (mult ε d) M (-a) (x t)) t) :
    T < passageTime M A B a :=
  modified_arrives_early (continuous_mult ε d) (fun _ hu => mult_of_nonneg ε hd hu)
    (fun _ hu => one_lt_mult hε hd hu) hM ha hA hB hx0 hxT hx

/-! ## More on the straight-line form (Eqs. 9 to 11, Appendix B.1) -/

/-- An angle in (0, pi) is determined by its cotangent. -/
theorem angle_eq_of_mem_Ioo {θ : ℝ} (h0 : 0 < θ) (hπ : θ < π) :
    θ = π / 2 - arctan (cos θ / sin θ) := by
  have htan : tan (π / 2 - θ) = cos θ / sin θ := by
    rw [tan_eq_sin_div_cos, sin_pi_div_two_sub, cos_pi_div_two_sub]
  rw [← htan, arctan_tan (by linarith) (by linarith)]
  ring

/-- Converse of the affine criterion. If an angle theta in (0, pi), that is a product
Lambda = 2 theta in (0, 2 pi), satisfies sqrt Delta * cot theta = m Delta + b for the line of the
sections alpha and beta, then theta is the passage angle of those sections. -/
theorem affine_converse {α β Δ θ : ℝ} (hα : 0 < α) (hβ : 0 < β) (hΔ : 0 < Δ) (h0 : 0 < θ)
    (hπ : θ < π) (h : √Δ * (cos θ / sin θ) = 1 / (α + β) * Δ + -(α * β) / (α + β)) :
    θ = passageAngle α β Δ := by
  have hs : 0 < √Δ := sqrt_pos.mpr hΔ
  have hcot : cos θ / sin θ = (1 / (α + β) * Δ + -(α * β) / (α + β)) / √Δ := by
    rw [eq_div_iff hs.ne', mul_comm]
    exact h
  rw [passageAngle_eq hα hβ hΔ, ← hcot]
  exact angle_eq_of_mem_Ioo h0 hπ

/-- Eq. (10). The sections are recovered from the line, uniquely up to exchange. -/
theorem sections_unique {α β : ℝ} (hβ : 0 < β) (hαβ : β ≤ α) :
    α = (1 + √(1 + 4 * (1 / (α + β)) * (-(α * β) / (α + β)))) / (2 * (1 / (α + β))) ∧
    β = (1 - √(1 + 4 * (1 / (α + β)) * (-(α * β) / (α + β)))) / (2 * (1 / (α + β))) := by
  have hα : 0 < α := lt_of_lt_of_le hβ hαβ
  have hsum : 0 < α + β := by positivity
  have hD := (affine_admissible hα hβ).2.2
  have hq : 0 ≤ (α - β) / (α + β) := div_nonneg (by linarith) hsum.le
  rw [hD, sqrt_sq hq]
  constructor <;> field_simp <;> ring

/-- Two distinct exact products determine the line. A third then tests it. -/
theorem line_of_two_points {m b Δ₁ Δ₂ Y₁ Y₂ : ℝ} (hne : Δ₁ ≠ Δ₂) (h1 : Y₁ = m * Δ₁ + b)
    (h2 : Y₂ = m * Δ₂ + b) :
    m = (Y₁ - Y₂) / (Δ₁ - Δ₂) ∧ b = (Δ₁ * Y₂ - Δ₂ * Y₁) / (Δ₁ - Δ₂) := by
  have h : Δ₁ - Δ₂ ≠ 0 := sub_ne_zero.mpr hne
  subst h1 h2
  constructor <;> field_simp <;> ring

/-- Eq. (11). The transformation amplifies an error in the product by
dY / dLambda = - sqrt Delta / (2 sin^2 (Lambda / 2)), which diverges as Lambda tends to 2 pi. -/
theorem transform_hasDerivAt {Δ Λ : ℝ} (hsin : sin (Λ / 2) ≠ 0) :
    HasDerivAt (fun Λ : ℝ => √Δ * (cos (Λ / 2) / sin (Λ / 2)))
      (-√Δ / (2 * sin (Λ / 2) ^ 2)) Λ := by
  have hh : HasDerivAt (fun Λ : ℝ => Λ / 2) (1 / 2) Λ := (hasDerivAt_id' Λ).div_const 2
  have hc : HasDerivAt (fun Λ : ℝ => cos (Λ / 2)) (-sin (Λ / 2) * (1 / 2)) Λ := hh.cos
  have hsn : HasDerivAt (fun Λ : ℝ => sin (Λ / 2)) (cos (Λ / 2) * (1 / 2)) Λ := hh.sin
  have h : HasDerivAt (fun Λ : ℝ => √Δ * (cos (Λ / 2) / sin (Λ / 2)))
      (√Δ * ((-sin (Λ / 2) * (1 / 2) * sin (Λ / 2) - cos (Λ / 2) * (cos (Λ / 2) * (1 / 2))) /
        sin (Λ / 2) ^ 2)) Λ := (hc.div hsn hsin).const_mul (√Δ)
  have num : -sin (Λ / 2) * (1 / 2) * sin (Λ / 2) - cos (Λ / 2) * (cos (Λ / 2) * (1 / 2)) =
      -(1 / 2) := by
    linear_combination (-(1 : ℝ) / 2) * sin_sq_add_cos_sq (Λ / 2)
  rw [num] at h
  have e : -√Δ / (2 * sin (Λ / 2) ^ 2) = √Δ * (-(1 / 2) / sin (Λ / 2) ^ 2) := by
    field_simp
  rw [e]
  exact h

/-! ## First-order sensitivity to a misplaced threshold (response letter) -/

/-- The weights of the mobility formula add up to the effective exponent: 2 p = 1 + w_i + w_R,
with w = r / ((1 + r^2) C) for r = A / sqrt a and r = B / sqrt a. -/
theorem two_effExponent {A B a : ℝ} (hA : 0 < A) (hB : 0 < B) (ha : 0 < a) :
    2 * effExponent A B a =
      1 + A / √a / ((1 + (A / √a) ^ 2) * passageAngle A B a) +
        B / √a / ((1 + (B / √a) ^ 2) * passageAngle A B a) := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  have hC := (passageAngle_pos hA hB ha).ne'
  unfold effExponent
  rw [sqrt_sq hs.le]
  field_simp
  ring

/-- Three-rate route, first order. With the mirror at margin Delta - delta and the pulse at depth
Delta + delta, forecast divided by truth has derivative 2 p / Delta in delta at delta = 0. -/
theorem three_rate_sensitivity {M A B Δ : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) (hΔ : 0 < Δ) :
    HasDerivAt (fun δ : ℝ => passageTime M A B (Δ - δ) / passageTime M A B (Δ + δ))
      (2 * effExponent A B Δ / Δ) 0 := by
  have hT := passageTime_hasDerivAt (M := M) hM hA hB hΔ
  have h1 : HasDerivAt (fun δ : ℝ => Δ - δ) (-1) 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).const_sub Δ
  have h2 : HasDerivAt (fun δ : ℝ => Δ + δ) 1 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).const_add Δ
  have hT1 : HasDerivAt (fun a : ℝ => passageTime M A B a)
      (-effExponent A B Δ * passageTime M A B Δ / Δ) (Δ - 0) := by rwa [sub_zero]
  have hT2 : HasDerivAt (fun a : ℝ => passageTime M A B a)
      (-effExponent A B Δ * passageTime M A B Δ / Δ) (Δ + 0) := by rwa [add_zero]
  have f1 : HasDerivAt (fun δ : ℝ => passageTime M A B (Δ - δ))
      (-effExponent A B Δ * passageTime M A B Δ / Δ * -1) 0 := hT1.comp 0 h1
  have f2 : HasDerivAt (fun δ : ℝ => passageTime M A B (Δ + δ))
      (-effExponent A B Δ * passageTime M A B Δ / Δ * 1) 0 := hT2.comp 0 h2
  have hTne : passageTime M A B Δ ≠ 0 := (passageTime_bounds hM hA hB hΔ).1.ne'
  have hden : passageTime M A B (Δ + 0) ≠ 0 := by rwa [add_zero]
  have h : HasDerivAt (fun δ : ℝ => passageTime M A B (Δ - δ) / passageTime M A B (Δ + δ))
      ((-effExponent A B Δ * passageTime M A B Δ / Δ * -1 * passageTime M A B (Δ + 0) -
          passageTime M A B (Δ - 0) * (-effExponent A B Δ * passageTime M A B Δ / Δ * 1)) /
        passageTime M A B (Δ + 0) ^ 2) 0 := f1.div f2 hden
  rw [add_zero, sub_zero] at h
  have e : 2 * effExponent A B Δ / Δ =
      (-effExponent A B Δ * passageTime M A B Δ / Δ * -1 * passageTime M A B Δ -
          passageTime M A B Δ * (-effExponent A B Δ * passageTime M A B Δ / Δ * 1)) /
        passageTime M A B Δ ^ 2 := by
    field_simp
    ring
  rw [e]
  exact h

/-- Paired route, first order. The observed product divided by the true product has derivative
-(1/2 + p) / Delta in delta at delta = 0. -/
theorem product_sensitivity {M A B Δ : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) (hΔ : 0 < Δ) :
    HasDerivAt (fun δ : ℝ => returnRate M (Δ - δ) * passageTime M A B (Δ + δ) /
        (returnRate M Δ * passageTime M A B Δ))
      (-(1 / 2 + effExponent A B Δ) / Δ) 0 := by
  have hs : 0 < √Δ := sqrt_pos.mpr hΔ
  have hsq : √Δ ^ 2 = Δ := sq_sqrt hΔ.le
  have hT := passageTime_hasDerivAt (M := M) hM hA hB hΔ
  have h1 : HasDerivAt (fun δ : ℝ => Δ - δ) (-1) 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).const_sub Δ
  have h2 : HasDerivAt (fun δ : ℝ => Δ + δ) 1 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).const_add Δ
  have hT2 : HasDerivAt (fun a : ℝ => passageTime M A B a)
      (-effExponent A B Δ * passageTime M A B Δ / Δ) (Δ + 0) := by rwa [add_zero]
  have hr1 : HasDerivAt (fun a : ℝ => √a) (1 / (2 * √Δ)) (Δ - 0) := by
    rw [sub_zero]
    exact hasDerivAt_sqrt hΔ.ne'
  have f1 : HasDerivAt (fun δ : ℝ => returnRate M (Δ - δ)) (2 * M * (1 / (2 * √Δ) * -1)) 0 :=
    (hr1.comp 0 h1).const_mul (2 * M)
  have f2 : HasDerivAt (fun δ : ℝ => passageTime M A B (Δ + δ))
      (-effExponent A B Δ * passageTime M A B Δ / Δ * 1) 0 := hT2.comp 0 h2
  have h : HasDerivAt (fun δ : ℝ => returnRate M (Δ - δ) * passageTime M A B (Δ + δ) /
        (returnRate M Δ * passageTime M A B Δ))
      ((2 * M * (1 / (2 * √Δ) * -1) * passageTime M A B (Δ + 0) +
          returnRate M (Δ - 0) * (-effExponent A B Δ * passageTime M A B Δ / Δ * 1)) /
        (returnRate M Δ * passageTime M A B Δ)) 0 :=
    (f1.mul f2).div_const _
  rw [add_zero, sub_zero] at h
  have hTne : passageTime M A B Δ ≠ 0 := (passageTime_bounds hM hA hB hΔ).1.ne'
  have e : -(1 / 2 + effExponent A B Δ) / Δ =
      (2 * M * (1 / (2 * √Δ) * -1) * passageTime M A B Δ +
          returnRate M Δ * (-effExponent A B Δ * passageTime M A B Δ / Δ * 1)) /
        (returnRate M Δ * passageTime M A B Δ) := by
    unfold returnRate
    generalize passageTime M A B Δ = T at hTne ⊢
    generalize effExponent A B Δ = p
    obtain ⟨s, hs', hss⟩ : ∃ s : ℝ, 0 < s ∧ √Δ = s := ⟨√Δ, hs, rfl⟩
    have hΔ' : Δ = s ^ 2 := by rw [← hss]; exact hsq.symm
    rw [hss]
    subst hΔ'
    field_simp
    ring
  rw [e]
  exact h

/-! ## Section 4.4 and Appendix B.2: further exact statements -/

/-- Eq. (7) in forcing units. With margin kappa (F_c - F), the recovery rate at F_c - Delta times
the passage time at F_c + Delta is 2 C for the scaled sections A / sqrt kappa and B / sqrt kappa. -/
theorem mirror_product {M κ A B Fc Δ : ℝ} (hM : 0 < M) (hκ : 0 < κ) (hΔ : 0 < Δ) :
    returnRate M (κ * (Fc - (Fc - Δ))) * passageTime M A B (-(κ * (Fc - (Fc + Δ)))) =
      2 * passageAngle (A / √κ) (B / √κ) Δ := by
  have e1 : κ * (Fc - (Fc - Δ)) = κ * Δ := by ring
  have e2 : -(κ * (Fc - (Fc + Δ))) = κ * Δ := by ring
  rw [e1, e2, product_eq A B hM (mul_pos hκ hΔ), passageAngle_scale hκ]

/-- lambda^2 is linear in the forcing: lambda^2 = 4 M^2 kappa (F_c - F). -/
theorem rate_sq_linear {M κ Fc F : ℝ} (h : 0 ≤ κ * (Fc - F)) :
    returnRate M (κ * (Fc - F)) ^ 2 = 4 * M ^ 2 * κ * (Fc - F) := by
  unfold returnRate
  rw [mul_pow, sq_sqrt h]
  ring

/-- A straight lambda^2 line does not separately identify mobility and margin: the pairs
(M, mu) = (1, t) and (1 + t, t / (1 + t)^2) give the same lambda^2 = 4 t. -/
theorem rate_sq_not_identifying {t : ℝ} (ht : 0 < t) :
    returnRate 1 t ^ 2 = 4 * t ∧ returnRate (1 + t) (t / (1 + t) ^ 2) ^ 2 = 4 * t := by
  have h1 : (0 : ℝ) < 1 + t := by linarith
  have h2 : (0 : ℝ) ≤ t / (1 + t) ^ 2 := by positivity
  constructor
  · unfold returnRate
    rw [mul_pow, sq_sqrt ht.le]
    ring
  · unfold returnRate
    rw [mul_pow, sq_sqrt h2]
    field_simp
    ring

/-- If the viable-side and passage mobilities differ, the product carries their ratio. -/
theorem product_unequal_mobility {Mv Mp a : ℝ} (A B : ℝ) (hMp : 0 < Mp) (ha : 0 < a) :
    returnRate Mv a * passageTime Mp A B a = Mv / Mp * (2 * passageAngle A B a) := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold returnRate passageTime
  field_simp

/-- Example: a mobility M(mu) = 1 + c mu gives the finite multiplier (1 + c a) / (1 - c a). -/
theorem product_linear_mobility {c a : ℝ} (A B : ℝ) (ha : 0 < a) (hc : c * a < 1) :
    returnRate (1 + c * a) a * passageTime (1 - c * a) A B a =
      (1 + c * a) / (1 - c * a) * (2 * passageAngle A B a) :=
  product_unequal_mobility A B (by linarith) ha

/-- A kink in the forcing map, with margin slope kappa_minus on the viable side and kappa_plus on
the failing side, rescales the product by sqrt (kappa_minus / kappa_plus). -/
theorem product_kink {M κm κp Δ : ℝ} (A B : ℝ) (hM : 0 < M) (hκm : 0 < κm) (hκp : 0 < κp)
    (hΔ : 0 < Δ) :
    returnRate M (κm * Δ) * passageTime M A B (κp * Δ) =
      √(κm / κp) * (2 * passageAngle A B (κp * Δ)) := by
  have hsΔ : 0 < √Δ := sqrt_pos.mpr hΔ
  have hsp : 0 < √κp := sqrt_pos.mpr hκp
  unfold returnRate passageTime
  rw [sqrt_mul hκm.le, sqrt_mul hκp.le, sqrt_div hκm.le]
  field_simp

/-- A slope ratio of 1.20 shifts the product by 9.54 percent: 1.0954 < sqrt 1.2 < 1.0955. -/
theorem kink_example : (1.0954 : ℝ) < √1.2 ∧ √(1.2 : ℝ) < 1.0955 := by
  constructor
  · rw [lt_sqrt (by norm_num)]
    norm_num
  · rw [sqrt_lt' (by norm_num)]
    norm_num

/-- Section 4.3 example. With M = a = A = 1 the sections B = 1 and B = 2 share the return rate
lambda = 2 but have passage times pi / 2 and pi / 4 + arctan 2. -/
theorem same_rate_different_time :
    returnRate 1 1 = 2 ∧ passageTime 1 1 1 1 = π / 2 ∧ passageTime 1 1 2 1 = π / 4 + arctan 2 := by
  refine ⟨?_, ?_, ?_⟩
  · simp [returnRate]
  · simp [passageTime, passageAngle, arctan_one]
    ring
  · simp [passageTime, passageAngle, arctan_one]

/-- Appendix B.2, rescue basin. Under a persistent rescue to margin B^2 the coordinate
z = (x - B) / (x + B) obeys dz/dt = -2 M B z. So every state above -B relaxes to +B, and -B is
the exit section. -/
theorem rescue_coordinate {x : ℝ → ℝ} {M B t : ℝ} (hx : HasDerivAt x (M * (B ^ 2 - x t ^ 2)) t)
    (hne : x t + B ≠ 0) :
    HasDerivAt (fun t => (x t - B) / (x t + B)) (-2 * M * B * ((x t - B) / (x t + B))) t := by
  have h : HasDerivAt (fun t => (x t - B) / (x t + B))
      ((M * (B ^ 2 - x t ^ 2) * (x t + B) - (x t - B) * (M * (B ^ 2 - x t ^ 2))) /
        (x t + B) ^ 2) t :=
    (hx.sub_const B).div (hx.add_const B) hne
  have e : -2 * M * B * ((x t - B) / (x t + B)) =
      (M * (B ^ 2 - x t ^ 2) * (x t + B) - (x t - B) * (M * (B ^ 2 - x t ^ 2))) /
        (x t + B) ^ 2 := by
    field_simp
    ring
  rw [e]
  exact h

/-- Appendix B.2, time-dependent pulse mobility. If tau is the accumulated mobility, with
d tau / dt = Mp, then x = sqrt a * tan (arctan (A / sqrt a) - sqrt a * tau) solves
dx/dt = -Mp (a + x^2). -/
theorem clock_hasDerivAt {τ : ℝ → ℝ} {Mp A a t : ℝ} (ha : 0 < a) (hτ : HasDerivAt τ Mp t)
    (hmem : arctan (A / √a) - √a * τ t ∈ Set.Ioo (-(π / 2)) (π / 2)) :
    HasDerivAt (fun t => √a * tan (arctan (A / √a) - √a * τ t))
      (-Mp * (a + (√a * tan (arctan (A / √a) - √a * τ t)) ^ 2)) t := by
  have hsq : √a ^ 2 = a := sq_sqrt ha.le
  have hcos : cos (arctan (A / √a) - √a * τ t) ≠ 0 := (cos_pos_of_mem_Ioo hmem).ne'
  have hθ : HasDerivAt (fun t : ℝ => arctan (A / √a) - √a * τ t) (-(√a * Mp)) t :=
    (hτ.const_mul (√a)).const_sub (arctan (A / √a))
  have h := ((hasDerivAt_tan hcos).comp t hθ).const_mul (√a)
  have h1 : 1 / cos (arctan (A / √a) - √a * τ t) ^ 2 =
      1 + tan (arctan (A / √a) - √a * τ t) ^ 2 := by
    rw [← inv_one_add_tan_sq hcos, one_div, inv_inv]
  have e : -Mp * (a + (√a * tan (arctan (A / √a) - √a * τ t)) ^ 2) =
      √a * (1 / cos (arctan (A / √a) - √a * τ t) ^ 2 * -(√a * Mp)) := by
    rw [h1]
    linear_combination Mp * hsq
  rw [e]
  exact h

/-- That trajectory is on the commitment section exactly when the accumulated mobility reaches
C(a) / sqrt a. So with a time-dependent mobility the clock is the integral of the mobility. -/
theorem clock_passage {A B a τT : ℝ} (ha : 0 < a) (h : √a * τT = passageAngle A B a) :
    √a * tan (arctan (A / √a) - √a * τT) = -B := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  rw [h]
  unfold passageAngle
  rw [show arctan (A / √a) - (arctan (A / √a) + arctan (B / √a)) = -arctan (B / √a) by ring,
    tan_neg, tan_arctan]
  field_simp

/-- Appendix B.2, speed bound. If the multiplier stays between 1 - eps and 1 + eps over the whole
transit, with eps < 1, the passage time stays between T_0 / (1 + eps) and T_0 / (1 - eps). -/
theorem passage_speed_bound {m : ℝ → ℝ} {ε M A B a : ℝ} (hmc : Continuous m) (hε1 : ε < 1)
    (hlo : ∀ x, 1 - ε ≤ m x) (hhi : ∀ x, m x ≤ 1 + ε) (hM : 0 < M) (ha : 0 < a) (hAB : -B ≤ A) :
    passageTime M A B a / (1 + ε) ≤ ∫ x in (-B)..A, (M * (a + x ^ 2) * m x)⁻¹ ∧
      ∫ x in (-B)..A, (M * (a + x ^ 2) * m x)⁻¹ ≤ passageTime M A B a / (1 - ε) := by
  have h2ε : 0 < 1 - ε := by linarith
  have hmpos : ∀ x, 0 < m x := fun x => lt_of_lt_of_le h2ε (hlo x)
  have h1ε : 0 < 1 + ε := lt_of_lt_of_le (hmpos 0) (hhi 0)
  have hc0 : Continuous fun x : ℝ => (M * (a + x ^ 2))⁻¹ :=
    (continuous_const.mul (continuous_const.add (continuous_pow 2))).inv₀
      (fun x => (show 0 < M * (a + x ^ 2) by positivity).ne')
  have hc1 : Continuous fun x : ℝ => (M * (a + x ^ 2) * m x)⁻¹ :=
    ((continuous_const.mul (continuous_const.add (continuous_pow 2))).mul hmc).inv₀
      (fun x => (mul_pos (show 0 < M * (a + x ^ 2) by positivity) (hmpos x)).ne')
  rw [← integral_passage A B hM ha, ← intervalIntegral.integral_div,
    ← intervalIntegral.integral_div]
  constructor
  · refine intervalIntegral.integral_mono_on hAB ((hc0.div_const _).intervalIntegrable _ _)
      (hc1.intervalIntegrable _ _) fun x _ => ?_
    have hP : 0 < M * (a + x ^ 2) := by positivity
    rw [div_eq_mul_inv, ← mul_inv]
    exact inv_anti₀ (mul_pos hP (hmpos x)) (mul_le_mul_of_nonneg_left (hhi x) hP.le)
  · refine intervalIntegral.integral_mono_on hAB (hc1.intervalIntegrable _ _)
      ((hc0.div_const _).intervalIntegrable _ _) fun x _ => ?_
    have hP : 0 < M * (a + x ^ 2) := by positivity
    rw [div_eq_mul_inv, ← mul_inv]
    exact inv_anti₀ (mul_pos hP h2ε) (mul_le_mul_of_nonneg_left (hlo x) hP.le)

/-! ## Eq. (15): the transit offset near threshold -/

/-- arctan t / t tends to 1 as t tends to 0. -/
theorem tendsto_arctan_div : Tendsto (fun t : ℝ => arctan t / t) (𝓝[≠] 0) (𝓝 1) := by
  have h := hasDerivAt_iff_tendsto_slope_zero.mp (hasDerivAt_arctan 0)
  simpa [div_eq_inv_mul] using h

/-- Eq. (15), limit form. As the margin tends to zero, T_c - 2 pi / lambda tends to
-(1 / M) (1 / A + 1 / B): the finite sections subtract a transit offset from the bottleneck time. -/
theorem passageTime_offset {M A B : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => passageTime M A B a - 2 * π / returnRate M a) (𝓝[>] 0)
      (𝓝 (-(1 / M * (1 / A + 1 / B)))) := by
  have hsqrt : Tendsto (fun a : ℝ => √a) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have h := (continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
      simpa using h
    · filter_upwards [self_mem_nhdsWithin] with x hx
      exact sqrt_pos.mpr hx
  have key : ∀ X : ℝ, 0 < X →
      Tendsto (fun a : ℝ => arctan (√a / X) / √a) (𝓝[>] 0) (𝓝 (1 / X)) := by
    intro X hX
    have h1 : Tendsto (fun a : ℝ => √a / X) (𝓝[>] 0) (𝓝[≠] 0) := by
      refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
      · have h := (hsqrt.mono_right nhdsWithin_le_nhds).div_const X
        simpa using h
      · filter_upwards [self_mem_nhdsWithin] with x hx
        exact (div_pos (sqrt_pos.mpr hx) hX).ne'
    have h2 := (tendsto_arctan_div.comp h1).div_const X
    refine h2.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x hx
    have hs : 0 < √x := sqrt_pos.mpr hx
    simp only [Function.comp]
    field_simp
  have h := ((key A hA).add (key B hB)).const_mul (-(1 / M))
  have e : -(1 / M) * (1 / A + 1 / B) = -(1 / M * (1 / A + 1 / B)) := by ring
  rw [e] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with a ha
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hA' : arctan (A / √a) = π / 2 - arctan (√a / A) := by
    rw [← arctan_inv_of_pos (div_pos hs hA), inv_div]
  have hB' : arctan (B / √a) = π / 2 - arctan (√a / B) := by
    rw [← arctan_inv_of_pos (div_pos hs hB), inv_div]
  unfold passageTime passageAngle returnRate
  rw [hA', hB']
  field_simp
  ring

/-! ## Eq. (13) as printed, with the two-argument arctangent -/

/-- atan2 (y, x): the argument, in (-pi, pi], of the point (x, y), that is of x + i y. -/
def atan2 (y x : ℝ) : ℝ := Complex.arg ⟨x, y⟩

/-- For r > 0 and an angle theta in (0, pi), atan2 (r sin theta, r cos theta) = theta. -/
theorem atan2_polar {r θ : ℝ} (hr : 0 < r) (h0 : 0 < θ) (hπ : θ < π) :
    atan2 (r * sin θ) (r * cos θ) = θ := by
  have h := Complex.arg_mul_cos_add_sin_mul_I hr (θ := θ) ⟨by linarith [pi_pos], hπ.le⟩
  have e : (⟨r * cos θ, r * sin θ⟩ : ℂ) =
      (r : ℂ) * (Complex.cos θ + Complex.sin θ * Complex.I) := by
    apply Complex.ext <;> simp [Complex.cos_ofReal_re, Complex.sin_ofReal_re]
  unfold atan2
  rw [e]
  exact h

/-- The curve inverse of Appendix B.1: the passage angle is atan2 (sqrt Delta, m Delta + b). -/
theorem passageAngle_eq_atan2 {α β Δ : ℝ} (hα : 0 < α) (hβ : 0 < β) (hΔ : 0 < Δ) :
    passageAngle α β Δ = atan2 (√Δ) (1 / (α + β) * Δ + -(α * β) / (α + β)) := by
  have hC0 := passageAngle_pos hα hβ hΔ
  have hCπ := passageAngle_lt_pi α β Δ
  have hsin : 0 < sin (passageAngle α β Δ) := sin_pos_of_pos_of_lt_pi hC0 hCπ
  have hs : 0 < √Δ := sqrt_pos.mpr hΔ
  have haff := affine_identity hα hβ hΔ
  have hx : √Δ / sin (passageAngle α β Δ) * cos (passageAngle α β Δ) =
      1 / (α + β) * Δ + -(α * β) / (α + β) := by
    have e : √Δ / sin (passageAngle α β Δ) * cos (passageAngle α β Δ) =
        √Δ * (cos (passageAngle α β Δ) / sin (passageAngle α β Δ)) := by ring
    rw [e, haff]
    ring
  have hy : √Δ / sin (passageAngle α β Δ) * sin (passageAngle α β Δ) = √Δ := by
    field_simp
  have h := atan2_polar (div_pos hs hsin) hC0 hCπ
  rw [hx, hy] at h
  exact h.symm

/-- Eq. (13) as printed: T_c = 2 atan2 (sqrt Delta, m Delta + b) / lambda. -/
theorem forecast_eq_atan2 {M κ A B Δ : ℝ} (hM : 0 < M) (hκ : 0 < κ) (hA : 0 < A) (hB : 0 < B)
    (hΔ : 0 < Δ) :
    passageTime M A B (κ * Δ) =
      2 * atan2 (√Δ) (1 / (A / √κ + B / √κ) * Δ +
        -(A / √κ * (B / √κ)) / (A / √κ + B / √κ)) / returnRate M (κ * Δ) := by
  have hsκ : 0 < √κ := sqrt_pos.mpr hκ
  have ha : 0 < κ * Δ := mul_pos hκ hΔ
  have hlam := returnRate_pos hM ha
  rw [← passageAngle_eq_atan2 (div_pos hA hsκ) (div_pos hB hsκ) hΔ, ← passageAngle_scale hκ,
    ← product_eq A B hM ha]
  field_simp

/-! ## Eq. (15) with an explicit remainder -/

/-- For t > 0, arctan t < t. -/
theorem arctan_lt_of_pos {t : ℝ} (ht : 0 < t) : arctan t < t := by
  have h := lt_tan (arctan_pos.mpr ht) (arctan_lt_pi_div_two t)
  rwa [tan_arctan] at h

/-- For t > 0, t - t^3 / 3 < arctan t. -/
theorem sub_cube_lt_arctan {t : ℝ} (ht : 0 < t) : t - t ^ 3 / 3 < arctan t := by
  have hcont : ContinuousOn (fun x : ℝ => arctan x - x + x ^ 3 / 3) (Set.Ici 0) :=
    ((continuous_arctan.sub continuous_id).add ((continuous_pow 3).div_const 3)).continuousOn
  have hmono : StrictMonoOn (fun x : ℝ => arctan x - x + x ^ 3 / 3) (Set.Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcont fun x hx => ?_
    rw [interior_Ici] at hx
    have hx0 : 0 < x := hx
    have h3 : HasDerivAt (fun x : ℝ => x ^ 3 / 3) (3 * x ^ 2 / 3) x := by
      simpa using (hasDerivAt_pow 3 x).div_const 3
    have hd : HasDerivAt (fun x : ℝ => arctan x - x + x ^ 3 / 3)
        (1 / (1 + x ^ 2) - 1 + 3 * x ^ 2 / 3) x :=
      ((hasDerivAt_arctan x).sub (hasDerivAt_id' x)).add h3
    rw [hd.deriv]
    have e : 1 / (1 + x ^ 2) - 1 + 3 * x ^ 2 / 3 = x ^ 4 / (1 + x ^ 2) := by
      field_simp
      ring
    rw [e]
    positivity
  have h := hmono (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr ht.le) ht
  simp only [arctan_zero] at h
  norm_num at h
  linarith

/-- Eq. (15) with an explicit remainder. For every margin a > 0,
0 < T_c - (2 pi / lambda - (1 / M) (1 / A + 1 / B)) < a / (3 M) * (1 / A^3 + 1 / B^3).
So the remainder in Eq. (15) is O(a), with the constant shown. -/
theorem passageTime_offset_bound {M A B a : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B)
    (ha : 0 < a) :
    0 < passageTime M A B a - (2 * π / returnRate M a - 1 / M * (1 / A + 1 / B)) ∧
      passageTime M A B a - (2 * π / returnRate M a - 1 / M * (1 / A + 1 / B)) <
        a / (3 * M) * (1 / A ^ 3 + 1 / B ^ 3) := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  have hA' : arctan (A / s) = π / 2 - arctan (s / A) := by
    rw [← arctan_inv_of_pos (div_pos hs hA), inv_div]
  have hB' : arctan (B / s) = π / 2 - arctan (s / B) := by
    rw [← arctan_inv_of_pos (div_pos hs hB), inv_div]
  have key : passageTime M A B (s ^ 2) -
        (2 * π / returnRate M (s ^ 2) - 1 / M * (1 / A + 1 / B)) =
      (s / A - arctan (s / A) + (s / B - arctan (s / B))) / (M * s) := by
    unfold passageTime passageAngle returnRate
    rw [sqrt_sq hs.le, hA', hB']
    field_simp
    ring
  have uA := arctan_lt_of_pos (div_pos hs hA)
  have uB := arctan_lt_of_pos (div_pos hs hB)
  have lA := sub_cube_lt_arctan (div_pos hs hA)
  have lB := sub_cube_lt_arctan (div_pos hs hB)
  have hden : 0 < M * s := mul_pos hM hs
  have e : s ^ 2 / (3 * M) * (1 / A ^ 3 + 1 / B ^ 3) * (M * s) =
      (s / A) ^ 3 / 3 + (s / B) ^ 3 / 3 := by
    field_simp
  rw [key]
  constructor
  · exact div_pos (by linarith) hden
  · rw [div_lt_iff₀ hden, e]
    linarith

/-! ## Eqs. (8) to (10) as one statement, and the line of the three-rate route -/

/-- The affine criterion of Section 4.2. An admissible line (m > 0, b < 0, 1 + 4 m b >= 0) is the
line of a pair of positive sections alpha >= beta, and every angle theta in (0, pi) with
sqrt Delta * cot theta = m Delta + b is the passage angle of those sections. So a product curve
Lambda = 2 theta with values in (0, 2 pi) whose transform is that line has exactly the
common-section form of Eq. (7). -/
theorem affine_criterion {m b : ℝ} (hm : 0 < m) (hb : b < 0) (hD : 0 ≤ 1 + 4 * m * b) :
    ∃ α β : ℝ, 0 < β ∧ β ≤ α ∧ ∀ Δ θ : ℝ, 0 < Δ → 0 < θ → θ < π →
      √Δ * (cos θ / sin θ) = m * Δ + b → θ = passageAngle α β Δ := by
  obtain ⟨α, β, hβ, hαβ, h1, h2⟩ := sections_of_line hm hb hD
  refine ⟨α, β, hβ, hαβ, fun Δ θ hΔ h0 hπ h => ?_⟩
  refine affine_converse (lt_of_lt_of_le hβ hαβ) hβ hΔ h0 hπ ?_
  rw [h1, h2]
  exact h

/-- With lambda_m^2 = L Delta, that is L = 4 M^2 kappa, a section set by an equilibrium has the
scaled value sqrt mu / sqrt kappa = lambda / sqrt L. -/
theorem scaled_section_of_rate {M κ : ℝ} (μ : ℝ) (hM : 0 < M) (hκ : 0 < κ) :
    √μ / √κ = returnRate M μ / √(4 * M ^ 2 * κ) := by
  have hsκ : 0 < √κ := sqrt_pos.mpr hκ
  have e : √(4 * M ^ 2 * κ) = 2 * M * √κ := by
    rw [show 4 * M ^ 2 * κ = (2 * M) ^ 2 * κ by ring, sqrt_mul (sq_nonneg _),
      sqrt_sq (by positivity)]
  rw [e]
  unfold returnRate
  field_simp

/-- Section 4.3 and Appendix B.2. In the three-rate protocol the line of the scaled sections
sqrt mu_i / sqrt kappa and sqrt mu_R / sqrt kappa is given by the rates alone:
m = sqrt L / (lambda_i + lambda_R) and b = - lambda_i lambda_R / (sqrt L (lambda_i + lambda_R)),
with L = 4 M^2 kappa the slope of lambda_m^2 against Delta (theorem rate_sq_linear). -/
theorem three_rate_line {M κ μi μR : ℝ} (hM : 0 < M) (hκ : 0 < κ) (hμi : 0 < μi) (hμR : 0 < μR) :
    1 / (√μi / √κ + √μR / √κ) =
        √(4 * M ^ 2 * κ) / (returnRate M μi + returnRate M μR) ∧
      -(√μi / √κ * (√μR / √κ)) / (√μi / √κ + √μR / √κ) =
        -(returnRate M μi * returnRate M μR) /
          (√(4 * M ^ 2 * κ) * (returnRate M μi + returnRate M μR)) := by
  rw [scaled_section_of_rate μi hM hκ, scaled_section_of_rate μR hM hκ]
  exact line_of_rates (by positivity) (returnRate_pos hM hμi) (returnRate_pos hM hμR)

/-! ## Section 3.3: the two asymptotes and the limits of the effective exponent -/

/-- Shallow asymptote: M sqrt a T_c tends to pi as the margin tends to zero, so
T_c ~ pi / (M sqrt a). -/
theorem passageTime_shallow {M A B : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => M * √a * passageTime M A B a) (𝓝[>] 0) (𝓝 π) := by
  have h := (product_tendsto_two_pi hA hB).const_mul (1 / 2)
  have e : 1 / 2 * (2 * π) = π := by ring
  rw [e] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with a ha
  rw [mul_passageTime A B hM ha]
  ring

/-- sqrt a * arctan (X / sqrt a) tends to X as a tends to infinity. -/
theorem sqrt_mul_arctan_tendsto {X : ℝ} (hX : 0 < X) :
    Tendsto (fun a : ℝ => √a * arctan (X / √a)) atTop (𝓝 X) := by
  have h1 : Tendsto (fun a : ℝ => X / √a) atTop (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · exact tendsto_sqrt_atTop.const_div_atTop X
    · filter_upwards [eventually_gt_atTop 0] with a ha
      exact (div_pos hX (sqrt_pos.mpr ha)).ne'
  have h2 := (tendsto_arctan_div.comp h1).const_mul X
  rw [mul_one] at h2
  refine h2.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with a ha
  have hs : 0 < √a := sqrt_pos.mpr ha
  simp only [Function.comp]
  field_simp

/-- sqrt a * C(a) tends to A + B as a tends to infinity. -/
theorem sqrt_mul_passageAngle_tendsto {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => √a * passageAngle A B a) atTop (𝓝 (A + B)) := by
  refine ((sqrt_mul_arctan_tendsto hA).add (sqrt_mul_arctan_tendsto hB)).congr fun a => ?_
  unfold passageAngle
  ring

/-- Deep asymptote: M a T_c tends to A + B as the margin grows, so T_c ~ (A + B) / (M a). -/
theorem passageTime_deep {M A B : ℝ} (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => M * a * passageTime M A B a) atTop (𝓝 (A + B)) := by
  refine (sqrt_mul_passageAngle_tendsto hA hB).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with a ha
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  unfold passageTime
  rw [sqrt_sq hs.le]
  field_simp

/-- The effective exponent tends to 1/2 as the margin tends to zero. -/
theorem effExponent_tendsto_half {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => effExponent A B a) (𝓝[>] 0) (𝓝 (1 / 2)) := by
  have hC := product_tendsto_two_pi hA hB
  have hs : Tendsto (fun a : ℝ => √a) (𝓝[>] 0) (𝓝 0) := by
    have h := (continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
    simpa using h
  have hN : Tendsto (fun a : ℝ => A / (a + A ^ 2) + B / (a + B ^ 2)) (𝓝[>] 0)
      (𝓝 (A / (0 + A ^ 2) + B / (0 + B ^ 2))) := by
    have h1 : (0 : ℝ) + A ^ 2 ≠ 0 := by positivity
    have h2 : (0 : ℝ) + B ^ 2 ≠ 0 := by positivity
    have hc : ContinuousAt (fun a : ℝ => A / (a + A ^ 2) + B / (a + B ^ 2)) 0 :=
      (continuousAt_const.div (continuousAt_id.add continuousAt_const) h1).add
        (continuousAt_const.div (continuousAt_id.add continuousAt_const) h2)
    exact hc.tendsto.mono_left nhdsWithin_le_nhds
  have h2π : (2 * π) ≠ 0 := by positivity
  have h := ((hs.div hC h2π).mul hN).const_add (1 / 2)
  have e : 1 / 2 + 0 / (2 * π) * (A / (0 + A ^ 2) + B / (0 + B ^ 2)) = 1 / 2 := by
    rw [zero_div, zero_mul, add_zero]
  rw [e] at h
  exact h

/-- The effective exponent tends to 1 as the margin tends to infinity. -/
theorem effExponent_tendsto_one {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => effExponent A B a) atTop (𝓝 1) := by
  have key : ∀ X : ℝ, 0 < X → Tendsto (fun a : ℝ => a * (X / (a + X ^ 2))) atTop (𝓝 X) := by
    intro X hX
    have h1 : Tendsto (fun a : ℝ => X ^ 2 / (a + X ^ 2)) atTop (𝓝 0) :=
      (tendsto_atTop_add_const_right atTop (X ^ 2) tendsto_id).const_div_atTop (X ^ 2)
    have h2 := (h1.const_sub 1).const_mul X
    have e : X * (1 - 0) = X := by ring
    rw [e] at h2
    refine h2.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with a ha
    have hne : a + X ^ 2 ≠ 0 := by positivity
    field_simp
    ring
  have hnum := (key A hA).add (key B hB)
  have hden := sqrt_mul_passageAngle_tendsto hA hB
  have hAB : A + B ≠ 0 := by positivity
  have h : Tendsto (fun a : ℝ => 1 / 2 + 1 / 2 *
      ((a * (A / (a + A ^ 2)) + a * (B / (a + B ^ 2))) / (√a * passageAngle A B a))) atTop
      (𝓝 (1 / 2 + 1 / 2 * ((A + B) / (A + B)))) :=
    ((hnum.div hden hAB).const_mul (1 / 2)).const_add (1 / 2)
  have e : 1 / 2 + 1 / 2 * ((A + B) / (A + B)) = 1 := by
    rw [div_self hAB]
    norm_num
  rw [e] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with a ha
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  have hC := (passageAngle_pos hA hB (pow_pos hs 2)).ne'
  unfold effExponent
  rw [sqrt_sq hs.le]
  generalize passageAngle A B (s ^ 2) = C at hC ⊢
  field_simp

/-- Section 3.3: the effective exponent need not be monotone. For A = 100 and B = 1 it is smaller
at a = 64 than at a = 1, although it tends to 1/2 at zero and to 1 at infinity. -/
theorem effExponent_not_monotone : effExponent 100 1 64 < effExponent 100 1 1 := by
  have h64 : √(64 : ℝ) = 8 := by
    rw [show (64 : ℝ) = 8 ^ 2 by norm_num, sqrt_sq (by norm_num)]
  have hC1pos : 0 < passageAngle 100 1 1 :=
    passageAngle_pos (by norm_num) (by norm_num) (by norm_num)
  have hC1 : passageAngle 100 1 1 < 3.15 := lt_trans (passageAngle_lt_pi _ _ _) pi_lt_d2
  have hC64 : 1.49 < passageAngle 100 1 64 := by
    unfold passageAngle
    rw [h64]
    have h1 : arctan (100 / 8) = π / 2 - arctan (8 / 100) := by
      rw [← arctan_inv_of_pos (by norm_num : (0 : ℝ) < 8 / 100), inv_div]
    have h2 := arctan_lt_of_pos (by norm_num : (0 : ℝ) < 8 / 100)
    have h3 : 0 < arctan (1 / 8) := arctan_pos.mpr (by norm_num)
    have h4 := pi_gt_d2
    rw [h1]
    linarith
  have e1 : 8 / (2 * passageAngle 100 1 64) * (100 / (64 + 100 ^ 2) + 1 / (64 + 1 ^ 2)) <
      (0.07 : ℝ) := by
    have hn : (8 : ℝ) * (100 / (64 + 100 ^ 2) + 1 / (64 + 1 ^ 2)) < 0.2086 := by norm_num
    rw [div_mul_eq_mul_div, div_lt_iff₀ (by linarith)]
    linarith
  have e2 : (0.08 : ℝ) <
      1 / (2 * passageAngle 100 1 1) * (100 / (1 + 100 ^ 2) + 1 / (1 + 1 ^ 2)) := by
    have hn : (0.504 : ℝ) < 100 / (1 + 100 ^ 2) + 1 / (1 + 1 ^ 2) := by norm_num
    rw [div_mul_eq_mul_div, one_mul, lt_div_iff₀ (by linarith)]
    linarith
  unfold effExponent
  rw [h64, sqrt_one]
  linarith

/-! ## Section 4.4: a mobility that varies smoothly through the crossing -/

/-- If the mobility is a continuous function of the margin and is positive at the crossing, the
mirrored product still tends to 2 pi, although the finite curve changes
(theorem product_unequal_mobility). -/
theorem product_tendsto_two_pi_of_mobility {Mf : ℝ → ℝ} {A B : ℝ} (hc : ContinuousAt Mf 0)
    (h0 : 0 < Mf 0) (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => returnRate (Mf a) a * passageTime (Mf (-a)) A B a) (𝓝[>] 0)
      (𝓝 (2 * π)) := by
  have hpos : Tendsto (fun a : ℝ => Mf a) (𝓝[>] 0) (𝓝 (Mf 0)) :=
    hc.tendsto.mono_left nhdsWithin_le_nhds
  have hneg : Tendsto (fun a : ℝ => Mf (-a)) (𝓝[>] 0) (𝓝 (Mf 0)) := by
    have h1 : Tendsto (fun a : ℝ => -a) (𝓝[>] 0) (𝓝 0) := by
      have h := (continuous_neg.tendsto (0 : ℝ)).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
      simpa using h
    exact hc.tendsto.comp h1
  have h := (hpos.div hneg h0.ne').mul (product_tendsto_two_pi hA hB)
  have e : Mf 0 / Mf 0 * (2 * π) = 2 * π := by rw [div_self h0.ne', one_mul]
  rw [e] at h
  refine h.congr' ?_
  have hev : ∀ᶠ a in 𝓝[>] 0, 0 < Mf (-a) := hneg.eventually (lt_mem_nhds h0)
  filter_upwards [hev, self_mem_nhdsWithin] with a hMa ha
  exact (product_unequal_mobility A B hMa ha).symm

/-! ## Section 4.5: the projective (Riccati) form, Eq. (16) -/

/-- Eq. (16). If (u, v) obeys du/dt = M mu v and dv/dt = M u, then x = u / v obeys the normal form
dx/dt = M (mu - x^2) wherever v is not zero. -/
theorem riccati_ratio {u v : ℝ → ℝ} {M μ t : ℝ} (hu : HasDerivAt u (M * (μ * v t)) t)
    (hv : HasDerivAt v (M * u t) t) (hne : v t ≠ 0) :
    HasDerivAt (fun t => u t / v t) (M * (μ - (u t / v t) ^ 2)) t := by
  have h : HasDerivAt (fun t => u t / v t)
      ((M * (μ * v t) * v t - u t * (M * u t)) / v t ^ 2) t := hu.div hv hne
  have e : M * (μ - (u t / v t) ^ 2) = (M * (μ * v t) * v t - u t * (M * u t)) / v t ^ 2 := by
    field_simp
  rw [e]
  exact h

/-- For mu >= 0 the generator M [[0, mu], [1, 0]] of Eq. (16) has the eigenvectors (sqrt mu, 1) and
(-sqrt mu, 1), with eigenvalues M sqrt mu and -M sqrt mu. Their gap is the return rate
2 M sqrt mu. -/
theorem riccati_eigen {M μ : ℝ} (hμ : 0 ≤ μ) :
    (M • !![0, μ; 1, 0]).mulVec ![√μ, 1] = (M * √μ) • ![√μ, 1] ∧
      (M • !![0, μ; 1, 0]).mulVec ![-√μ, 1] = (-(M * √μ)) • ![-√μ, 1] ∧
      M * √μ - -(M * √μ) = returnRate M μ := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 ≤ s ∧ μ = s ^ 2 := ⟨√μ, sqrt_nonneg μ, (sq_sqrt hμ).symm⟩
  rw [sqrt_sq hs]
  refine ⟨?_, ?_, ?_⟩
  · ext i
    fin_cases i
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
      ring
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · ext i
    fin_cases i
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
      ring
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · unfold returnRate
    rw [sqrt_sq hs]
    ring

/-- For mu = -a < 0 the linear system of Eq. (16) rotates at angular rate M sqrt a:
(u, v) = (-sqrt a sin (M sqrt a t + c), cos (M sqrt a t + c)) solves it. -/
theorem riccati_rotation {M a : ℝ} (c t : ℝ) (ha : 0 ≤ a) :
    HasDerivAt (fun t : ℝ => -√a * sin (M * √a * t + c)) (M * (-a * cos (M * √a * t + c))) t ∧
      HasDerivAt (fun t : ℝ => cos (M * √a * t + c)) (M * (-√a * sin (M * √a * t + c))) t := by
  have hsq : √a * √a = a := mul_self_sqrt ha
  have hθ : HasDerivAt (fun t : ℝ => M * √a * t + c) (M * √a) t := by
    simpa using ((hasDerivAt_id t).const_mul (M * √a)).add_const c
  constructor
  · have h : HasDerivAt (fun t : ℝ => -√a * sin (M * √a * t + c))
        (-√a * (cos (M * √a * t + c) * (M * √a))) t := hθ.sin.const_mul (-√a)
    have e : M * (-a * cos (M * √a * t + c)) = -√a * (cos (M * √a * t + c) * (M * √a)) := by
      linear_combination (M * cos (M * √a * t + c)) * hsq
    rw [e]
    exact h
  · have h : HasDerivAt (fun t : ℝ => cos (M * √a * t + c))
        (-sin (M * √a * t + c) * (M * √a)) t := hθ.cos
    have e : M * (-√a * sin (M * √a * t + c)) = -sin (M * √a * t + c) * (M * √a) := by ring
    rw [e]
    exact h

/-- The mirrored eigenvalue gap 2 M sqrt a times the projective half-turn time pi / (M sqrt a)
is 2 pi. -/
theorem gap_mul_half_turn {M a : ℝ} (hM : 0 < M) (ha : 0 < a) :
    returnRate M a * (π / (M * √a)) = 2 * π := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  unfold returnRate
  field_simp

/-! ## Appendix B.2: relaxation in the rescue basin -/

/-- A function with dz/dt = -k z at every time is z(0) exp (-k t). -/
theorem decay_of_hasDerivAt {z : ℝ → ℝ} {k : ℝ} (hz : ∀ t, HasDerivAt z (-k * z t) t) (t : ℝ) :
    z t = z 0 * exp (-k * t) := by
  have hg : ∀ s, HasDerivAt (fun s => z s * exp (k * s)) 0 s := by
    intro s
    have h1 : HasDerivAt (fun s : ℝ => exp (k * s)) (exp (k * s) * k) s := by
      simpa using ((hasDerivAt_id s).const_mul k).exp
    have h : HasDerivAt (fun s => z s * exp (k * s))
        (-k * z s * exp (k * s) + z s * (exp (k * s) * k)) s := (hz s).mul h1
    have e : (0 : ℝ) = -k * z s * exp (k * s) + z s * (exp (k * s) * k) := by ring
    rw [e]
    exact h
  have hconst := is_const_of_deriv_eq_zero (fun s => (hg s).differentiableAt)
    (fun s => (hg s).deriv) t 0
  simp only [mul_zero, exp_zero, mul_one] at hconst
  rw [← hconst, mul_assoc, ← exp_add]
  simp

/-- Under a persistent rescue to margin B^2, along a trajectory that never meets the exit section
-B the coordinate z = (x - B) / (x + B) is z(0) exp (-2 M B t): it decays at the rescued return
rate 2 M B. -/
theorem rescue_relaxation {x : ℝ → ℝ} {M B : ℝ} (hx : ∀ t, HasDerivAt x (M * (B ^ 2 - x t ^ 2)) t)
    (hne : ∀ t, x t + B ≠ 0) (t : ℝ) :
    (x t - B) / (x t + B) = (x 0 - B) / (x 0 + B) * exp (-(2 * M * B) * t) := by
  refine decay_of_hasDerivAt (z := fun t => (x t - B) / (x t + B)) (k := 2 * M * B) (fun s => ?_) t
  show HasDerivAt (fun t => (x t - B) / (x t + B)) (-(2 * M * B) * ((x s - B) / (x s + B))) s
  have h := rescue_coordinate (hx s) (hne s)
  have e : -(2 * M * B) * ((x s - B) / (x s + B)) = -2 * M * B * ((x s - B) / (x s + B)) := by
    ring
  rw [e]
  exact h

/-! ## Section 5.1 and Appendix B.3: the calculus inside the noise statements

The stochastic statements themselves (the Ornstein-Uhlenbeck variance, the small-noise expansion
of the mean passage time) are not formalised. What follows checks the deterministic steps the
paper takes around them. -/

/-- Eq. (17), deterministic part. In the scaled variables y = x / sqrt a and tau = M sqrt a t the
failing-side flow dx/dt = -M (a + x^2) becomes dy/dtau = -(1 + y^2). -/
theorem rescaled_flow {x : ℝ → ℝ} {M a τ : ℝ} (hM : 0 < M) (ha : 0 < a)
    (hx : HasDerivAt x (-M * (a + x (τ / (M * √a)) ^ 2)) (τ / (M * √a))) :
    HasDerivAt (fun τ : ℝ => x (τ / (M * √a)) / √a)
      (-(1 + (x (τ / (M * √a)) / √a) ^ 2)) τ := by
  have hs : 0 < √a := sqrt_pos.mpr ha
  have hsq : √a ^ 2 = a := sq_sqrt ha.le
  have h1 : HasDerivAt (fun τ : ℝ => τ / (M * √a)) (1 / (M * √a)) τ :=
    (hasDerivAt_id' τ).div_const (M * √a)
  have h : HasDerivAt (fun τ : ℝ => x (τ / (M * √a)) / √a)
      (-M * (a + x (τ / (M * √a)) ^ 2) * (1 / (M * √a)) / √a) τ :=
    (hx.comp τ h1).div_const (√a)
  have e : -(1 + (x (τ / (M * √a)) / √a) ^ 2) =
      -M * (a + x (τ / (M * √a)) ^ 2) * (1 / (M * √a)) / √a := by
    generalize x (τ / (M * √a)) = X
    obtain ⟨s, hs', hss⟩ : ∃ s : ℝ, 0 < s ∧ √a = s := ⟨√a, hs, rfl⟩
    have ha' : a = s ^ 2 := by rw [← hss]; exact hsq.symm
    rw [hss]
    subst ha'
    field_simp
  rw [e]
  exact h

/-- Section 5.1 and Eq. (B4), deterministic part. Along the stable branch
x_s = sqrt (kappa (F_c - F)) a reporter r = g(x) has baseline slope
dr_s/dF = - g'(x_s) kappa / (2 sqrt a), where a = kappa (F_c - F). -/
theorem reporter_branch_slope {g : ℝ → ℝ} {g' κ Fc F : ℝ} (ha : 0 < κ * (Fc - F))
    (hg : HasDerivAt g g' (√(κ * (Fc - F)))) :
    HasDerivAt (fun F : ℝ => g (√(κ * (Fc - F)))) (-(g' * κ) / (2 * √(κ * (Fc - F)))) F := by
  have h1 : HasDerivAt (fun F : ℝ => κ * (Fc - F)) (-κ) F := by
    simpa using ((hasDerivAt_id F).const_sub Fc).const_mul κ
  have h2 : HasDerivAt (fun F : ℝ => √(κ * (Fc - F))) (1 / (2 * √(κ * (Fc - F))) * -κ) F :=
    (hasDerivAt_sqrt ha.ne').comp F h1
  have h : HasDerivAt (fun F : ℝ => g (√(κ * (Fc - F))))
      (g' * (1 / (2 * √(κ * (Fc - F))) * -κ)) F := hg.comp F h2
  have e : -(g' * κ) / (2 * √(κ * (Fc - F))) = g' * (1 / (2 * √(κ * (Fc - F))) * -κ) := by ring
  rw [e]
  exact h

/-- Section 5.1: Delta^2 (dr_s/dF)^2 = g'^2 a / 4 with a = kappa Delta, so the reporter gain and
kappa cancel from the diagnostic of Eq. (18). -/
theorem slope_sq_scaling {g' κ Δ : ℝ} (hκ : 0 < κ) (hΔ : 0 < Δ) :
    Δ ^ 2 * (-(g' * κ) / (2 * √(κ * Δ))) ^ 2 = g' ^ 2 * (κ * Δ) / 4 := by
  have ha : 0 < κ * Δ := mul_pos hκ hΔ
  have hsq : √(κ * Δ) ^ 2 = κ * Δ := sq_sqrt ha.le
  rw [div_pow, mul_pow, hsq]
  field_simp
  ring

/-- Eq. (18) as an identity. If Var(x) is given the local Ornstein-Uhlenbeck value
sigma^2 / (4 M sqrt a) and Var(r) = g'^2 Var(x), then Var(r) / (Delta^2 (dr_s/dF)^2) is exactly
q = sigma^2 / (M a^(3/2)) of Eq. (17). Here a = kappa Delta and a^(3/2) is written a sqrt a. -/
theorem noise_diagnostic {g' κ Δ M σ : ℝ} (hg : g' ≠ 0) (hκ : 0 < κ) (hΔ : 0 < Δ) (hM : 0 < M) :
    g' ^ 2 * (σ ^ 2 / (4 * M * √(κ * Δ))) / (Δ ^ 2 * (-(g' * κ) / (2 * √(κ * Δ))) ^ 2) =
      σ ^ 2 / (M * (κ * Δ * √(κ * Δ))) := by
  have ha : 0 < κ * Δ := mul_pos hκ hΔ
  have hs : 0 < √(κ * Δ) := sqrt_pos.mpr ha
  rw [slope_sq_scaling hκ hΔ]
  field_simp

/-- Section 5.1. If y relaxes at rate lambda, the reporter r = y^3, whose linear gain vanishes at
equilibrium, relaxes at rate 3 lambda. -/
theorem cubic_reporter_rate {y : ℝ → ℝ} {lam t : ℝ} (hy : HasDerivAt y (-lam * y t) t) :
    HasDerivAt (fun t => y t ^ 3) (-(3 * lam) * y t ^ 3) t := by
  have h : HasDerivAt (fun t => y t ^ 3) (((3 : ℕ) : ℝ) * y t ^ (3 - 1) * (-lam * y t)) t :=
    (hasDerivAt_pow 3 (y t)).comp t hy
  have e : -(3 * lam) * y t ^ 3 = ((3 : ℕ) : ℝ) * y t ^ (3 - 1) * (-lam * y t) := by
    norm_num
    ring
  rw [e]
  exact h

/-- Appendix B.3, first-order step. With m_0' = 1 / (M (a + x^2)), the order-sigma^2 term of the
backward equation (sigma^2 / 2) m'' - M (a + x^2) m' = -1 has derivative
m_0'' / (2 M (a + x^2)) = - x / (M^2 (a + x^2)^3). -/
theorem backward_first_order {M a x : ℝ} (hM : 0 < M) (ha : 0 < a) :
    HasDerivAt (fun x : ℝ => (M * (a + x ^ 2))⁻¹) (-(2 * x) / (M * (a + x ^ 2) ^ 2)) x ∧
      -(2 * x) / (M * (a + x ^ 2) ^ 2) / (2 * M * (a + x ^ 2)) =
        -x / (M ^ 2 * (a + x ^ 2) ^ 3) := by
  have hpos : 0 < a + x ^ 2 := by positivity
  constructor
  · have h1 : HasDerivAt (fun x : ℝ => M * (a + x ^ 2)) (M * (2 * x)) x := by
      simpa using ((hasDerivAt_pow 2 x).const_add a).const_mul M
    have h : HasDerivAt (fun x : ℝ => (M * (a + x ^ 2))⁻¹)
        (-(M * (2 * x)) / (M * (a + x ^ 2)) ^ 2) x := h1.inv (by positivity)
    have e : -(2 * x) / (M * (a + x ^ 2) ^ 2) = -(M * (2 * x)) / (M * (a + x ^ 2)) ^ 2 := by
      field_simp
    rw [e]
    exact h
  · field_simp

/-- Eq. (B5), coefficient. Integrating that derivative from the commitment section to the entry
section gives the first mean correction: sigma^2 times
(1 / (4 M^2)) ((a + A^2)^(-2) - (a + B^2)^(-2)). It vanishes for A = B and takes either sign
otherwise. -/
theorem mean_correction_coefficient {M a : ℝ} (A B : ℝ) (hM : 0 < M) (ha : 0 < a) :
    ∫ x in (-B)..A, -x / (M ^ 2 * (a + x ^ 2) ^ 3) =
      1 / (4 * M ^ 2) * ((a + A ^ 2)⁻¹ ^ 2 - (a + B ^ 2)⁻¹ ^ 2) := by
  have hderiv : ∀ x ∈ Set.uIcc (-B) A,
      HasDerivAt (fun x : ℝ => 1 / (4 * M ^ 2) * ((a + x ^ 2)⁻¹ * (a + x ^ 2)⁻¹))
        (-x / (M ^ 2 * (a + x ^ 2) ^ 3)) x := by
    intro x _
    have hpos : 0 < a + x ^ 2 := by positivity
    have h1 : HasDerivAt (fun x : ℝ => a + x ^ 2) (2 * x) x := by
      simpa using (hasDerivAt_pow 2 x).const_add a
    have h2 : HasDerivAt (fun x : ℝ => (a + x ^ 2)⁻¹) (-(2 * x) / (a + x ^ 2) ^ 2) x :=
      h1.inv hpos.ne'
    have h3 : HasDerivAt (fun x : ℝ => 1 / (4 * M ^ 2) * ((a + x ^ 2)⁻¹ * (a + x ^ 2)⁻¹))
        (1 / (4 * M ^ 2) * (-(2 * x) / (a + x ^ 2) ^ 2 * (a + x ^ 2)⁻¹ +
          (a + x ^ 2)⁻¹ * (-(2 * x) / (a + x ^ 2) ^ 2))) x :=
      (h2.mul h2).const_mul (1 / (4 * M ^ 2))
    have e : -x / (M ^ 2 * (a + x ^ 2) ^ 3) =
        1 / (4 * M ^ 2) * (-(2 * x) / (a + x ^ 2) ^ 2 * (a + x ^ 2)⁻¹ +
          (a + x ^ 2)⁻¹ * (-(2 * x) / (a + x ^ 2) ^ 2)) := by
      field_simp
      ring
    rw [e]
    exact h3
  have hint : IntervalIntegrable (fun x : ℝ => -x / (M ^ 2 * (a + x ^ 2) ^ 3))
      MeasureTheory.volume (-B) A := by
    refine Continuous.intervalIntegrable ?_ _ _
    exact continuous_neg.div
      (continuous_const.mul ((continuous_const.add (continuous_pow 2)).pow 3))
      (fun x => (show 0 < M ^ 2 * (a + x ^ 2) ^ 3 by positivity).ne')
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  simp only [neg_sq]
  ring

/-! ## Section 3.1: rescaling the coordinate -/

/-- The rescaling x -> c x, mu -> c^2 mu, M -> M / c, with the sections scaled like x, leaves the
return rate and the passage time unchanged. -/
theorem scaling_invariance {c : ℝ} (M A B a μ : ℝ) (hc : 0 < c) :
    returnRate (M / c) (c ^ 2 * μ) = returnRate M μ ∧
      passageTime (M / c) (c * A) (c * B) (c ^ 2 * a) = passageTime M A B a := by
  have hsq : ∀ y : ℝ, √(c ^ 2 * y) = c * √y := fun y => by
    rw [sqrt_mul (sq_nonneg c), sqrt_sq hc.le]
  constructor
  · unfold returnRate
    rw [hsq]
    field_simp
  · have e : M / c * (c * √a) = M * √a := by field_simp
    unfold passageTime passageAngle
    rw [hsq, mul_div_mul_left _ _ hc.ne', mul_div_mul_left _ _ hc.ne', e]

/-! ## Section 5.3: a fixed rescue latency -/

/-- A fixed latency d_R shifts the observed time to T_c - d_R and the finite product by
-lambda d_R. -/
theorem product_latency {M a : ℝ} (A B dR : ℝ) (hM : 0 < M) (ha : 0 < a) :
    returnRate M a * (passageTime M A B a - dR) =
      2 * passageAngle A B a - returnRate M a * dR := by
  rw [mul_sub, product_eq A B hM ha]

/-- The latency term vanishes at threshold, so the limiting value 2 pi is preserved. -/
theorem product_latency_tendsto {M A B : ℝ} (dR : ℝ) (hM : 0 < M) (hA : 0 < A) (hB : 0 < B) :
    Tendsto (fun a : ℝ => returnRate M a * (passageTime M A B a - dR)) (𝓝[>] 0)
      (𝓝 (2 * π)) := by
  have h0 : Tendsto (fun a : ℝ => √a) (𝓝[>] 0) (𝓝 0) := by
    have h := (continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
    simpa using h
  have hs : Tendsto (fun a : ℝ => 2 * M * √a * dR) (𝓝[>] 0) (𝓝 (2 * M * 0 * dR)) :=
    (h0.const_mul (2 * M)).mul_const dR
  have h := (product_tendsto_two_pi hA hB).sub hs
  have e : 2 * π - 2 * M * 0 * dR = 2 * π := by ring
  rw [e] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with a ha
  rw [product_latency A B dR hM ha, returnRate]

/-! ## Appendix B.2: the rescue basin on the phase line -/

/-- With rescue margin B^2 the drift M (B^2 - x^2) is positive between -B and +B and negative
above +B and below -B. So every state above -B moves toward +B, -B is unstable, and every state
below -B moves away. -/
theorem rescue_drift_sign {M B x : ℝ} (hM : 0 < M) :
    (-B < x → x < B → 0 < M * (B ^ 2 - x ^ 2)) ∧ (0 < B → B < x → M * (B ^ 2 - x ^ 2) < 0) ∧
      (0 < B → x < -B → M * (B ^ 2 - x ^ 2) < 0) := by
  refine ⟨fun h1 h2 => mul_pos hM ?_, fun hB h => mul_neg_of_pos_of_neg hM ?_,
    fun hB h => mul_neg_of_pos_of_neg hM ?_⟩
  · nlinarith [mul_pos (show 0 < B - x by linarith) (show 0 < B + x by linarith)]
  · nlinarith [mul_pos (show 0 < x - B by linarith) (show 0 < x + B by linarith)]
  · nlinarith [mul_pos_of_neg_of_neg (show x - B < 0 by linarith) (show x + B < 0 by linarith)]

/-! ## Appendix C.2: the derivative used in the section fit -/

/-- d Lambda / d alpha = 2 sqrt Delta / (Delta + alpha^2). -/
theorem product_hasDerivAt_section {β Δ : ℝ} (α : ℝ) (hΔ : 0 < Δ) :
    HasDerivAt (fun α : ℝ => 2 * passageAngle α β Δ) (2 * √Δ / (Δ + α ^ 2)) α := by
  have hs : 0 < √Δ := sqrt_pos.mpr hΔ
  have hsq : √Δ ^ 2 = Δ := sq_sqrt hΔ.le
  have h1 : HasDerivAt (fun α : ℝ => α / √Δ) (1 / √Δ) α := (hasDerivAt_id' α).div_const (√Δ)
  have h2 : HasDerivAt (fun α : ℝ => arctan (α / √Δ))
      (1 / (1 + (α / √Δ) ^ 2) * (1 / √Δ)) α := h1.arctan
  have h3 : HasDerivAt (fun α : ℝ => 2 * (arctan (α / √Δ) + arctan (β / √Δ)))
      (2 * (1 / (1 + (α / √Δ) ^ 2) * (1 / √Δ))) α := (h2.add_const _).const_mul 2
  have e : 2 * √Δ / (Δ + α ^ 2) = 2 * (1 / (1 + (α / √Δ) ^ 2) * (1 / √Δ)) := by
    obtain ⟨s, hs', hss⟩ : ∃ s : ℝ, 0 < s ∧ √Δ = s := ⟨√Δ, hs, rfl⟩
    have hΔ' : Δ = s ^ 2 := by rw [← hss]; exact hsq.symm
    rw [hss]
    subst hΔ'
    field_simp
  rw [e]
  exact h3

/-- The log-log form quoted in Appendix C.2:
d log Lambda / d log alpha = 2 alpha sqrt Delta / ((Delta + alpha^2) Lambda). -/
theorem log_product_hasDerivAt {β Δ : ℝ} (s : ℝ) (hβ : 0 < β) (hΔ : 0 < Δ) :
    HasDerivAt (fun s : ℝ => log (2 * passageAngle (exp s) β Δ))
      (2 * exp s * √Δ / ((Δ + exp s ^ 2) * (2 * passageAngle (exp s) β Δ))) s := by
  have hC : passageAngle (exp s) β Δ ≠ 0 := (passageAngle_pos (exp_pos s) hβ hΔ).ne'
  have hne : 2 * passageAngle (exp s) β Δ ≠ 0 := mul_ne_zero two_ne_zero hC
  have h1 : HasDerivAt (fun s : ℝ => 2 * passageAngle (exp s) β Δ)
      (2 * √Δ / (Δ + exp s ^ 2) * exp s) s :=
    (product_hasDerivAt_section (β := β) (exp s) hΔ).comp s (hasDerivAt_exp s)
  have h2 : HasDerivAt (fun s : ℝ => log (2 * passageAngle (exp s) β Δ))
      (2 * √Δ / (Δ + exp s ^ 2) * exp s / (2 * passageAngle (exp s) β Δ)) s := h1.log hne
  have e : 2 * exp s * √Δ / ((Δ + exp s ^ 2) * (2 * passageAngle (exp s) β Δ)) =
      2 * √Δ / (Δ + exp s ^ 2) * exp s / (2 * passageAngle (exp s) β Δ) := by
    have hd : Δ + exp s ^ 2 ≠ 0 := by positivity
    field_simp
  rw [e]
  exact h2

/-! ## Appendix D: exact pulse-order calculation -/

/-- Eq. (D1). The bare matrix [[0, mu], [1, 0]] squares to mu I, and the generator
M [[0, mu], [1, 0]] squares to M^2 mu I. -/
theorem generator_sq (M μ : ℝ) :
    !![0, μ; 1, 0] * !![0, μ; 1, 0] = μ • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧
      (M • !![0, μ; 1, 0]) * (M • !![0, μ; 1, 0]) =
        (M ^ 2 * μ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Eq. (D2). Transfer matrix of a constant negative-margin pulse of depth a and phase phi. -/
def pulse (a φ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![cos φ, -(√a * sin φ); sin φ / √a, cos φ]

/-- The state after the transfer, from a multiple k (p, q) of the state (p, q). -/
theorem pulse_state (a φ k p q : ℝ) :
    (pulse a φ).mulVec (k • ![p, q]) 0 = k * (cos φ * p - √a * sin φ * q) ∧
      (pulse a φ).mulVec (k • ![p, q]) 1 = k * (sin φ / √a * p + cos φ * q) := by
  constructor <;> simp [pulse, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

/-- The transfer has determinant one. -/
theorem pulse_det {a : ℝ} (ha : 0 < a) (φ : ℝ) : (pulse a φ).det = 1 := by
  have hs : √a ≠ 0 := (sqrt_pos.mpr ha).ne'
  have e : cos φ * cos φ - -(√a * sin φ) * (sin φ / √a) = sin φ ^ 2 + cos φ ^ 2 := by
    field_simp
    ring
  rw [pulse, Matrix.det_fin_two_of, e, sin_sq_add_cos_sq]

/-- Eq. (D2). If the phase obeys d phi / dt = sqrt a * M, the transfer applied to (u0, v0) solves
Eq. (D1) with mu = -a: du/dt = M (-a) v and dv/dt = M u. -/
theorem pulse_solves {φ : ℝ → ℝ} {M a t : ℝ} (u₀ v₀ : ℝ) (ha : 0 < a)
    (hφ : HasDerivAt φ (√a * M) t) :
    HasDerivAt (fun t => cos (φ t) * u₀ - √a * sin (φ t) * v₀)
        (M * (-a * (sin (φ t) / √a * u₀ + cos (φ t) * v₀))) t ∧
      HasDerivAt (fun t => sin (φ t) / √a * u₀ + cos (φ t) * v₀)
        (M * (cos (φ t) * u₀ - √a * sin (φ t) * v₀)) t := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : ℝ, 0 < s ∧ a = s ^ 2 :=
    ⟨√a, sqrt_pos.mpr ha, (sq_sqrt ha.le).symm⟩
  rw [sqrt_sq hs.le] at hφ ⊢
  have hc : HasDerivAt (fun t => cos (φ t)) (-sin (φ t) * (s * M)) t := hφ.cos
  have hsn : HasDerivAt (fun t => sin (φ t)) (cos (φ t) * (s * M)) t := hφ.sin
  constructor
  · have h : HasDerivAt (fun t => cos (φ t) * u₀ - s * sin (φ t) * v₀)
        (-sin (φ t) * (s * M) * u₀ - s * (cos (φ t) * (s * M)) * v₀) t :=
      (hc.mul_const u₀).sub ((hsn.const_mul s).mul_const v₀)
    have e : M * (-s ^ 2 * (sin (φ t) / s * u₀ + cos (φ t) * v₀)) =
        -sin (φ t) * (s * M) * u₀ - s * (cos (φ t) * (s * M)) * v₀ := by
      field_simp
      ring
    rw [e]
    exact h
  · have h : HasDerivAt (fun t => sin (φ t) / s * u₀ + cos (φ t) * v₀)
        (cos (φ t) * (s * M) / s * u₀ + -sin (φ t) * (s * M) * v₀) t :=
      ((hsn.div_const s).mul_const u₀).add (hc.mul_const v₀)
    have e : M * (cos (φ t) * u₀ - s * sin (φ t) * v₀) =
        cos (φ t) * (s * M) / s * u₀ + -sin (φ t) * (s * M) * v₀ := by
      field_simp
      ring
    rw [e]
    exact h

/-- The phase of Eq. (D3): cos (arctan (4 / 9)) = 9 / sqrt 97 and
sin (arctan (4 / 9)) = 4 / sqrt 97. -/
theorem cos_sin_phase : cos (arctan (4 / 9)) = 9 / √97 ∧ sin (arctan (4 / 9)) = 4 / √97 := by
  have h : √(1 + (4 / 9 : ℝ) ^ 2) = √97 / 9 := by
    rw [show 1 + (4 / 9 : ℝ) ^ 2 = 97 / 9 ^ 2 by norm_num, sqrt_div (by norm_num),
      sqrt_sq (by norm_num)]
  have h97 : 0 < √97 := sqrt_pos.mpr (by norm_num)
  rw [cos_arctan, sin_arctan, h]
  constructor <;> field_simp

theorem sqrt_quarter : √(1 / 4 : ℝ) = 1 / 2 := by
  rw [show (1 / 4 : ℝ) = (1 / 2) ^ 2 by norm_num, sqrt_sq (by norm_num)]

theorem sqrt_four : √(4 : ℝ) = 2 := by
  rw [show (4 : ℝ) = 2 ^ 2 by norm_num, sqrt_sq (by norm_num)]

/-- The pulses of Eq. (D3), with M = 1 and phi = arctan (4 / 9). Their depths and durations are
(1/4, 2 phi), (1, phi) and (4, phi / 2), and each phase is sqrt (depth) * duration. -/
def pulseL : Matrix (Fin 2) (Fin 2) ℝ := pulse (1 / 4) (√(1 / 4) * (2 * arctan (4 / 9)))

def pulseC : Matrix (Fin 2) (Fin 2) ℝ := pulse 1 (√1 * arctan (4 / 9))

def pulseH : Matrix (Fin 2) (Fin 2) ℝ := pulse 4 (√4 * (arctan (4 / 9) / 2))

/-- Eq. (D3), first transfer. -/
theorem pulseL_eq : pulseL = (1 / √97) • !![9, -2; 8, 9] := by
  obtain ⟨hc, hsn⟩ := cos_sin_phase
  have hφ : √(1 / 4 : ℝ) * (2 * arctan (4 / 9)) = arctan (4 / 9) := by
    rw [sqrt_quarter]
    ring
  rw [pulseL, hφ, pulse, sqrt_quarter, hc, hsn]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

/-- Eq. (D3), second transfer. -/
theorem pulseC_eq : pulseC = (1 / √97) • !![9, -4; 4, 9] := by
  obtain ⟨hc, hsn⟩ := cos_sin_phase
  rw [pulseC, sqrt_one, one_mul, pulse, sqrt_one, hc, hsn]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

/-- Eq. (D3), third transfer. -/
theorem pulseH_eq : pulseH = (1 / √97) • !![9, -8; 2, 9] := by
  obtain ⟨hc, hsn⟩ := cos_sin_phase
  have hφ : √(4 : ℝ) * (arctan (4 / 9) / 2) = arctan (4 / 9) := by
    rw [sqrt_four]
    ring
  rw [pulseH, hφ, pulse, sqrt_four, hc, hsn]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

/-- The state after the first pulse L, from the entry x = 1, that is from (1, 1). -/
theorem pulseL_vec : pulseL.mulVec ![1, 1] = (1 / √97) • ![7, 17] := by
  rw [pulseL_eq]
  ext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

/-- The state after L then C. -/
theorem pulseCL_vec : (pulseC * pulseL).mulVec ![1, 1] = (1 / 97 : ℝ) • ![-5, 181] := by
  have h2 : (√97)⁻¹ ^ 2 = 1 / 97 := by
    rw [inv_pow, sq_sqrt (by norm_num), one_div]
  rw [← Matrix.mulVec_mulVec, pulseL_vec, pulseC_eq]
  ext i
  fin_cases i
  · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    linear_combination (-5) * h2
  · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    linear_combination 181 * h2

/-- The state after L then H. -/
theorem pulseHL_vec : (pulseH * pulseL).mulVec ![1, 1] = (1 / 97 : ℝ) • ![-73, 167] := by
  have h2 : (√97)⁻¹ ^ 2 = 1 / 97 := by
    rw [inv_pow, sq_sqrt (by norm_num), one_div]
  rw [← Matrix.mulVec_mulVec, pulseL_vec, pulseH_eq]
  ext i
  fin_cases i
  · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    linear_combination (-73) * h2
  · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    linear_combination 167 * h2

/-- Chronological order L, C, H ends at a positive multiple of (-1493, 1619). -/
theorem endpoint_LCH :
    (pulseH * pulseC * pulseL).mulVec ![1, 1] = (1 / (97 * √97)) • ![-1493, 1619] := by
  rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, pulseCL_vec, pulseH_eq]
  ext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

/-- Chronological order L, H, C ends at a positive multiple of (-1325, 1211). -/
theorem endpoint_LHC :
    (pulseC * pulseH * pulseL).mulVec ![1, 1] = (1 / (97 * √97)) • ![-1325, 1211] := by
  rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, pulseHL_vec, pulseC_eq]
  ext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

/-- The endpoints x = u / v are -1493 / 1619, above the exit -1, and -1325 / 1211, below it. -/
theorem endpoint_ratios :
    (pulseH * pulseC * pulseL).mulVec ![1, 1] 0 / (pulseH * pulseC * pulseL).mulVec ![1, 1] 1 =
        -1493 / 1619 ∧
      (pulseC * pulseH * pulseL).mulVec ![1, 1] 0 / (pulseC * pulseH * pulseL).mulVec ![1, 1] 1 =
        -1325 / 1211 ∧
      (-1 : ℝ) < -1493 / 1619 ∧ (-1325 : ℝ) / 1211 < -1 := by
  have h97 : 0 < √97 := sqrt_pos.mpr (by norm_num)
  rw [endpoint_LCH, endpoint_LHC]
  refine ⟨?_, ?_, by norm_num, by norm_num⟩
  · simp
    field_simp
  · simp
    field_simp

/-- Both orders have total time 7 phi / 2, integrated phase 3 phi and depth-weighted dose
7 phi / 2 (with M = 1). These order-blind summaries do not determine crossing. -/
theorem pulse_summaries (φ : ℝ) :
    2 * φ + φ + φ / 2 = 7 * φ / 2 ∧ 2 * φ + φ / 2 + φ = 7 * φ / 2 ∧
      √(1 / 4) * (2 * φ) + √1 * φ + √4 * (φ / 2) = 3 * φ ∧
      1 / 4 * (2 * φ) + 1 * φ + 4 * (φ / 2) = 7 * φ / 2 := by
  rw [sqrt_quarter, sqrt_one, sqrt_four]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- For a phase theta in [0, arctan (4 / 9)]: sin theta >= 0, cos theta > 0 and
9 sin theta <= 4 cos theta. -/
theorem phase_cone {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ arctan (4 / 9)) :
    0 ≤ sin θ ∧ 0 < cos θ ∧ 9 * sin θ ≤ 4 * cos θ := by
  have hφ := arctan_lt_pi_div_two (4 / 9)
  have hθ : θ ∈ Set.Ioo (-(π / 2)) (π / 2) := ⟨by linarith [pi_pos], lt_of_le_of_lt h1 hφ⟩
  have hφmem : arctan (4 / 9) ∈ Set.Ioo (-(π / 2)) (π / 2) :=
    ⟨neg_pi_div_two_lt_arctan _, hφ⟩
  have hcos : 0 < cos θ := cos_pos_of_mem_Ioo hθ
  have hsin : 0 ≤ sin θ := sin_nonneg_of_nonneg_of_le_pi h0 (by linarith [hθ.2, pi_pos])
  have htan : tan θ ≤ 4 / 9 := by
    have h := strictMonoOn_tan.monotoneOn hθ hφmem h1
    rwa [tan_arctan] at h
  rw [tan_eq_sin_div_cos, div_le_iff₀ hcos] at htan
  exact ⟨hsin, hcos, by linarith⟩

/-- No pole. At a phase theta in [0, arctan (4 / 9)] of a pulse of depth a, from a positive
multiple of (p, q) with q > 0 and (4 / 9) p / sqrt a + q > 0, the second component v stays
positive. -/
theorem stage_no_pole {a k p q θ : ℝ} (hk : 0 < k) (h0 : 0 ≤ θ) (h1 : θ ≤ arctan (4 / 9))
    (hq : 0 < q) (hq' : 0 < 4 / 9 * (p / √a) + q) :
    0 < (pulse a θ).mulVec (k • ![p, q]) 1 := by
  obtain ⟨hsin, hcos, hcone⟩ := phase_cone h0 h1
  rw [(pulse_state a θ k p q).2]
  refine mul_pos hk ?_
  have e : sin θ / √a * p + cos θ * q =
      (cos θ - 9 / 4 * sin θ) * q + 9 / 4 * sin θ * (4 / 9 * (p / √a) + q) := by ring
  rw [e]
  have h2 : 0 ≤ (cos θ - 9 / 4 * sin θ) * q := mul_nonneg (by linarith) hq.le
  rcases hsin.eq_or_lt with h | h
  · have h3 : (cos θ - 9 / 4 * sin θ) * q = cos θ * q := by rw [← h]; ring
    have h4 := mul_pos hcos hq
    have h5 : 9 / 4 * sin θ * (4 / 9 * (p / √a) + q) = 0 := by rw [← h]; ring
    linarith
  · have h3 : 0 < 9 / 4 * sin θ * (4 / 9 * (p / √a) + q) := mul_pos (by linarith) hq'
    linarith

/-- Above the exit. If also p + q > 0 and p + q + (4 / 9) (p / sqrt a - sqrt a q) > 0, then
u + v stays positive. With v > 0 this says x = u / v > -1. -/
theorem stage_above_exit {a k p q θ : ℝ} (hk : 0 < k) (h0 : 0 ≤ θ) (h1 : θ ≤ arctan (4 / 9))
    (hpq : 0 < p + q) (hpq' : 0 < p + q + 4 / 9 * (p / √a - √a * q)) :
    0 < (pulse a θ).mulVec (k • ![p, q]) 0 + (pulse a θ).mulVec (k • ![p, q]) 1 := by
  obtain ⟨hsin, hcos, hcone⟩ := phase_cone h0 h1
  rw [(pulse_state a θ k p q).1, (pulse_state a θ k p q).2, ← mul_add]
  refine mul_pos hk ?_
  have e : cos θ * p - √a * sin θ * q + (sin θ / √a * p + cos θ * q) =
      (cos θ - 9 / 4 * sin θ) * (p + q) +
        9 / 4 * sin θ * (p + q + 4 / 9 * (p / √a - √a * q)) := by ring
  rw [e]
  have h2 : 0 ≤ (cos θ - 9 / 4 * sin θ) * (p + q) := mul_nonneg (by linarith) hpq.le
  rcases hsin.eq_or_lt with h | h
  · have h3 : (cos θ - 9 / 4 * sin θ) * (p + q) = cos θ * (p + q) := by rw [← h]; ring
    have h4 := mul_pos hcos hpq
    have h5 : 9 / 4 * sin θ * (p + q + 4 / 9 * (p / √a - √a * q)) = 0 := by rw [← h]; ring
    linarith
  · have h3 : 0 < 9 / 4 * sin θ * (p + q + 4 / 9 * (p / √a - √a * q)) :=
      mul_pos (by linarith) hpq'
    linarith

/-- A state (u, v) is before any pole and above the exit x = -1 when v > 0 and u + v > 0. -/
def aboveExit (w : Fin 2 → ℝ) : Prop := 0 < w 1 ∧ 0 < w 0 + w 1

/-- Chronological order L, C, H from the entry x = 1. At every phase theta of every pulse the
state is before any pole and above the exit, so this order never reaches the exit -1. -/
theorem LCH_never_crosses {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ arctan (4 / 9)) :
    aboveExit ((pulse (1 / 4) θ).mulVec ![1, 1]) ∧
      aboveExit ((pulse 1 θ).mulVec (pulseL.mulVec ![1, 1])) ∧
      aboveExit ((pulse 4 θ).mulVec ((pulseC * pulseL).mulVec ![1, 1])) := by
  have h97 : 0 < 1 / √97 := by positivity
  have e1 : (![1, 1] : Fin 2 → ℝ) = (1 : ℝ) • ![1, 1] := (one_smul ℝ _).symm
  unfold aboveExit
  rw [pulseCL_vec, pulseL_vec, e1]
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · exact stage_no_pole one_pos h0 h1 (by norm_num) (by rw [sqrt_quarter]; norm_num)
  · exact stage_above_exit one_pos h0 h1 (by norm_num) (by rw [sqrt_quarter]; norm_num)
  · exact stage_no_pole h97 h0 h1 (by norm_num) (by rw [sqrt_one]; norm_num)
  · exact stage_above_exit h97 h0 h1 (by norm_num) (by rw [sqrt_one]; norm_num)
  · exact stage_no_pole (by norm_num) h0 h1 (by norm_num) (by rw [sqrt_four]; norm_num)
  · exact stage_above_exit (by norm_num) h0 h1 (by norm_num) (by rw [sqrt_four]; norm_num)

/-- Components of a multiple of a state. -/
theorem smul_state (c p q : ℝ) : (c • ![p, q]) 0 = c * p ∧ (c • ![p, q]) 1 = c * q := by
  constructor <;> simp

/-- Chronological order L, H, C from the entry x = 1. No pole occurs at any phase of any pulse,
and the endpoint has v > 0 and u + v < 0: it lies below the exit -1. -/
theorem LHC_ends_below {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ arctan (4 / 9)) :
    0 < (pulse (1 / 4) θ).mulVec ![1, 1] 1 ∧
      0 < (pulse 4 θ).mulVec (pulseL.mulVec ![1, 1]) 1 ∧
      0 < (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 1 ∧
      0 < (pulseC * pulseH * pulseL).mulVec ![1, 1] 1 ∧
      (pulseC * pulseH * pulseL).mulVec ![1, 1] 0 +
        (pulseC * pulseH * pulseL).mulVec ![1, 1] 1 < 0 := by
  have h97 : 0 < 1 / √97 := by positivity
  have hc : 0 < 1 / (97 * √97) := by positivity
  have e1 : (![1, 1] : Fin 2 → ℝ) = (1 : ℝ) • ![1, 1] := (one_smul ℝ _).symm
  rw [endpoint_LHC, pulseHL_vec, pulseL_vec, e1, (smul_state _ _ _).1, (smul_state _ _ _).2]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact stage_no_pole one_pos h0 h1 (by norm_num) (by rw [sqrt_quarter]; norm_num)
  · exact stage_no_pole h97 h0 h1 (by norm_num) (by rw [sqrt_four]; norm_num)
  · exact stage_no_pole (by norm_num) h0 h1 (by norm_num) (by rw [sqrt_one]; norm_num)
  · positivity
  · linarith

/-- In the order L, H, C the state reaches the exit during the last pulse: at some phase theta of
that pulse, v > 0 and u + v = 0, that is x = -1. -/
theorem LHC_crosses : ∃ θ : ℝ, 0 < θ ∧ θ < arctan (4 / 9) ∧
    0 < (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 1 ∧
    (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 0 +
      (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 1 = 0 := by
  obtain ⟨hc, hsn⟩ := cos_sin_phase
  have h97 : 0 < √97 := sqrt_pos.mpr (by norm_num)
  have hφ0 : 0 < arctan (4 / 9) := arctan_pos.mpr (by norm_num)
  have hf : ∀ θ : ℝ, (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 0 +
      (pulse 1 θ).mulVec ((pulseH * pulseL).mulVec ![1, 1]) 1 =
      1 / 97 * (94 * cos θ - 240 * sin θ) := by
    intro θ
    rw [pulseHL_vec, (pulse_state 1 θ _ _ _).1, (pulse_state 1 θ _ _ _).2, sqrt_one]
    ring
  have hcont : ContinuousOn (fun θ : ℝ => 1 / 97 * (94 * cos θ - 240 * sin θ))
      (Set.Icc 0 (arctan (4 / 9))) := by fun_prop
  have hend : 1 / 97 * (94 * (9 / √97) - 240 * (4 / √97)) = -114 / (97 * √97) := by
    field_simp
    ring
  have hmem : (0 : ℝ) ∈
      Set.Ioo (1 / 97 * (94 * cos (arctan (4 / 9)) - 240 * sin (arctan (4 / 9))))
        (1 / 97 * (94 * cos 0 - 240 * sin 0)) := by
    rw [hc, hsn, cos_zero, sin_zero, hend]
    exact ⟨div_neg_of_neg_of_pos (by norm_num) (by positivity), by norm_num⟩
  obtain ⟨θ, ⟨hθ0, hθ1⟩, hθ⟩ := intermediate_value_Ioo' hφ0.le hcont hmem
  refine ⟨θ, hθ0, hθ1, ?_, ?_⟩
  · rw [pulseHL_vec]
    exact stage_no_pole (by norm_num) hθ0.le hθ1.le (by norm_num) (by rw [sqrt_one]; norm_num)
  · rw [hf θ]
    exact hθ

/-- The anti-involution R of Appendix D exchanges the two diagonal entries. -/
def rev (P : Matrix (Fin 2) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![P 1 1, P 0 1; P 1 0, P 0 0]

/-- R reverses products. -/
theorem rev_mul (P Q : Matrix (Fin 2) (Fin 2) ℝ) : rev (P * Q) = rev Q * rev P := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rev, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- R fixes every pulse. -/
theorem rev_pulse (a φ : ℝ) : rev (pulse a φ) = pulse a φ := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rev, pulse]

theorem rev_one : rev 1 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rev]

/-- R is an involution. -/
theorem rev_rev (P : Matrix (Fin 2) (Fin 2) ℝ) : rev (rev P) = P := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rev]

/-- So R turns a product of pulses into the product in the opposite order. -/
theorem rev_prod (l : List (Matrix (Fin 2) (Fin 2) ℝ)) (h : ∀ P ∈ l, rev P = P) :
    rev l.prod = l.reverse.prod := by
  induction l with
  | nil => simpa using rev_one
  | cons P l ih =>
    rw [List.prod_cons, rev_mul, List.reverse_cons, List.prod_append, List.prod_singleton,
      ih fun Q hQ => h Q (List.mem_cons_of_mem _ hQ), h P List.mem_cons_self]

/-- The crossing functional (1, c) P (c, 1)^T for entry c and exit -c. -/
def crossing (c : ℝ) (P : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  P.mulVec ![c, 1] 0 + c * P.mulVec ![c, 1] 1

/-- Before a pole (v > 0), the endpoint x = u / v is below the exit -c exactly when the crossing
functional is negative. -/
theorem crossing_neg_iff (c : ℝ) (P : Matrix (Fin 2) (Fin 2) ℝ) (hv : 0 < P.mulVec ![c, 1] 1) :
    P.mulVec ![c, 1] 0 / P.mulVec ![c, 1] 1 < -c ↔ crossing c P < 0 := by
  unfold crossing
  rw [div_lt_iff₀ hv]
  constructor <;> intro h <;> linarith

/-- R leaves the crossing functional unchanged. -/
theorem crossing_rev (c : ℝ) (P : Matrix (Fin 2) (Fin 2) ℝ) :
    crossing c (rev P) = crossing c P := by
  simp [crossing, rev, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  ring

/-- Complete reversal is a blind spot. Reversing the order of any sequence of pulses leaves the
crossing functional unchanged, so it cannot change whether the exit -c is crossed from the entry c
before poles. Other reorderings can (theorems LCH_never_crosses and LHC_crosses). -/
theorem crossing_reverse (c : ℝ) (l : List (ℝ × ℝ)) :
    crossing c ((l.map fun p => pulse p.1 p.2).reverse.prod) =
      crossing c ((l.map fun p => pulse p.1 p.2).prod) := by
  rw [← rev_prod, crossing_rev]
  intro P hP
  obtain ⟨p, -, rfl⟩ := List.mem_map.mp hP
  exact rev_pulse p.1 p.2

/-! ## Appendix B.2: the multiplier is flat at zero and keeps the fold asymptote -/

/-- The multiplier is flat at zero: every derivative of order n >= 1 vanishes there. -/
theorem mult_flat (ε : ℝ) {d : ℝ} (hd : 0 < d) {n : ℕ} (hn : n ≠ 0) :
    iteratedDeriv n (mult ε d) 0 = 0 := by
  have hcd : ContDiff ℝ ((n : ℕ∞) : WithTop ℕ∞) (mult ε d) := contDiff_mult ε hd
  have hcont : Continuous (iteratedDeriv n (mult ε d)) :=
    hcd.continuous_iteratedDeriv n (by exact_mod_cast le_rfl)
  have hzero : ∀ x : ℝ, 0 < x → iteratedDeriv n (mult ε d) x = 0 := by
    intro x hx
    have hev : mult ε d =ᶠ[𝓝 x] fun _ => (1 : ℝ) := by
      filter_upwards [Ioi_mem_nhds hx] with y hy
      exact mult_of_nonneg ε hd (le_of_lt hy)
    rw [hev.iteratedDeriv_eq n, iteratedDeriv_const]
    simp [hn]
  have h1 : Tendsto (iteratedDeriv n (mult ε d)) (𝓝[>] 0)
      (𝓝 (iteratedDeriv n (mult ε d) 0)) :=
    (hcont.tendsto 0).mono_left nhdsWithin_le_nhds
  have h2 : Tendsto (iteratedDeriv n (mult ε d)) (𝓝[>] 0) (𝓝 0) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x hx
    exact (hzero x hx).symm
  exact tendsto_nhds_unique h1 h2

/-- The multiplier lies between 1 and 1 + eps x^2 / d. -/
theorem mult_bounds {ε d : ℝ} (hε : 0 < ε) (hd : 0 < d) (x : ℝ) :
    1 ≤ mult ε d x ∧ mult ε d x ≤ 1 + ε * (x ^ 2 / d) := by
  rcases lt_or_ge x 0 with hx | hx
  · rw [mult_of_neg ε hd hx]
    have hx2 : 0 < x ^ 2 := by nlinarith
    have h1 : exp (-d / x ^ 2) ≤ x ^ 2 / d := by
      have h := add_one_le_exp (d / x ^ 2)
      rw [neg_div, exp_neg, inv_le_comm₀ (exp_pos _) (div_pos hx2 hd), inv_div]
      linarith
    have h2 := mul_pos hε (exp_pos (-d / x ^ 2))
    have h3 := mul_le_mul_of_nonneg_left h1 hε.le
    constructor <;> linarith
  · rw [mult_of_nonneg ε hd hx]
    have h : 0 ≤ ε * (x ^ 2 / d) := by positivity
    constructor <;> linarith

/-- The modified passage time is within (A + B) eps / (M d) of the normal-form passage time,
whatever the margin. -/
theorem modified_passage_close {ε d M A B a : ℝ} (hε : 0 < ε) (hd : 0 < d) (hM : 0 < M)
    (ha : 0 < a) (hAB : -B ≤ A) :
    passageTime M A B a - (A + B) * (ε / (M * d)) ≤
      ∫ x in (-B)..A, (M * (a + x ^ 2) * mult ε d x)⁻¹ := by
  have hmpos : ∀ x, 0 < mult ε d x := fun x => lt_of_lt_of_le one_pos (mult_bounds hε hd x).1
  have hc0 : Continuous fun x : ℝ => (M * (a + x ^ 2))⁻¹ :=
    (continuous_const.mul (continuous_const.add (continuous_pow 2))).inv₀
      (fun x => (show 0 < M * (a + x ^ 2) by positivity).ne')
  have hc1 : Continuous fun x : ℝ => (M * (a + x ^ 2) * mult ε d x)⁻¹ :=
    ((continuous_const.mul (continuous_const.add (continuous_pow 2))).mul
      (continuous_mult ε d)).inv₀
      (fun x => (mul_pos (show 0 < M * (a + x ^ 2) by positivity) (hmpos x)).ne')
  have hpt : ∀ x : ℝ,
      (M * (a + x ^ 2))⁻¹ - ε / (M * d) ≤ (M * (a + x ^ 2) * mult ε d x)⁻¹ := by
    intro x
    obtain ⟨hm1, hm2⟩ := mult_bounds hε hd x
    have hm := hmpos x
    have hP : 0 < M * (a + x ^ 2) := by positivity
    have hPi : 0 < (M * (a + x ^ 2))⁻¹ := inv_pos.mpr hP
    have h1 : 2 - mult ε d x ≤ (mult ε d x)⁻¹ := by
      rw [inv_eq_one_div, le_div_iff₀ hm]
      nlinarith [sq_nonneg (mult ε d x - 1)]
    have h2 : (M * (a + x ^ 2))⁻¹ * x ^ 2 ≤ 1 / M := by
      rw [inv_mul_eq_div, div_le_div_iff₀ hP hM]
      nlinarith [mul_pos hM ha]
    have h3 := mul_le_mul_of_nonneg_left h1 hPi.le
    have h4 : (M * (a + x ^ 2))⁻¹ * (mult ε d x - 1) ≤
        (M * (a + x ^ 2))⁻¹ * (ε * (x ^ 2 / d)) :=
      mul_le_mul_of_nonneg_left (by linarith) hPi.le
    have h5 : ε / d * ((M * (a + x ^ 2))⁻¹ * x ^ 2) ≤ ε / d * (1 / M) :=
      mul_le_mul_of_nonneg_left h2 (by positivity)
    have e1 : (M * (a + x ^ 2))⁻¹ * (ε * (x ^ 2 / d)) =
        ε / d * ((M * (a + x ^ 2))⁻¹ * x ^ 2) := by ring
    have e2 : ε / d * (1 / M) = ε / (M * d) := by ring
    have e3 : (M * (a + x ^ 2) * mult ε d x)⁻¹ =
        (M * (a + x ^ 2))⁻¹ * (mult ε d x)⁻¹ := mul_inv _ _
    rw [e3]
    linarith [mul_sub (M * (a + x ^ 2))⁻¹ 2 (mult ε d x),
      mul_sub (M * (a + x ^ 2))⁻¹ (mult ε d x) 1]
  have hmono : ∫ x in (-B)..A, ((M * (a + x ^ 2))⁻¹ - ε / (M * d)) ≤
      ∫ x in (-B)..A, (M * (a + x ^ 2) * mult ε d x)⁻¹ :=
    intervalIntegral.integral_mono_on hAB ((hc0.sub continuous_const).intervalIntegrable _ _)
      (hc1.intervalIntegrable _ _) (fun x _ => hpt x)
  have e : ∫ x in (-B)..A, ((M * (a + x ^ 2))⁻¹ - ε / (M * d)) =
      passageTime M A B a - (A + B) * (ε / (M * d)) := by
    have hi0 : IntervalIntegrable (fun x : ℝ => (M * (a + x ^ 2))⁻¹) MeasureTheory.volume
        (-B) A := hc0.intervalIntegrable _ _
    have hi1 : IntervalIntegrable (fun _ : ℝ => ε / (M * d)) MeasureTheory.volume (-B) A :=
      continuous_const.intervalIntegrable _ _
    rw [intervalIntegral.integral_sub hi0 hi1, integral_passage A B hM ha,
      intervalIntegral.integral_const, smul_eq_mul]
    ring
  rw [← e]
  exact hmono

/-- Appendix B.2: the modified system keeps the fold asymptote. M sqrt a T tends to pi as the
margin tends to zero, exactly as for the normal form. -/
theorem modified_shallow {ε d M A B : ℝ} (hε : 0 < ε) (hd : 0 < d) (hM : 0 < M) (hA : 0 < A)
    (hB : 0 < B) :
    Tendsto (fun a : ℝ => M * √a * ∫ x in (-B)..A, (M * (a + x ^ 2) * mult ε d x)⁻¹)
      (𝓝[>] 0) (𝓝 π) := by
  have hup := passageTime_shallow hM hA hB
  have hs : Tendsto (fun a : ℝ => √a) (𝓝[>] 0) (𝓝 0) := by
    have h := (continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
    simpa using h
  have hlow : Tendsto (fun a : ℝ => M * √a * passageTime M A B a -
      M * √a * ((A + B) * (ε / (M * d)))) (𝓝[>] 0)
      (𝓝 (π - M * 0 * ((A + B) * (ε / (M * d))))) :=
    hup.sub ((hs.const_mul M).mul_const ((A + B) * (ε / (M * d))))
  have e : π - M * 0 * ((A + B) * (ε / (M * d))) = π := by ring
  rw [e] at hlow
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow hup ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with a ha
    have h := modified_passage_close hε hd hM ha (by linarith : -B ≤ A)
    have hMs : 0 ≤ M * √a := by positivity
    have h' := mul_le_mul_of_nonneg_left h hMs
    rw [mul_sub] at h'
    exact h'
  · filter_upwards [self_mem_nhdsWithin] with a ha
    have h := integral_modified_lt (continuous_mult ε d) (fun x hx => mult_of_nonneg ε hd hx)
      (fun x hx => one_lt_mult hε hd hx) hM ha hA.le hB
    exact mul_le_mul_of_nonneg_left h.le (by positivity)

/-! ## Audit: the axioms every theorem of this file depends on -/

#print axioms passageAngle_pos
#print axioms passageAngle_lt_pi
#print axioms returnRate_pos
#print axioms product_eq
#print axioms product_mem
#print axioms passageTime_bounds
#print axioms passageTime_sharp
#print axioms affine_identity
#print axioms affine_admissible
#print axioms sections_of_line
#print axioms passageAngle_scale
#print axioms passageAngle_eq
#print axioms forecast_eq
#print axioms sqrt_eq_rate_div
#print axioms three_rate
#print axioms known_mobility
#print axioms line_of_rates
#print axioms mobility_bias
#print axioms product_threshold_error
#print axioms three_rate_threshold_error
#print axioms drift_eq_zero_iff
#print axioms drift_hasDerivAt_stable
#print axioms drift_hasDerivAt_unstable
#print axioms traj_zero
#print axioms mul_passageTime
#print axioms traj_angle_mem
#print axioms traj_hasDerivAt
#print axioms traj_passageTime
#print axioms traj_gt
#print axioms product_tendsto_two_pi
#print axioms div_lt_arctan
#print axioms effExponent_mem
#print axioms passageTime_hasDerivAt
#print axioms modDrift_of_nonneg
#print axioms modDrift_eq_zero_iff
#print axioms modDrift_hasDerivAt_stable
#print axioms modDrift_neg
#print axioms integral_passage
#print axioms integral_modified_lt
#print axioms mult_of_nonneg
#print axioms mult_of_neg
#print axioms continuous_mult
#print axioms one_lt_mult
#print axioms counterexample
#print axioms auxFactor_of_pos
#print axioms contDiff_auxFactor
#print axioms mult_eq_smooth
#print axioms contDiff_mult
#print axioms counterexample_smooth
#print axioms time_eq_integral
#print axioms modified_passage_time
#print axioms modified_arrives_early
#print axioms normal_form_consistent
#print axioms normal_form_passage_time
#print axioms positive_region_trajectory
#print axioms counterexample_arrives_early
#print axioms angle_eq_of_mem_Ioo
#print axioms affine_converse
#print axioms sections_unique
#print axioms line_of_two_points
#print axioms transform_hasDerivAt
#print axioms two_effExponent
#print axioms three_rate_sensitivity
#print axioms product_sensitivity
#print axioms mirror_product
#print axioms rate_sq_linear
#print axioms rate_sq_not_identifying
#print axioms product_unequal_mobility
#print axioms product_linear_mobility
#print axioms product_kink
#print axioms kink_example
#print axioms same_rate_different_time
#print axioms rescue_coordinate
#print axioms clock_hasDerivAt
#print axioms clock_passage
#print axioms passage_speed_bound
#print axioms tendsto_arctan_div
#print axioms passageTime_offset
#print axioms atan2_polar
#print axioms passageAngle_eq_atan2
#print axioms forecast_eq_atan2
#print axioms arctan_lt_of_pos
#print axioms sub_cube_lt_arctan
#print axioms passageTime_offset_bound
#print axioms affine_criterion
#print axioms scaled_section_of_rate
#print axioms three_rate_line
#print axioms passageTime_shallow
#print axioms sqrt_mul_arctan_tendsto
#print axioms sqrt_mul_passageAngle_tendsto
#print axioms passageTime_deep
#print axioms effExponent_tendsto_half
#print axioms effExponent_tendsto_one
#print axioms effExponent_not_monotone
#print axioms product_tendsto_two_pi_of_mobility
#print axioms riccati_ratio
#print axioms riccati_eigen
#print axioms riccati_rotation
#print axioms gap_mul_half_turn
#print axioms decay_of_hasDerivAt
#print axioms rescue_relaxation
#print axioms rescaled_flow
#print axioms reporter_branch_slope
#print axioms slope_sq_scaling
#print axioms noise_diagnostic
#print axioms cubic_reporter_rate
#print axioms backward_first_order
#print axioms mean_correction_coefficient
#print axioms scaling_invariance
#print axioms product_latency
#print axioms product_latency_tendsto
#print axioms rescue_drift_sign
#print axioms product_hasDerivAt_section
#print axioms log_product_hasDerivAt
#print axioms generator_sq
#print axioms pulse_state
#print axioms pulse_det
#print axioms pulse_solves
#print axioms cos_sin_phase
#print axioms sqrt_quarter
#print axioms sqrt_four
#print axioms pulseL_eq
#print axioms pulseC_eq
#print axioms pulseH_eq
#print axioms pulseL_vec
#print axioms pulseCL_vec
#print axioms pulseHL_vec
#print axioms endpoint_LCH
#print axioms endpoint_LHC
#print axioms endpoint_ratios
#print axioms pulse_summaries
#print axioms phase_cone
#print axioms stage_no_pole
#print axioms stage_above_exit
#print axioms LCH_never_crosses
#print axioms smul_state
#print axioms LHC_ends_below
#print axioms LHC_crosses
#print axioms rev_mul
#print axioms rev_pulse
#print axioms rev_one
#print axioms rev_rev
#print axioms rev_prod
#print axioms crossing_neg_iff
#print axioms crossing_rev
#print axioms crossing_reverse
#print axioms mult_flat
#print axioms mult_bounds
#print axioms modified_passage_close
#print axioms modified_shallow

end RescueWindow

end

