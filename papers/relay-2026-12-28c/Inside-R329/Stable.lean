import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Stable329
noncomputable section
open Finset

theorem near_wrap (u r : ℝ) (hr : r ≤ Real.pi) (hu : 0 ≤ u) :
    (u+r)^2 ≤ (u-r)^2 + ((Real.pi+u)^2-(Real.pi-u)^2) := by
  nlinarith [mul_le_mul_of_nonneg_left hr hu]

theorem far_wrap (u r : ℝ) (hr : 0 ≤ r) (hu : 2*r ≤ u) :
    (u+r)^2 ≤ (9/4:ℝ)*((Real.pi+u)^2-Real.pi^2) := by
  have h : 0 ≤ u := by linarith
  nlinarith [mul_nonneg Real.pi_pos.le h]

theorem local_gap (p t gap d : ℝ) (hp : 0 < p)
    (ht : 2*t/p^3 ≤ gap) (hd : d^2 ≤ Real.pi^2*t/(2*p^2)) :
    d^2 ≤ (Real.pi^2*p/4)*gap := by
  apply hd.trans
  have a := mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ Real.pi^2*p/4)
  convert a using 1
  field_simp
  ring

theorem combined (x y d gap a : ℝ) (ha : 1 ≤ a) (hy : 0 ≤ y)
    (hx : x ≤ a*gap) (h : d^2 ≤ x + y) :
    d^2 ≤ a*(gap+y) := by nlinarith

theorem integral_lower (p z x y : ℝ) (hp : 0 < p) (hz : 0 ≤ z)
    (h : x ≤ p*y) :
    4*z*x/p^3 ≤ 4*z*y/p^2 := by
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left h hz]

theorem variance_control {ι : Type} [Fintype ι]
    (q z a d : ι → ℝ) (k g : ℝ) (hq : ∀ i, 0 ≤ q i) (hk : 0 ≤ k)
    (hd : ∀ i, (d i)^2 ≤ k*((z i)^2-a i))
    (hg : ∑ i, q i*((z i)^2-a i) ≤ g) :
    ∑ i, q i*(d i)^2 ≤ k*g := by
  apply le_trans _ (mul_le_mul_of_nonneg_left hg hk)
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (hd i) (hq i)

theorem at_limit {ι : Type} [Fintype ι] (q d : ι → ℝ)
    (hq : ∀ i, 0 < q i) (h : ∑ i, q i*(d i)^2 ≤ 0) :
    ∀ i, d i=0 := by
  have pos (i : ι) (_ : i ∈ (univ : Finset ι)) : 0 ≤ q i*(d i)^2 :=
    mul_nonneg (hq i).le (sq_nonneg _)
  have hz := le_antisymm h (sum_nonneg pos)
  intro i
  have hi := (sum_eq_zero_iff_of_nonneg pos).mp hz i (mem_univ i)
  have := (mul_eq_zero.mp hi).resolve_left (hq i).ne'
  nlinarith

theorem probability_allowance (a b e : ℝ) (ha : 0 ≤ a)
    (h : |a-b| ≤ e) :
    (max 0 (b-e))^2 ≤ a^2 ∧ a^2 ≤ (b+e)^2 := by
  obtain ⟨h1,h2⟩ := abs_le.mp h
  constructor
  · apply pow_le_pow_left₀ (le_max_left _ _) (max_le ha (by linarith))
  · exact pow_le_pow_left₀ ha (by linarith) 2

theorem sharp_coefficients (a b y : ℝ) :
    let z := 1-4*y+2*y^2
    let A := a*(z-1) + 2*b*(z^2-1)
    let d := 8+4*(a+4*b)
    let m := 4/3-2*(a+4*b)-32*b+4*d
    (8*y + (4/3:ℝ)*y^2 - A) - y*(1-2*y)^2*(d+m*y) =
       y^3*(32*b-4*d+4*m+(-8*b-4*m)*y) := by
  dsimp
  ring

theorem sharp_residual (y b m gap r : ℝ)
    (hb : 0 < b) (hm : 0 ≤ m+4*b/9)
    (hg : y*(1-2*y)^2*(b+m*y) ≤ gap)
    (hr : r = (2/9:ℝ)*y*(1-2*y)^2*(9-4*y)) :
    r ≤ 2/b*gap := by
  have aux := mul_nonneg (by positivity : 0 ≤ y^2 * (1-2*y)^2) hm
  rw [div_mul_eq_mul_div, le_div_iff₀ hb, hr]
  linarith

theorem half_residual_polynomial (x : ℝ) :
    1 + (2/3:ℝ)^2 + (2/3:ℝ)^2 + (1/3:ℝ)^2
    - (8/3:ℝ)*x + (2/3:ℝ)*(4*x^3-3*x)
    + (4/9:ℝ)*(2*x^2-1) - (4/9:ℝ)*(8*x^4-8*x^2+1) =
    (2/9:ℝ)*(1-x)*(2*x-1)^2*(5+4*x) := by ring

theorem half_contacts (x : ℝ) :
    let u := 2*x^2-1
    let v := 2*u^2-1
    let D := (1-x)*(2*x-1)^2
    (2/3+7*u/18-v/18-x = D*(2+x)/9) ∧
    (4*x^3-3*x-(-1/3+8*u/9+4*v/9) = D*(7+8*x)/9) := by
  dsimp
  constructor <;> ring

theorem dual_angle (x b m g : ℝ)
    (hb : 0 < b) (hm : 0 ≤ b+3*m)
    (hg : (1-x)*(2*x-1)^2*(b+m*(1-x)) ≤ g) :
    (1-x)*(2*x-1)^2*(2+x)/9 ≤ g/(3*b) ∧
    (1-x)*(2*x-1)^2*(7+8*x)/9 ≤ 5*g/(3*b) := by
  have h := mul_nonneg (sq_nonneg ((1-x)*(2*x-1))) hm
  have h' := mul_nonneg (sq_nonneg ((1-x)*(2*x-1))) hb.le
  constructor
  · rw [le_div_iff₀ (by positivity : 0 < 3*b)]
    linarith
  · rw [le_div_iff₀ (by positivity : 0 < 3*b)]
    linarith

end

#print axioms near_wrap
#print axioms far_wrap
#print axioms local_gap
#print axioms combined
#print axioms integral_lower
#print axioms variance_control
#print axioms at_limit
#print axioms probability_allowance
#print axioms sharp_coefficients
#print axioms sharp_residual
#print axioms half_residual_polynomial
#print axioms half_contacts
#print axioms dual_angle

end Stable329
