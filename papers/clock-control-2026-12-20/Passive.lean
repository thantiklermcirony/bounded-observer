import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Finite passive spectral bound. The response and time unit conventions
   are those of Passive.md. -/
namespace Passive
open Real Finset

noncomputable def weight (n : ℕ) (x : ℝ) :=
  2 * (∑ j ∈ range n, sin ((j : ℝ)*x)) + sin ((n : ℝ)*x)

theorem step (n : ℕ) (x : ℝ) :
    weight (n+1) x = weight n x + sin ((n : ℝ)*x) + sin (((n : ℝ)+1)*x) := by
  unfold weight
  rw [sum_range_succ, Nat.cast_succ]
  ring

theorem window (n : ℕ) (x : ℝ) :
    (1-cos x)*weight n x = sin x*(1-cos ((n : ℝ)*x)) := by
  induction n with
  | zero => simp [weight]
  | succ n ih =>
    rw [step, Nat.cast_succ, add_mul, one_mul, sin_add, cos_add]
    linear_combination ih - sin ((n : ℝ)*x) * sin_sq_add_cos_sq x

theorem band (n : ℕ) {x : ℝ} (hx : 0 ≤ x) (ht : x ≤ π) :
    0 ≤ weight n x := by
  obtain rfl | h := eq_or_lt_of_le hx
  · simp [weight]
  have hp : 0 < 1-cos x := by
    have := Real.strictAntiOn_cos (show (0:ℝ) ∈ Set.Icc 0 π from ⟨le_rfl,pi_pos.le⟩)
      (show x ∈ Set.Icc 0 π from ⟨hx,ht⟩) h
    rw [cos_zero] at this
    linarith
  have hq : 0 ≤ (1-cos x)*weight n x := by
    rw [window]
    exact mul_nonneg (sin_nonneg_of_nonneg_of_le_pi hx ht)
      (sub_nonneg.mpr (cos_le_one _))
  exact nonneg_of_mul_nonneg_right hq hp

theorem lower (n : ℕ) (x : ℝ) :
    -(2*(n : ℝ)+1) ≤ weight (n+1) x := by
  induction n with
  | zero => simpa [weight] using neg_one_le_sin x
  | succ n ih =>
    rw [step (n+1), Nat.cast_succ]
    linarith [neg_one_le_sin (((n:ℝ)+1)*x), neg_one_le_sin (((n:ℝ)+1+1)*x)]

theorem cost (n : ℕ) {x : ℝ} (hx : 0 ≤ x) :
    0 ≤ π*weight (n+1) x + (2*(n : ℝ)+1)*x := by
  have hn : 0 ≤ 2*(n : ℝ)+1 := by linarith [Nat.cast_nonneg (α:=ℝ) n]
  by_cases h : x ≤ π
  · exact add_nonneg (mul_nonneg pi_pos.le (band (n+1) hx h)) (mul_nonneg hn hx)
  · linarith [mul_le_mul_of_nonneg_left (lower n x) pi_pos.le,
      mul_le_mul_of_nonneg_left (le_of_not_ge h) hn]

theorem ramp (n : ℕ) :
    2*(∑ j ∈ range n, (j : ℝ)) + (n : ℝ) = (n : ℝ)^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,Nat.cast_succ]
    linarith

theorem trace_sum (a b c ab bc ca : ℝ) :
    ((a+b+ab)-a)+((b+c+bc)-b)+((c+a+ca)-c) = a+b+c+ab+bc+ca := by ring

theorem trace_sign (n β : ℝ) (hn : 0 < n) :
    0 ≤ 3*((2-4*β)*n/4 - (1-β)*n/4) ↔ β ≤ 1/3 := by
  constructor
  · intro h
    by_contra! hh
    nlinarith
  · intro h
    nlinarith


theorem summed_cost {ι : Type*} (s : Finset ι) (n : ℕ)
    (a x : ι → ℝ) (ha : ∀ i ∈ s, 0 ≤ a i) (hx : ∀ i ∈ s, 0 ≤ x i) :
    0 ≤ π * (∑ i ∈ s, a i * weight (n+1) (x i)) +
      (2*(n : ℝ)+1) * (∑ i ∈ s, a i * x i) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_nonneg ?_
  intro i hi
  have h := mul_nonneg (ha i hi) (cost n (hx i hi))
  linarith

theorem spectral_floor (n : ℕ) (r m err : ℝ)
    (hcost : 0 ≤ π*r + (2*(n:ℝ)+1)*m)
    (hfit : r ≤ -3*((n:ℝ)+1)^2/8 + err) :
    π*(3*((n:ℝ)+1)^2/8 - err) ≤ (2*(n:ℝ)+1)*m := by
  linarith [mul_le_mul_of_nonneg_left hfit pi_pos.le]

theorem variance_budget (u v t k : ℝ)
    (ht : 0 ≤ t) (h : k^2 ≤ 4*t*(v-u)) (htv : t ≤ v)
    (hu : u ≤ v) : k ≤ 2*v-u := by
  have h1 := mul_le_mul_of_nonneg_right htv (sub_nonneg.mpr hu)
  by_contra! hn
  have h2 : 0 < (k-(2*v-u))*(k+(2*v-u)) :=
    mul_pos (by linarith) (by linarith)
  nlinarith [sq_nonneg u]

theorem filter_square (t q : ℝ)
    (ht : -1 ≤ t) (h : q^2 ≤ (1-2*t)*(1+t)^2) : q^2 ≤ 1 := by
  nlinarith [mul_nonneg (sq_nonneg t) (show 0 ≤ 3+2*t by linarith)]

theorem certificate (c s x y h : ℝ) (hc : c^2 + s^2 = 1)
    (hx : x^2 + y^2 = 1) :
    1 - ((1+c*x)*h+s*y)/2 =
    (1+c*x)*(1-h)/2 + ((c-x)^2+(s-y)^2)/4 := by
  linear_combination -hc/4 -hx/4

theorem trace_witness (x a z t : ℝ)
    (hx : 0 < x) (h : x^2 ≤ 4*a^2*z^2*t^2) : a*z*t ≠ 0 := by
  intro hz
  have h0 : a^2*z^2*t^2 = 0 := by rw [← mul_pow, ← mul_pow, hz]; norm_num
  nlinarith

end Passive
