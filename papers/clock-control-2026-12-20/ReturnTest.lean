import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Spectral return of a two-level source. The probability measure argument
   uses the actual dark outcome and no energy cutoff. -/
namespace ReturnTest
open Real MeasureTheory

def gap (x : ℝ) := x * (x - 1)
noncomputable def dark (x : ℝ) := sin (π*x)^2
noncomputable def mid (x : ℝ) := (1-2*x)*cos (π*x)

theorem inside_left (x : ℝ) (hx : 0 ≤ x) (hy : x ≤ 1/2) :
    2*x ≤ sin (π*x) := by
  have h := Real.le_sin_mul (show 0 ≤ 2*x by linarith)
    (show 2*x ≤ 1 by linarith)
  rwa [show π/2*(2*x) = π*x by ring] at h

theorem pointwise (x : ℝ) : |gap x| ≤ gap x + |sin (π*x)| := by
  by_cases h : 0 ≤ gap x
  · rw [abs_of_nonneg h]
    linarith [abs_nonneg (sin (π*x))]
  rw [abs_of_neg (lt_of_not_ge h)]
  unfold gap at *
  have hx : 0 ≤ x := by nlinarith
  have hy : x ≤ 1 := by nlinarith [sq_nonneg (x-1)]
  have hs := le_abs_self (sin (π*x))
  rcases le_total x (1/2) with h1|h1
  · nlinarith [inside_left x hx h1]
  · have u := inside_left (1-x) (by linarith) (by linarith)
    rw [show π*(1-x) = π - π*x by ring, Real.sin_pi_sub] at u
    nlinarith [sq_nonneg (x-1)]

theorem gap_roots (x : ℝ) (h : |gap x| = 0) : x = 0 ∨ x = 1 := by
  rcases mul_eq_zero.mp (abs_eq_zero.mp h : x*(x-1)=0) with h0|h1
  · exact Or.inl h0
  · exact Or.inr (by linarith)

theorem strip (u : ℝ) (h : 0 ≤ u) :
    1 - |u^2-1| ≤ u*sin (π/2*u) := by
  rcases le_total u 1 with h1|h1
  · rw [abs_of_nonpos (show u^2-1 ≤ 0 by nlinarith)]
    nlinarith [mul_le_mul_of_nonneg_left (Real.le_sin_mul h h1) h]
  rw [abs_of_nonneg (show 0 ≤ u^2-1 by nlinarith)]
  rcases le_total u 2 with h2|h2
  · have a := Real.le_sin_mul (show 0 ≤ 2-u by linarith) (show 2-u ≤ 1 by linarith)
    rw [show π/2*(2-u) = π-π/2*u by ring, Real.sin_pi_sub] at a
    nlinarith [mul_le_mul_of_nonneg_left a h]
  · nlinarith [mul_le_mul_of_nonneg_left (Real.neg_one_le_sin (π/2*u)) h]

theorem midway (x : ℝ) : 1-4*|gap x| ≤ mid x := by
  have h := strip |1-2*x| (abs_nonneg _)
  rw [sq_abs, show (1-2*x)^2-1 = 4*gap x by unfold gap; ring,
      abs_mul, abs_of_pos (show (0:ℝ) < 4 by norm_num)] at h
  unfold mid
  rcases le_total 0 (1-2*x) with hp|hn
  · rwa [abs_of_nonneg hp, show π/2*(1-2*x) = π/2-π*x by ring,
         Real.sin_pi_div_two_sub] at h
  · rw [abs_of_nonpos hn, mul_neg, Real.sin_neg, neg_mul_neg,
        show π/2*(1-2*x) = π/2-π*x by ring, Real.sin_pi_div_two_sub] at h
    exact h

variable (μ : Measure ℝ) [IsProbabilityMeasure μ]

theorem mean_abs_square {f : ℝ → ℝ}
    (hf : Integrable f μ) (hs : Integrable (fun x => f x ^ 2) μ) :
    (∫ x, f x ∂μ)^2 ≤ ∫ x, f x ^ 2 ∂μ := by
  let c := ∫ x, f x ∂μ
  have h := integral_mono (μ := μ)
    ((hf.const_mul (2*c)).sub (integrable_const (c^2))) hs
    (show (fun x => 2*c*f x-c^2) ≤ (fun x => f x^2) from
      fun x => by dsimp; nlinarith [sq_nonneg (f x-c)])
  simp only [Pi.sub_apply] at h
  rw [integral_sub (hf.const_mul (2*c)) (integrable_const (c^2)),
      integral_const_mul, integral_const] at h
  simp only [probReal_univ, one_smul] at h
  unfold c at h
  linarith

