import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace Residual312
noncomputable section

/- Coefficients are cast from the reals to keep the real part explicit.
The variable p denotes the momentum amplitude π. -/
def third (z : ℂ) : ℂ := ((1/3 : ℝ) : ℂ) * z
def remainder (σ d : ℂ) : ℂ := σ + ((3/2 : ℝ) : ℂ) * d
def drift (E k : ℝ) (J p : ℂ) : ℂ := ((E/k : ℝ) : ℂ) * (J - p)
def residual (E k : ℝ) (J p T σ : ℂ) : ℂ := T - third σ + drift E k J p

/-- The two conservation equations identify the row before squaring. -/
theorem row_substitution (E k : ℝ) (ρ J p T σ : ℂ) (hk : 0 < k)
    (hρ : (E : ℂ) * ρ = (k : ℂ) * J) (hp : (E : ℂ) * p = (k : ℂ) * T) :
    ((E/k : ℝ) : ℂ)^2 * ρ = residual E k J p T σ + third σ := by
  have scale (x y : ℂ) (h : (E : ℂ)*x = (k : ℂ)*y) :
      ((E/k : ℝ) : ℂ)*x = y := by
    rw [Complex.ofReal_div, div_mul_eq_mul_div, div_eq_iff (Complex.ofReal_ne_zero.mpr hk.ne'),
      h, mul_comm]
  unfold residual drift
  rw [sq, mul_assoc, scale ρ J hρ, mul_sub, scale p T hp]
  ring

/-- The omitted term q need only cancel linearly after summation. -/
theorem complete_square (σ d q : ℂ) :
    -2 * (((d + q + third σ) * conj σ).re) =
      (3/2 : ℝ)*‖d‖^2 - (2/3 : ℝ)*‖remainder σ d‖^2 - 2*(q * conj σ).re := by
  simp only [third, remainder, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
    Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.conj_re,
    Complex.conj_im, Complex.ofReal_re, Complex.ofReal_im]
  ring

theorem row_cost (E k : ℝ) (ρ J p T σ d q : ℂ) (hE : 0 < E) (hk : 0 < k)
    (hρ : (E : ℂ) * ρ = (k : ℂ) * J) (hp : (E : ℂ) * p = (k : ℂ) * T)
    (hd : residual E k J p T σ = d + q) :
    -2 * ((ρ * conj σ).re / (k^2*E)) =
      (3/2 : ℝ)*(‖d‖^2/E^3) - (2/3 : ℝ)*(‖remainder σ d‖^2/E^3) -
      2*((q * conj σ).re/E^3) := by
  have h := row_substitution E k ρ J p T σ hk hρ hp
  rw [hd] at h
  have g := complete_square σ d q
  rw [← h, mul_assoc, ← Complex.ofReal_pow, Complex.mul_re, Complex.ofReal_re,
    Complex.ofReal_im, zero_mul, sub_zero] at g
  calc
    _ = (-2 * ((E/k)^2 * (ρ * conj σ).re)) / E^3 := by field_simp
    _ = _ := by rw [g]; ring

section Rows
variable {ι : Type*} (I : Finset ι) (E : ι → ℝ) (k : ℝ)
variable (ρ J p T σ d q : ι → ℂ)

def mixed : ℝ := -2 * ∑ i ∈ I, (ρ i * conj (σ i)).re / (k^2 * E i)
def mass (v : ι → ℂ) : ℝ := ∑ i ∈ I, ‖v i‖^2 / (E i)^3
def loss : ℝ := mass I E (fun i => remainder (σ i) (d i))

/-- A matched residual may drop any component whose weighted real pairing
with the trace sums to zero. No pairing is required between distinct energies. -/
theorem split_square (hE : ∀ i ∈ I, 0 < E i) (hk : 0 < k)
    (hρ : ∀ i ∈ I, (E i : ℂ) * ρ i = (k : ℂ) * J i)
    (hp : ∀ i ∈ I, (E i : ℂ) * p i = (k : ℂ) * T i)
    (hd : ∀ i ∈ I, residual (E i) k (J i) (p i) (T i) (σ i) = d i + q i)
    (hq : (∑ i ∈ I, (q i * conj (σ i)).re / (E i)^3) = 0) :
    mixed I E k ρ σ = (3/2 : ℝ) * mass I E d - (2/3 : ℝ) * loss I E σ d := by
  unfold mixed loss mass
  rw [← sub_zero ((3/2 : ℝ) * _ - (2/3 : ℝ) * _)]
  conv_rhs => rhs; rw [← mul_zero (2 : ℝ), ← hq]
  simp only [mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun i hi => row_cost (E i) k (ρ i) (J i) (p i) (T i)
    (σ i) (d i) (q i) (hE i hi) hk (hρ i hi) (hp i hi) (hd i hi)

theorem exact_cost (hE : ∀ i ∈ I, 0 < E i) (hk : 0 < k)
    (hρ : ∀ i ∈ I, (E i : ℂ) * ρ i = (k : ℂ) * J i)
    (hp : ∀ i ∈ I, (E i : ℂ) * p i = (k : ℂ) * T i) :
    let v := fun i => residual (E i) k (J i) (p i) (T i) (σ i)
    mixed I E k ρ σ = (3/2 : ℝ) * mass I E v - (2/3 : ℝ) * loss I E σ v := by
  exact split_square I E k ρ J p T σ _ (fun _ => 0) hE hk hρ hp
    (fun _ _ => (add_zero _).symm) (by simp)

theorem matched_cost (hE : ∀ i ∈ I, 0 < E i) (hk : 0 < k)
    (hρ : ∀ i ∈ I, (E i : ℂ) * ρ i = (k : ℂ) * J i)
    (hp : ∀ i ∈ I, (E i : ℂ) * p i = (k : ℂ) * T i)
    (match_sum : (∑ i ∈ I, ((T i - third (σ i)) * conj (σ i)).re / (E i)^3) = 0) :
    let v := fun i => drift (E i) k (J i) (p i)
    mixed I E k ρ σ = (3/2 : ℝ) * mass I E v - (2/3 : ℝ) * loss I E σ v := by
  exact split_square I E k ρ J p T σ _ (fun i => T i - third (σ i)) hE hk hρ hp
    (fun _ _ => add_comm _ _) match_sum

/-- Applies to either residual identity. Equality requires zero remainder
in each measured row, irrespective of the splitting used. -/
theorem sharp (hE : ∀ i ∈ I, 0 < E i)
    (h : mixed I E k ρ σ = (3/2 : ℝ) * mass I E d - (2/3 : ℝ) * loss I E σ d) :
    mixed I E k ρ σ ≤ (3/2 : ℝ) * mass I E d ∧
    (mixed I E k ρ σ = (3/2 : ℝ) * mass I E d ↔
      ∀ i ∈ I, remainder (σ i) (d i) = 0) := by
  have nz : ∀ i ∈ I, 0 ≤ ‖remainder (σ i) (d i)‖^2 / (E i)^3 :=
    fun i hi => div_nonneg (sq_nonneg _) (pow_pos (hE i hi) 3).le
  have pos : 0 ≤ loss I E σ d := sum_nonneg nz
  refine ⟨by linarith only [h, pos], ?_⟩
  have he : mixed I E k ρ σ = (3/2 : ℝ) * mass I E d ↔ loss I E σ d = 0 := by
    constructor <;> intro h' <;> linarith only [h, h']
  rw [he]
  unfold loss mass
  rw [sum_eq_zero_iff_of_nonneg nz]
  exact forall_congr' fun i => forall_congr' fun hi => by
    simp [div_eq_zero_iff, (hE i hi).ne']

theorem upper_bound (hE : ∀ i ∈ I, 0 < E i) (hk : 0 < k)
    (hρ : ∀ i ∈ I, (E i : ℂ) * ρ i = (k : ℂ) * J i)
    (hp : ∀ i ∈ I, (E i : ℂ) * p i = (k : ℂ) * T i) :
    mixed I E k ρ σ ≤ (3/2 : ℝ) * mass I E
      (fun i => residual (E i) k (J i) (p i) (T i) (σ i)) :=
  (sharp I E k ρ σ _ hE (exact_cost I E k ρ J p T σ hE hk hρ hp)).1

theorem matched_bound (hE : ∀ i ∈ I, 0 < E i) (hk : 0 < k)
    (hρ : ∀ i ∈ I, (E i : ℂ) * ρ i = (k : ℂ) * J i)
    (hp : ∀ i ∈ I, (E i : ℂ) * p i = (k : ℂ) * T i)
    (match_sum : (∑ i ∈ I, ((T i - third (σ i)) * conj (σ i)).re / (E i)^3) = 0) :
    mixed I E k ρ σ ≤ (3/2 : ℝ) * mass I E (fun i => drift (E i) k (J i) (p i)) :=
  (sharp I E k ρ σ _ hE (matched_cost I E k ρ J p T σ hE hk hρ hp match_sum)).1

end Rows

/-- A nonzero row attains both bounds. With E = k = 1, choose ρ = J = -1,
p = T = 1 and σ = 3. This is an algebraic example, with no spectral model. -/
theorem attained :
    ((1 : ℂ) - third 3 = 0) ∧
    mixed ({0} : Finset ℕ) (fun _ => 1) 1 (fun _ => -1) (fun _ => 3) = 6 ∧
    mass ({0} : Finset ℕ) (fun _ => 1) (fun _ => drift 1 1 (-1) 1) = 4 := by
  norm_num [third, mixed, mass, drift, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
    Complex.mul_re, Complex.mul_im]

#print axioms row_substitution
#print axioms complete_square
#print axioms row_cost
#print axioms split_square
#print axioms exact_cost
#print axioms matched_cost
#print axioms sharp
#print axioms upper_bound
#print axioms matched_bound
#print axioms attained

end
end Residual312
