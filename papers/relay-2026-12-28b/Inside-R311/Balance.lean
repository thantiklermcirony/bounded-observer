import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset
namespace Balance311

/- Algebra after the assumed isotropic spectral reduction.
The physical reduction and the meaning of the probes are separate inputs. -/

theorem densities (lam mu S D : ℝ) (hs : S = 9*lam + 3*mu) (hd : D = lam + mu) :
    S + 6*mu = 9*D := by
  linarith

/-- The positive longitudinal magnitude exceeds a sixth of the mixed
magnitude by exactly one third of the shear weight parameter. -/
theorem sixth (S D mu : ℝ) (h : S + 6*mu = 9*D) (hm : 0 ≤ mu) :
    D/2 - (S/3)/6 = mu/3 ∧ (S/3)/6 ≤ D/2 ∧ (D/2 = (S/3)/6 ↔ mu = 0) := by
  refine ⟨by linarith, by linarith, ?_⟩
  constructor <;> intro he <;> linarith

/-- The discrepancy of the two inferences also measures the longitudinal slope. -/
theorem mismatch (S D mu Bs Bh Kn : ℝ)
    (h : S + 6*mu = 9*D) (hs : -3*Bs = S) (hh : Bh = 2*mu) (hk : Kn = -D/2) :
    Bh - Bs = 3*D ∧ Bh - Bs = -6*Kn := by
  constructor <;> linarith

/-- Polynomial division of the boosted response. Q denotes tr(Q²), N denotes
the squared norm of Qn, r is the squared longitudinal shift and w the
squared transverse shift. The denominator has been cleared. -/
theorem pair_polynomial (lam mu P A C Q N r w u : ℝ) :
    let S := 9*lam + 3*mu
    let D := lam + mu
    let t := A - C
    let T := Q - 2*N + C^2
    let E := 2*P*t - t^2 + T - 2*w
    let B := P*(3*C - A) + A^2/2 - A*C - 3*Q/2 + 3*N + 3*(r+w) + r
    let N₀ := lam*A^2 + mu*Q
    let N₁ := 2*lam*A*(P+C) + 2*mu*(P*C+N) + 4*D*r + 2*mu*w
    let N₂ := D*((P+C)^2 + 4*r)
    N₀ + u*N₁ + u^2*N₂ =
      (1+u)*(N₀ + u*(S/6*E + D*B)) + u^2*(lam*(P-t)^2 + mu*(P^2+T-2*w)) := by
  dsimp only
  ring

theorem invariant_ratios (a b c d : ℝ) :
    (2*a+c = 0 ∧ 2*b+d = 0 ∧ c+d = 0) ↔ (b = -a ∧ c = -2*a ∧ d = 2*a) := by
  constructor <;> rintro ⟨h₁, h₂, h₃⟩ <;> refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- A common coefficient and two nonnegative pure slopes force all three to vanish. -/
theorem no_pure_slope (B Js Jh : ℝ) (hs : 0 ≤ Js) (hh : 0 ≤ Jh)
    (es : -3*B = Js) (eh : B = Jh) : B = 0 ∧ Js = 0 ∧ Jh = 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem contact_conditions (B Js Jh cs ch : ℝ)
    (es : -3*B = Js + 2*cs) (eh : B = Jh + 2*ch) :
    cs + 3*ch = -(Js + 3*Jh)/2 ∧ (0 < B ↔ cs < -Js/2) := by
  refine ⟨by linarith, ?_⟩
  constructor <;> intro h <;> linarith

/-- The required change of both local terms for a prescribed shift is unique. -/
theorem contact_shift (B Js Jh cs ch delta cs' ch' : ℝ)
    (es : -3*B = Js + 2*cs) (eh : B = Jh + 2*ch) :
    (-3*(B+delta) = Js + 2*cs' ∧ B+delta = Jh + 2*ch') ↔
      (cs' = cs - 3*delta/2 ∧ ch' = ch + delta/2) := by
  constructor <;> rintro ⟨h₁, h₂⟩ <;> constructor <;> linarith

