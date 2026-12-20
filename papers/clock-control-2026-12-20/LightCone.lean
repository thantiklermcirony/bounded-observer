import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Conserved linear response and the axial ambiguity.
   Hypotheses about laws of nature are stated separately in LightTest.md. -/
namespace LightCone

/-- Lorentz contraction of two symmetric stresses conserved at the same
    null covector with spatial direction 3. The 0 and 3 rows coincide. -/
theorem null_reduction (a b c d e f A B C D E F : ℝ) :
    a*A - 2*b*B - 2*c*C - 2*a*A + d*D + 2*e*E + 2*b*B
    + f*F + 2*c*C + a*A = d*D + f*F + 2*e*E := by ring

def response (g x y z X Y Z : ℝ) : ℝ :=
  (1+g)*(x*X+y*Y+2*z*Z)-g*(x+y)*(X+Y)

/-- No choice of one common rank-one axis separates the residues. -/
theorem same_axis (g x y s t : ℝ) :
    response g (s*x^2) (s*y^2) (s*x*y) (t*x^2) (t*y^2) (t*x*y)
      = s*t*(x^2+y^2)^2 := by unfold response; ring

theorem different_axes (g a b c d : ℝ) :
    response g (a^2) (b^2) (a*b) (c^2) (d^2) (c*d)
      = (1+g)*(a*c+b*d)^2 - g*(a^2+b^2)*(c^2+d^2) := by
  unfold response
  ring

theorem shear_and_trace (g x y z : ℝ) :
    2*response g x y z x y z =
      (1+g)*((x-y)^2+4*z^2)+(1-g)*(x+y)^2 := by
  unfold response
  ring

theorem positive_iff (g : ℝ) :
    (∀ x y z : ℝ, 0 ≤ response g x y z x y z) ↔ -1 ≤ g ∧ g ≤ 1 := by
  constructor
  · intro h
    have a := h 1 (-1) 0
    have b := h 1 1 0
    unfold response at a b
    constructor <;> linarith
  · rintro ⟨a,b⟩ x y z
    have s := mul_nonneg (show 0 ≤ 1+g by linarith)
      (show 0 ≤ (x-y)^2+4*z^2 by nlinarith [sq_nonneg (x-y),sq_nonneg z])
    have t := mul_nonneg (show 0 ≤ 1-g by linarith) (sq_nonneg (x+y))
    linarith [shear_and_trace g x y z]

theorem only_shear (g : ℝ)
    (h : response g 1 1 0 1 1 0 = 0) :
    g = 1 := by unfold response at h; linarith

theorem normalization (a b g : ℝ) (slow : a+b = 1) (light : g = -b) :
    a = 1+g ∧ b = -g := by constructor <;> linarith

theorem sky_average (g c : ℝ) :
    ((1+g)*((1+7*c^2)/15)-g*((6+2*c^2)/15))/(8/15) =
    (1+7*c^2-5*g*(1-c^2))/8 := by ring

theorem orthogonal (g f r : ℝ) (h : g = 1-2*f) (k : r = (1-5*g)/8) :
    r = -1/2+5*f/4 ∧ 3+6*r = 15*f/2 := by
  constructor <;> linarith

/-- The arithmetic uses the stated two-error window, no statistical law. -/
theorem cassini_window (g : ℝ) (pos : g ≤ 1)
    (low : 0.000021 - 2*0.000023 ≤ g-1) :
    0 ≤ (1-g)/2 ∧ (1-g)/2 ≤ 0.0000125 ∧
    -0.5 ≤ (1-5*g)/8 ∧ (1-5*g)/8 ≤ -0.499984375 ∧
    (3+6*((1-5*g)/8)) ≤ 0.00009375 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem one_sector (g : ℝ) (h : (1+g)*(1-g) = 0)
    (hl : 0.000021 - 2*0.000023 ≤ g-1) : g = 1 := by
  rcases mul_eq_zero.mp h with a|a <;> linarith

/-- Coefficient of the metric times the trace after trace reversal. -/
theorem trace_reversal (g s u : ℝ) :
    -g*s*u - (1-3*g)*s*u/2 = (g-1)*s*u/2 := by ring

theorem vacuum_response (g f : ℝ) (h : g = 1-2*f) :
    (1+g)/2 = 1-f := by linarith

/-- The exchange numerators differ by a multiple of the inverse wave
    propagator, hence by a contact contribution after propagation. -/
theorem contact (k w p : ℝ) :
    (w^2-p^2)^2 - (k^2-p^2)^2 =
      (w^2-k^2)*(w^2+k^2-2*p^2) := by ring

theorem axial_static (x y z : ℝ) :
    (x^2+y^2+z^2-x^2)^2 = (y^2+z^2)^2 := by ring

