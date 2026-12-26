import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Cycle
noncomputable section
open Real

-- If the physical amplitude at site j is (-i)^j b_j, the Schroedinger
-- equation with real symmetric hopping becomes the skew system below.
def b0 (t : ℝ) := cos t ^ 4
def b1 (t : ℝ) := 2 * sin t * cos t ^ 3
def b2 (s t : ℝ) := s * √6 * sin t ^ 2 * cos t ^ 2
def b3 (s t : ℝ) := 2 * s * sin t ^ 3 * cos t
def b4 (s t : ℝ) := s * sin t ^ 4

def Solves (s : ℝ) (u v w x y : ℝ → ℝ) : Prop := ∀ t : ℝ,
  HasDerivAt u (-2 * v t) t ∧
  HasDerivAt v (2 * u t - s * √6 * w t) t ∧
  HasDerivAt w (s * √6 * v t - √6 * x t) t ∧
  HasDerivAt x (√6 * w t - 2 * y t) t ∧
  HasDerivAt y (2 * x t) t

variable {s : ℝ}

theorem site0 (t : ℝ) : HasDerivAt b0 (-2 * b1 t) t := by
  unfold b0 b1
  convert (hasDerivAt_cos t).pow 4 using 1
  norm_num
  ring

theorem site1 (hs : s ^ 2 = 1) (t : ℝ) :
    HasDerivAt b1 (2 * b0 t - s * √6 * b2 s t) t := by
  unfold b0 b1 b2
  convert ((hasDerivAt_sin t).const_mul 2).mul ((hasDerivAt_cos t).pow 3) using 1
  norm_num
  have hr : (√6 : ℝ) ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  linear_combination - (√6)^2 * (sin t)^2 * (cos t)^2 * hs -
    (sin t)^2 * (cos t)^2 * hr

theorem site2 (s t : ℝ) :
    HasDerivAt (b2 s) (s * √6 * b1 t - √6 * b3 s t) t := by
  unfold b1 b2 b3
  convert (((hasDerivAt_sin t).pow 2).const_mul (s * √6)).mul
    ((hasDerivAt_cos t).pow 2) using 1
  norm_num
  ring

theorem site3 (s t : ℝ) :
    HasDerivAt (b3 s) (√6 * b2 s t - 2 * b4 s t) t := by
  unfold b2 b3 b4
  convert (((hasDerivAt_sin t).pow 3).const_mul (2 * s)).mul (hasDerivAt_cos t) using 1
  norm_num
  have hr : (√6 : ℝ) ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  linear_combination s * (sin t)^2 * (cos t)^2 * hr

theorem site4 (s t : ℝ) : HasDerivAt (b4 s) (2 * b3 s t) t := by
  unfold b3 b4
  convert ((hasDerivAt_sin t).pow 4).const_mul s using 1
  norm_num
  ring

theorem evolution (hs : s ^ 2 = 1) : Solves s b0 b1 (b2 s) (b3 s) (b4 s) :=
  fun t => ⟨site0 t, site1 hs t, site2 s t, site3 s t, site4 s t⟩

theorem initial (s : ℝ) :
    b0 0 = 1 ∧ b1 0 = 0 ∧ b2 s 0 = 0 ∧ b3 s 0 = 0 ∧ b4 s 0 = 0 := by
  simp [b0, b1, b2, b3, b4]

theorem arrival (s : ℝ) :
    b0 (π / 2) = 0 ∧ b1 (π / 2) = 0 ∧ b2 s (π / 2) = 0 ∧
      b3 s (π / 2) = 0 ∧ b4 s (π / 2) = s := by
  simp [b0, b1, b2, b3, b4]

variable {u v w x y : ℝ → ℝ}