/-- No derivative is required to compare two pitches for a single positive mass. -/
theorem pitch_difference (s x y : ℝ) (hs : 0 < s) (hx : 0 ≤ x) (hy : x ≤ y) :
    y/(s*(s+y)) - x/(s*(s+x)) = (y-x)/((s+x)*(s+y)) := by
  have hu : 0 < s+x := by linarith
  have hv : 0 < s+y := by linarith
  field_simp
  ring

section Finite
variable {ι : Type*} (I : Finset ι) (w s : ι → ℝ)

theorem finite_pitch (hw : ∀ i ∈ I, 0 ≤ w i) (hs : ∀ i ∈ I, 0 < s i)
    (x y : ℝ) (hx : 0 ≤ x) (hy : x ≤ y) :
    (∑ i ∈ I, w i * (x/(s i*(s i+x)))) ≤ ∑ i ∈ I, w i * (y/(s i*(s i+y))) := by
  refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hw i hi)
  rw [← sub_nonneg, pitch_difference (s i) x y (hs i hi) hx hy]
  have h₁ := hs i hi
  have h₂ : 0 ≤ y := hx.trans hy
  exact div_nonneg (sub_nonneg.mpr hy) (by positivity)

/-- Two exact remainders follow from the same identity, with a double
root at the mean or simple roots at the two endpoints. -/
theorem inverse_remainder (hs : ∀ i ∈ I, 0 < s i) (a b : ℝ) :
    (∑ i ∈ I, w i * ((s i-a)*(s i-b))/s i) =
      (∑ i ∈ I, w i*s i) - (a+b)*(∑ i ∈ I, w i) + a*b*(∑ i ∈ I, w i/s i) := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  have h := hs i hi
  field_simp
  ring

theorem mean_range (l u m : ℝ) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hW : 0 < ∑ i ∈ I, w i) (hs : ∀ i ∈ I, l ≤ s i ∧ s i ≤ u)
    (hm : m = (∑ i ∈ I, w i*s i)/(∑ i ∈ I, w i)) : l ≤ m ∧ m ≤ u := by
  rw [hm, le_div_iff₀ hW, div_le_iff₀ hW, mul_sum, mul_sum]
  constructor
  · exact sum_le_sum fun i hi => by
      rw [mul_comm l]
      exact mul_le_mul_of_nonneg_left (hs i hi).1 (hw i hi)
  · exact sum_le_sum fun i hi => by
      rw [mul_comm u]
      exact mul_le_mul_of_nonneg_left (hs i hi).2 (hw i hi)

/-- The inverse moment at fixed mean and finite positive support.
Zero weights are allowed if total weight is positive. -/
theorem inverse_bounds (l u m : ℝ) (hl : 0 < l) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hW : 0 < ∑ i ∈ I, w i) (hs : ∀ i ∈ I, l ≤ s i ∧ s i ≤ u)
    (hm : m = (∑ i ∈ I, w i*s i)/(∑ i ∈ I, w i)) :
    (∑ i ∈ I, w i)/m ≤ (∑ i ∈ I, w i/s i) ∧
    (∑ i ∈ I, w i/s i) ≤ (∑ i ∈ I, w i)*(l+u-m)/(l*u) := by
  obtain ⟨lo, hi⟩ := mean_range I w s l u m hw hW hs hm
  have mp : 0 < m := hl.trans_le lo
  have up : 0 < u := mp.trans_le hi
  have sp : ∀ i ∈ I, 0 < s i := fun i h => hl.trans_le (hs i h).1
  have moment := (eq_div_iff hW.ne').mp hm
  constructor
  · have hn : 0 ≤ ∑ i ∈ I, w i * ((s i-m)*(s i-m))/s i :=
      sum_nonneg fun i h => div_nonneg (mul_nonneg (hw i h) (mul_self_nonneg _)) (sp i h).le
    rw [inverse_remainder I w s sp, ← moment] at hn
    rw [div_le_iff₀ mp, ← mul_le_mul_iff_right₀ mp]
    linarith only [hn]
  · have hn : (∑ i ∈ I, w i * ((s i-l)*(s i-u))/s i) ≤ 0 := by
      refine sum_nonpos fun i h => div_nonpos_of_nonpos_of_nonneg ?_ (sp i h).le
      exact mul_nonpos_of_nonneg_of_nonpos (hw i h)
        (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (hs i h).1) (sub_nonpos.mpr (hs i h).2))
    rw [inverse_remainder I w s sp, ← moment] at hn
    rw [le_div_iff₀ (mul_pos hl up)]
    linarith only [hn]