theorem delayed_integral (L r : ℝ) (hr : r ≠ 0) :
    (L-r)/r = L/r-1 := by rw [sub_div, div_self hr]

theorem early_contrast (g d w : ℝ) (hg : 3394 ≤ g)
    (hw : w ≤ 0.00001) (hd : 2*g*((0.30:ℝ)^4/24)-2*w ≤ d) :
    2.29 < d := by linarith

theorem late_contrast (g d w : ℝ) (hg : 14.817 < g)
    (hw : w ≤ 0.00001) (hd : g-2*w ≤ d) :
    14.8 < d := by linarith

theorem rail_error (x c p h : ℝ) (hx : x ≤ 0.005*h)
    (hc : c ≤ 160*h) (hp : p ≤ x+6*101*h/800)
    (hh : 0 ≤ h) : p ≤ h ∧ c ≤ 200*h := by
  constructor <;> linarith

theorem spin_fourth (n : ℕ) :
    (n:ℤ) + 3*n*((n:ℤ)-1) = 3*(n:ℤ)^2-2*n := by ring

theorem mixed_null (g x y z : ℝ) :
    response g x y z 1 1 0 = (1-g)*(x+y) := by
  unfold response
  ring

theorem mixture_bound (g d : ℝ) (lo : 0.999975 ≤ g) (hi : g ≤ 1)
    (hd : d = (1-g)/2) :
    0 ≤ d ∧ 1-d ≥ 0.9999875 := by constructor <;> linarith

/-- Polynomials represented by their nested real evaluation. -/
def PolyLaw : ℕ → (ℝ → ℝ) → Prop
  | 0, f => ∃ c, ∀ x, f x = c
  | n+1, f => ∃ c g, PolyLaw n g ∧ ∀ x, f x = c+x*g x

theorem bounded_polynomial {n : ℕ} {f : ℝ → ℝ}
    (hf : PolyLaw n f) (b t : ℝ) (hb : ∀ x ≥ t, |f x| ≤ b) :
    ∃ c, ∀ x, f x = c := by
  induction n generalizing f b t with
  | zero => exact hf
  | succ n ih =>
    obtain ⟨c,g,hg,h⟩ := hf
    have ht (x : ℝ) (hx : max t 1 ≤ x) : |x| * |g x| ≤ b+|c| := by
      rw [← abs_mul, show x*g x = f x-c by rw [h]; ring]
      exact (abs_sub _ _).trans (add_le_add_left (hb x (le_trans (le_max_left _ _) hx)) _)
    have small (x : ℝ) (hx : max t 1 ≤ x) : |g x| ≤ b+|c| := by
      have hh : 1 ≤ |x| := le_trans (le_trans (le_max_right _ _) hx) (le_abs_self x)
      nlinarith [ht x hx, mul_le_mul_of_nonneg_right hh (abs_nonneg (g x))]
    obtain ⟨d, hd⟩ := ih hg (b+|c|) (max t 1) small
    have h0 : d = 0 := by
      by_contra bad
      let z := max (max t 1) ((b+|c|+1)/|d|)
      have high : b+|c|+1 ≤ z * |d| :=
        (div_le_iff₀ (abs_pos.mpr bad)).mp (le_max_right _ _)
      have low := ht z (le_max_left _ _)
      rw [hd] at low
      linarith [mul_le_mul_of_nonneg_right (le_abs_self z) (abs_nonneg d)]
    exact ⟨c,fun x => by rw [h,hd,h0,mul_zero,add_zero]⟩

theorem sweep_projection (u : ℝ) (hu : u^2 ≤ 1/9) :
    32/81 ≤ (1-u^2)^2/2 := by nlinarith [sq_nonneg (u^2-1/9)]

theorem sweep_constant (p : ℝ) (hp : 0 < p) (hi : p ≤ 22/7) :
    1/320000 ≤ 49/4096/(384*p^2) := by
  apply (le_div_iff₀ (by nlinarith [sq_pos_of_pos hp] : 0 < 384*p^2)).mpr
  nlinarith [mul_le_mul hi hi hp.le (by norm_num)]

theorem uniform_work {n : ℕ} {f : ℝ → ℝ}
    (hf : PolyLaw n f) (B T : ℝ) (h : ∀ s ≥ T, 0 ≤ f s ∧ f s ≤ 320000*B)
    (h0 : f 0 = 1) : ∀ x, f x = 1 := by
  have hp (s : ℝ) (hs : T ≤ s) : |f s| ≤ 320000*B := by
    rw [abs_of_nonneg (h s hs).1]
    exact (h s hs).2
  obtain ⟨c,hc⟩ := bounded_polynomial hf (320000*B) T hp
  intro x
  rw [hc, ← hc 0, h0]

end LightCone
