import Mathlib.Basic.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R346. Recovery of an oscillation amplitude from three exact rates.

The input model uses the same characteristic value 1-a+i*b at each
independent wait. The rate after n waits uses its nth power. There are
no intermediate observations. The stochastic model and the use of
exact expectation values are hypotheses. The algebra does not require
a known wait distribution or a choice of sign for b.
-/

namespace Wait346

noncomputable section

def rate (K a b : ℝ) (n : ℕ) : ℝ :=
  K/2 * (1 - ((⟨1-a, b⟩ : ℂ)^n).re)

def Fits (K a b r₁ r₂ r₃ : ℝ) : Prop :=
  r₁ = rate K a b 1 ∧ r₂ = rate K a b 2 ∧ r₃ = rate K a b 3

def R (r₁ r₂ : ℝ) : ℝ := (2*r₁-r₂)/r₁

def V (r₁ r₂ r₃ : ℝ) : ℝ := (3*r₁-3*r₂+r₃)/r₁

def recover (r₁ r₂ r₃ : ℝ) : ℝ :=
  (3*R r₁ r₂ + Real.sqrt (9*(R r₁ r₂)^2 - 8*V r₁ r₂ r₃))/4

theorem first (K a b : ℝ) : rate K a b 1 = K*a/2 := by
  simp only [rate, pow_one]
  ring

theorem second (K a b : ℝ) : rate K a b 2 = K/2*(2*a-a^2+b^2) := by
  simp only [rate, pow_two, Complex.mul_re]
  ring

theorem third (K a b : ℝ) :
    rate K a b 3 = K/2*(3*a-3*a^2+a^3+3*b^2-3*a*b^2) := by
  simp only [rate, pow_succ, pow_zero, one_mul, Complex.mul_re, Complex.mul_im]
  ring

variable {K a b r₁ r₂ r₃ : ℝ}

theorem positive (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    0 < r₁ := by
  rw [h.1, first]
  exact div_pos (mul_pos hk ha) (by norm_num)

theorem ratio_R (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    R r₁ r₂ = a - b^2/a := by
  unfold R
  rw [div_eq_iff (positive hk ha h).ne', h.1, h.2.1, first, second]
  field_simp
  ring

theorem ratio_V (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    V r₁ r₂ r₃ = a^2 - 3*b^2 := by
  unfold V
  rw [div_eq_iff (positive hk ha h).ne', h.1, h.2.1, h.2.2, first, second, third]
  ring

theorem quadratic (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    2*a^2 - 3*R r₁ r₂*a + V r₁ r₂ r₃ = 0 := by
  rw [ratio_R hk ha h, ratio_V hk ha h]
  field_simp
  ring

/-- The admissible root is always on the increasing side, even at b=0. -/
theorem branch (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    0 < 4*a - 3*R r₁ r₂ := by
  rw [ratio_R hk ha h]
  linarith [div_nonneg (sq_nonneg b) ha.le]

theorem discriminant (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    9*(R r₁ r₂)^2 - 8*V r₁ r₂ r₃ = (4*a - 3*R r₁ r₂)^2 := by
  linarith only [quadratic hk ha h]

theorem recovered_a (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    a = recover r₁ r₂ r₃ := by
  unfold recover
  rw [discriminant hk ha h, Real.sqrt_sq (branch hk ha h).le]
  ring

theorem recovered_K (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃) :
    K = 2*r₁/recover r₁ r₂ r₃ := by
  rw [← recovered_a hk ha h, eq_div_iff ha.ne', h.1, first]
  ring

theorem unique {J u v : ℝ} (hk : 0 < K) (ha : 0 < a) (h : Fits K a b r₁ r₂ r₃)
    (hj : 0 < J) (hu : 0 < u) (g : Fits J u v r₁ r₂ r₃) :
    K = J ∧ a = u ∧ b^2 = v^2 := by
  have e := (recovered_a hk ha h).trans (recovered_a hj hu g).symm
  refine ⟨(recovered_K hk ha h).trans (recovered_K hj hu g).symm, e, ?_⟩
  have eq := (ratio_V hk ha h).symm.trans (ratio_V hj hu g)
  rw [e] at eq
  linarith

/-- The first two rates agree for characteristic values 1/4 and i/2.
Both are in the unit disk. The amplitudes and third rates differ. -/
theorem two_insufficient :
    Fits 1 (3/4) 0 (3/8) (15/32) (63/128) ∧
    Fits (3/4) 1 (1/2) (3/8) (15/32) (3/8) ∧
    (1 : ℝ) ≠ 3/4 ∧ (63/128 : ℝ) ≠ 3/8 := by
  norm_num [Fits, first, second, third]

/-- The real part of the fourth power of a-i*b satisfies a second-order
recurrence. Thus a fourth exact rate provides a consistency test. -/
theorem fourth {r₄ : ℝ} (h : Fits K a b r₁ r₂ r₃) (h₄ : r₄ = rate K a b 4) :
    4*r₁-6*r₂+4*r₃-r₄ = 2*a*(3*r₁-3*r₂+r₃) - (a^2+b^2)*(2*r₁-r₂) := by
  rw [h.1, h.2.1, h.2.2, h₄, first, second, third]
  simp only [rate, pow_succ, pow_zero, one_mul, Complex.mul_re, Complex.mul_im]
  ring

end

end Wait346

#print axioms Wait346.first
#print axioms Wait346.second
#print axioms Wait346.third
#print axioms Wait346.positive
#print axioms Wait346.ratio_R
#print axioms Wait346.ratio_V
#print axioms Wait346.quadratic
#print axioms Wait346.branch
#print axioms Wait346.discriminant
#print axioms Wait346.recovered_a
#print axioms Wait346.recovered_K
#print axioms Wait346.unique
#print axioms Wait346.two_insufficient
#print axioms Wait346.fourth