/-- Exact conservation for every solution and any real link parameter. -/
theorem conserved (h : Solves s u v w x y) (t t' : ℝ) :
    u t ^ 2 + v t ^ 2 + w t ^ 2 + x t ^ 2 + y t ^ 2 =
      u t' ^ 2 + v t' ^ 2 + w t' ^ 2 + x t' ^ 2 + y t' ^ 2 := by
  let f (r : ℝ) := u r ^ 2 + v r ^ 2 + w r ^ 2 + x r ^ 2 + y r ^ 2
  have hf : ∀ r, HasDerivAt f 0 r := by
    intro r
    obtain ⟨a, b, c, d, e⟩ := h r
    convert ((((a.pow 2).add (b.pow 2)).add (c.pow 2)).add (d.pow 2)).add (e.pow 2) using 1
    norm_num
    ring
  exact is_const_of_deriv_eq_zero (fun r => (hf r).differentiableAt)
    (fun r => (hf r).deriv) t t'

theorem normalized (hs : s ^ 2 = 1) (t : ℝ) :
    b0 t ^ 2 + b1 t ^ 2 + b2 s t ^ 2 + b3 s t ^ 2 + b4 s t ^ 2 = 1 := by
  rw [conserved (evolution hs) t 0]
  obtain ⟨h0, h1, h2, h3, h4⟩ := initial s
  norm_num [h0, h1, h2, h3, h4]

theorem difference {u' v' w' x' y' : ℝ → ℝ}
    (h : Solves s u v w x y) (h' : Solves s u' v' w' x' y') :
    Solves s (u - u') (v - v') (w - w') (x - x') (y - y') := by
  intro t
  obtain ⟨a, b, c, d, e⟩ := h t
  obtain ⟨a', b', c', d', e'⟩ := h' t
  simp only [Pi.sub_apply]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · convert a.sub a' using 1; ring
  · convert b.sub b' using 1; ring
  · convert c.sub c' using 1; ring
  · convert d.sub d' using 1; ring
  · convert e.sub e' using 1; ring

theorem unique_solution (hs : s ^ 2 = 1) (h : Solves s u v w x y)
    (hu : u 0 = 1) (hv : v 0 = 0) (hw : w 0 = 0) (hx : x 0 = 0) (hy : y 0 = 0) (t : ℝ) :
    u t = b0 t ∧ v t = b1 t ∧ w t = b2 s t ∧ x t = b3 s t ∧ y t = b4 s t := by
  have hd := conserved (difference h (evolution hs)) t 0
  obtain ⟨h0, h1, h2, h3, h4⟩ := initial s
  norm_num [hu, hv, hw, hx, hy, h0, h1, h2, h3, h4] at hd
  have a := sq_nonneg (u t - b0 t)
  have b := sq_nonneg (v t - b1 t)
  have c := sq_nonneg (w t - b2 s t)
  have d := sq_nonneg (x t - b3 s t)
  have e := sq_nonneg (y t - b4 s t)
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> apply sub_eq_zero.mp <;> apply sq_eq_zero_iff.mp <;> linarith

-- Restore the complex amplitudes and check all five hopping equations directly.
open Complex (I)

def a0 (t : ℝ) : ℂ := b0 t
def a1 (t : ℝ) : ℂ := -I * b1 t
def a2 (s t : ℝ) : ℂ := -1 * (b2 s t : ℂ)
def a3 (s t : ℝ) : ℂ := I * b3 s t
def a4 (s t : ℝ) : ℂ := b4 s t

theorem schrodinger (hs : s ^ 2 = 1) (t : ℝ) :
    HasDerivAt a0 (-I * (2 * a1 t)) t ∧
    HasDerivAt a1 (-I * (2 * a0 t + (s : ℂ) * (√6 : ℝ) * a2 s t)) t ∧
    HasDerivAt (a2 s) (-I * ((s : ℂ) * (√6 : ℝ) * a1 t + (√6 : ℝ) * a3 s t)) t ∧
    HasDerivAt (a3 s) (-I * ((√6 : ℝ) * a2 s t + 2 * a4 s t)) t ∧
    HasDerivAt (a4 s) (-I * (2 * a3 s t)) t := by
  obtain ⟨a, b, c, d, e⟩ := evolution hs t
  unfold a0 a1 a2 a3 a4
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · convert a.ofReal_comp using 1
    push_cast
    linear_combination 2 * (b1 t : ℂ) * Complex.I_sq
  · convert b.ofReal_comp.const_mul (-I) using 1
    push_cast
    ring
  · convert c.ofReal_comp.const_mul (-1 : ℂ) using 1
    push_cast
    linear_combination ((s : ℂ) * (√6 : ℝ) * b1 t - (√6 : ℝ) * (b3 s t : ℂ)) * Complex.I_sq
  · convert d.ofReal_comp.const_mul I using 1
    push_cast
    ring
  · convert e.ofReal_comp using 1
    push_cast
    linear_combination -2 * (b3 s t : ℂ) * Complex.I_sq

theorem complex_initial (s : ℝ) :
    a0 0 = 1 ∧ a1 0 = 0 ∧ a2 s 0 = 0 ∧ a3 s 0 = 0 ∧ a4 s 0 = 0 := by
  obtain ⟨h0, h1, h2, h3, h4⟩ := initial s
  simp [a0, a1, a2, a3, a4, h0, h1, h2, h3, h4]

theorem complex_arrival (s : ℝ) :
    a0 (π / 2) = 0 ∧ a1 (π / 2) = 0 ∧ a2 s (π / 2) = 0 ∧
      a3 s (π / 2) = 0 ∧ a4 s (π / 2) = s := by
  obtain ⟨h0, h1, h2, h3, h4⟩ := arrival s
  simp [a0, a1, a2, a3, a4, h0, h1, h2, h3, h4]

theorem complex_normalized (hs : s ^ 2 = 1) (t : ℝ) :
    ‖a0 t‖ ^ 2 + ‖a1 t‖ ^ 2 + ‖a2 s t‖ ^ 2 + ‖a3 s t‖ ^ 2 + ‖a4 s t‖ ^ 2 = 1 := by
  simpa [a0, a1, a2, a3, a4, norm_mul, Complex.norm_real, Real.norm_eq_abs, sq_abs] using
    normalized hs t

-- Balanced interference against a coherent reference on site 4. This is
-- a specified readout, not the bare last-site population, which loses s.
def p (s t : ℝ) := (1 + s * sin t ^ 4) / 2

theorem balanced_readout (hs : s ^ 2 = 1) (t : ℝ) :
    (‖a0 t‖ ^ 2 + ‖a1 t‖ ^ 2 + ‖a2 s t‖ ^ 2 + ‖a3 s t‖ ^ 2 + ‖a4 s t + 1‖ ^ 2) / 4 =
      p s t := by
  have hn := complex_normalized hs t
  have last : ‖a4 s t‖ ^ 2 = (s * sin t ^ 4) ^ 2 := by
    rw [a4, b4, Complex.norm_real, Real.norm_eq_abs, sq_abs]
  have plus : ‖a4 s t + 1‖ ^ 2 = (s * sin t ^ 4 + 1) ^ 2 := by
    rw [a4, b4, ← Complex.ofReal_one, ← Complex.ofReal_add, Complex.norm_real,
      Real.norm_eq_abs, sq_abs]
  rw [last] at hn
  rw [plus, p]
  linear_combination hn / 4

theorem bare_population (hs : s ^ 2 = 1) (t : ℝ) : ‖a4 s t‖ ^ 2 = sin t ^ 8 := by
  rw [a4, b4, Complex.norm_real, Real.norm_eq_abs, sq_abs, mul_pow, hs]
  ring

theorem parity_range (hs : s ^ 2 = 1) (t : ℝ) : 0 ≤ p s t ∧ p s t ≤ 1 := by
  have hs' : |s| = 1 := by
    apply (sq_eq_sq₀ (abs_nonneg _) zero_le_one).mp
    rw [sq_abs, hs, one_pow]
  have bound : |s * sin t ^ 4| ≤ 1 := by
    rw [abs_mul, hs', one_mul, abs_pow]
    exact pow_le_one₀ (abs_nonneg _) (abs_sin_le_one _)
  obtain ⟨lo, hi⟩ := abs_le.mp bound
  unfold p
  constructor <;> linarith

theorem parity_exact (s : ℝ) : p s (π / 2) = (1 + s) / 2 := by
  simp [p]

theorem parity_binary : p 1 (π / 2) = 1 ∧ p (-1) (π / 2) = 0 := by
  norm_num [parity_exact]

theorem jitter_identity (hs : s ^ 2 = 1) (δ : ℝ) :
    |p s (π / 2 + δ) - p s (π / 2)| = (sin δ) ^ 2 * (1 + (cos δ)^2) / 2 := by
  have hs' : |s| = 1 := by
    apply (sq_eq_sq₀ (abs_nonneg _) zero_le_one).mp
    rw [sq_abs, hs, one_pow]
  have id : p s (π / 2 + δ) - p s (π / 2) =
      -s * (sin δ ^ 2 * (1 + cos δ ^ 2) / 2) := by
    rw [parity_exact, p, add_comm (π / 2), sin_add_pi_div_two]
    linear_combination s * (1 + cos δ ^ 2) * (sin_sq_add_cos_sq δ) / 2
  rw [id, abs_mul, abs_neg, hs', one_mul, abs_of_nonneg (by positivity)]

theorem jitter (hs : s ^ 2 = 1) (δ : ℝ) :
    |p s (π / 2 + δ) - p s (π / 2)| ≤ δ ^ 2 := by
  rw [jitter_identity hs]
  have hδ : sin δ ^ 2 ≤ δ ^ 2 := by
    rw [← sq_abs (sin δ), ← sq_abs δ]
    exact pow_le_pow_left₀ (abs_nonneg _) abs_sin_le_abs 2
  have hc : cos δ ^ 2 ≤ 1 := by linarith [sin_sq_add_cos_sq δ, sq_nonneg (sin δ)]
  nlinarith [mul_le_mul_of_nonneg_left hc (sq_nonneg (sin δ))]

end
end Cycle

#print axioms Cycle.site0
#print axioms Cycle.site1
#print axioms Cycle.site2
#print axioms Cycle.site3
#print axioms Cycle.site4
#print axioms Cycle.evolution
#print axioms Cycle.initial
#print axioms Cycle.arrival
#print axioms Cycle.conserved
#print axioms Cycle.normalized
#print axioms Cycle.difference
#print axioms Cycle.unique_solution
#print axioms Cycle.schrodinger
#print axioms Cycle.complex_initial
#print axioms Cycle.complex_arrival
#print axioms Cycle.complex_normalized
#print axioms Cycle.balanced_readout
#print axioms Cycle.bare_population
#print axioms Cycle.parity_range
#print axioms Cycle.parity_exact
#print axioms Cycle.parity_binary
#print axioms Cycle.jitter_identity
#print axioms Cycle.jitter