/-- Equality at the lower endpoint requires a single mass on positive weight.
Equality at the upper endpoint requires support on the two allowed endpoints. -/
theorem inverse_extremes (l u m : ℝ) (hl : 0 < l) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hW : 0 < ∑ i ∈ I, w i) (hs : ∀ i ∈ I, l ≤ s i ∧ s i ≤ u)
    (hm : m = (∑ i ∈ I, w i*s i)/(∑ i ∈ I, w i)) :
    ((∑ i ∈ I, w i/s i) = (∑ i ∈ I, w i)/m ↔
      ∀ i ∈ I, w i = 0 ∨ s i = m) ∧
    ((∑ i ∈ I, w i/s i) = (∑ i ∈ I, w i)*(l+u-m)/(l*u) ↔
      ∀ i ∈ I, w i = 0 ∨ s i = l ∨ s i = u) := by
  obtain ⟨lo, hi⟩ := mean_range I w s l u m hw hW hs hm
  have mp : 0 < m := hl.trans_le lo
  have up : 0 < u := mp.trans_le hi
  have sp : ∀ i ∈ I, 0 < s i := fun i h => hl.trans_le (hs i h).1
  have moment := (eq_div_iff hW.ne').mp hm
  constructor
  · have hn : ∀ i ∈ I, 0 ≤ w i * ((s i-m)*(s i-m))/s i :=
      fun i h => div_nonneg (mul_nonneg (hw i h) (mul_self_nonneg _)) (sp i h).le
    have rem : (∑ i ∈ I, w i * ((s i-m)*(s i-m))/s i) =
        m*((∑ i ∈ I, w i/s i)*m - ∑ i ∈ I, w i) := by
      rw [inverse_remainder I w s sp, ← moment]
      ring
    have he : ((∑ i ∈ I, w i/s i) = (∑ i ∈ I, w i)/m) ↔
        (∑ i ∈ I, w i * ((s i-m)*(s i-m))/s i) = 0 := by
      rw [eq_div_iff mp.ne', rem, mul_eq_zero, sub_eq_zero]
      simp [mp.ne']
    rw [he, sum_eq_zero_iff_of_nonneg hn]
    exact forall_congr' fun i => forall_congr' fun hi' => by
      simp [div_eq_zero_iff, (sp i hi').ne', mul_eq_zero, sub_eq_zero]
  · have hn : ∀ i ∈ I, w i * ((s i-l)*(s i-u))/s i ≤ 0 :=
      fun i h => div_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonneg_of_nonpos (hw i h)
          (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (hs i h).1) (sub_nonpos.mpr (hs i h).2)))
        (sp i h).le
    have rem : (∑ i ∈ I, w i * ((s i-l)*(s i-u))/s i) =
        (∑ i ∈ I, w i/s i)*(l*u) - (∑ i ∈ I, w i)*(l+u-m) := by
      rw [inverse_remainder I w s sp, ← moment]
      ring
    rw [eq_div_iff (mul_pos hl up).ne', ← sub_eq_zero, ← rem, sum_eq_zero_iff_of_nonpos hn]
    exact forall_congr' fun i => forall_congr' fun hi' => by
      simp [div_eq_zero_iff, (sp i hi').ne', mul_eq_zero, sub_eq_zero]

end Finite

#print axioms densities
#print axioms sixth
#print axioms mismatch
#print axioms pair_polynomial
#print axioms invariant_ratios
#print axioms no_pure_slope
#print axioms contact_conditions
#print axioms contact_shift
#print axioms pitch_difference
#print axioms finite_pitch
#print axioms inverse_remainder
#print axioms mean_range
#print axioms inverse_bounds
#print axioms inverse_extremes

end Balance311