theorem gap_bound (hg : Integrable gap μ)
    (h0 : ∫ x, gap x ∂μ = 0)
    (hs : Integrable (fun x => |sin (π*x)|) μ)
    (hd : Integrable dark μ) :
    (∫ x, |gap x| ∂μ)^2 ≤ ∫ x, dark x ∂μ := by
  have h := integral_mono hg.abs (hg.add hs) pointwise
  simp only [Pi.add_apply] at h
  rw [integral_add hg hs, h0, zero_add] at h
  have hs2 : Integrable (fun x => |sin (π*x)|^2) μ := by
    simpa only [sq_abs] using (show Integrable (fun x => sin (π*x)^2) μ from hd)
  apply le_trans (pow_le_pow_left₀ (integral_nonneg (fun x => abs_nonneg (gap x))) h 2)
  simpa only [sq_abs,dark] using mean_abs_square μ hs hs2

theorem exact_return (hg : Integrable gap μ)
    (h0 : ∫ x, gap x ∂μ = 0)
    (hs : Integrable (fun x => |sin (π*x)|) μ)
    (hd : Integrable dark μ) (h : ∫ x, dark x ∂μ = 0) :
    ∀ᵐ x ∂μ, x = 0 ∨ x = 1 := by
  have b := gap_bound μ hg h0 hs hd
  rw [h] at b
  have he : ∫ x, |gap x| ∂μ = 0 := by nlinarith
  have z := (integral_eq_zero_iff_of_nonneg (fun x => abs_nonneg (gap x)) hg.abs).mp he
  exact z.mono fun x hx => gap_roots x hx

theorem middle_reading (hg : Integrable gap μ) (hm : Integrable mid μ) :
    1 - 4 * (∫ x, |gap x| ∂μ) ≤ ∫ x, mid x ∂μ := by
  have b := integral_mono ((integrable_const (1:ℝ)).sub (hg.abs.const_mul 4)) hm midway
  simp only [Pi.sub_apply] at b
  rw [integral_sub (integrable_const (1:ℝ)) (hg.abs.const_mul 4),
      integral_const, integral_const_mul] at b
  simpa only [probReal_univ, one_smul] using b

theorem bright_middle (hg : Integrable gap μ) (hm : Integrable mid μ)
    (h0 : ∫ x, gap x ∂μ = 0)
    (hs : Integrable (fun x => |sin (π*x)|) μ)
    (hd : Integrable dark μ) (h : ∫ x, dark x ∂μ ≤ 1/10000) :
    24/25 ≤ ∫ x, mid x ∂μ := by
  have b := le_trans (gap_bound μ hg h0 hs hd) h
  nlinarith [middle_reading μ hg hm]

theorem middle_area (a u m : ℝ) (ha : 24/25 ≤ a)
    (hu : a^2 ≤ u) (hm : 2*u^2 ≤ m) : 169/100 ≤ m := by
  have h : (24/25)^2 ≤ u := by nlinarith
  nlinarith

theorem band_bound (p t m g : ℝ) (hp' : p ≤ 1/10000)
    (ht : t^2 ≤ 40) (hm : 169/100 ≤ m)
    (h : m^2 * g^2 / 4 ≤ 4*p*(1+t^2*g^2)) : g < 241/10000 := by
  have a : (169/100)^2 ≤ m^2 := by nlinarith
  have b : 4*p*t^2 ≤ 16/1000 := by nlinarith
  have c := mul_le_mul_of_nonneg_right a (sq_nonneg g)
  have d := mul_le_mul_of_nonneg_right b (sq_nonneg g)
  nlinarith

theorem live_separation (u d : ℝ) (hu : 2/5 ≤ u)
    (hd : 9/5*u - 1/25 ≤ d) : 17/25 ≤ d := by linarith

theorem fringe_bound (d s c p : ℝ) (hd : 17/25 ≤ d)
    (hu : d ≤ 17/4*s) (hs : s^2 = 1-c^2)
    (hp : (1-c)/2 ≤ p) : 4/625 ≤ p := by
  have h : 4/25 ≤ s := by linarith
  nlinarith [sq_nonneg (1-c)]

theorem two_checks (u d s c p a b : ℝ)
    (hd : 9/5*u - 1/25 ≤ d) (hu : d ≤ 17/4*s)
    (hs : s^2 = 1-c^2) (hp : (1-c)/2 ≤ p)
    (ha : a ≤ u + 1/100) (hb : p - 1/2000 ≤ b) :
    a ≤ 41/100 ∨ 59/10000 ≤ b := by
  rcases le_total u (2/5) with h|h
  · left; linarith
  · right; linarith [fringe_bound d s c p (live_separation u d h hd) hu hs hp]

end ReturnTest
