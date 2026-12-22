import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Integer moments of three distinct sample indices and prediction by a third
finite difference. The integer statements have no modulus. The real
statements concern chosen angle representatives before reduction modulo 2π.
-/

namespace RecordOrder

/-- A linear combination of the three moment equations isolates each
integer coefficient by a product of two nonzero index gaps. -/
theorem cancellation {i j k m n p : ℤ} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
    (h₀ : m + n + p = 0)
    (h₁ : i*m + j*n + k*p = 0)
    (h₂ : i^2*m + j^2*n + k^2*p = 0) :
    m = 0 ∧ n = 0 ∧ p = 0 := by
  have hm : (i-j)*(i-k)*m = 0 := by
    linear_combination j*k*h₀ - (j+k)*h₁ + h₂
  have hn : (j-i)*(j-k)*n = 0 := by
    linear_combination i*k*h₀ - (i+k)*h₁ + h₂
  have m0 := (mul_eq_zero.mp hm).resolve_left
    (mul_ne_zero (sub_ne_zero.mpr hij) (sub_ne_zero.mpr hik))
  have n0 := (mul_eq_zero.mp hn).resolve_left
    (mul_ne_zero (sub_ne_zero.mpr hij.symm) (sub_ne_zero.mpr hjk))
  exact ⟨m0, n0, by simpa only [m0, n0, zero_add] using h₀⟩

/-- With a fourth equally spaced sample, all integer cancellations of degree
zero, one and two are multiples of the third difference. -/
theorem fourth {s t m n p r : ℤ} (ht : t ≠ 0) :
    (m+n+p+r = 0 ∧
     s*m + (s+t)*n + (s+2*t)*p + (s+3*t)*r = 0 ∧
     s^2*m + (s+t)^2*n + (s+2*t)^2*p + (s+3*t)^2*r = 0) ↔
      m = -r ∧ n = 3*r ∧ p = -3*r := by
  constructor
  · rintro ⟨h₀, h₁, h₂⟩
    have a : s ≠ s+t := by intro e; apply ht; linarith only [e]
    have b : s ≠ s+2*t := by intro e; apply ht; linarith only [e]
    have c : s+t ≠ s+2*t := by intro e; apply ht; linarith only [e]
    obtain ⟨hm, hn, hp⟩ := cancellation (m := m+r) (n := n-3*r) (p := p+3*r)
      a b c (by linear_combination h₀) (by linear_combination h₁)
      (by linear_combination h₂)
    exact ⟨by linarith only [hm], by linarith only [hn], by linarith only [hp]⟩
  · rintro ⟨rfl, rfl, rfl⟩
    exact ⟨by ring, by ring, by ring⟩

/-- Correct the extrapolated step by its most recent signed error. -/
theorem correction (a b c : ℝ) :
    c + (c-b) + (c-(b+(b-a))) = 3*c - 3*b + a := by ring

def third (a b c d : ℝ) := ((d-c)-(c-b))-((c-b)-(b-a))

theorem residual (a b c d : ℝ) :
    d - (3*c - 3*b + a) = third a b c d := by
  unfold third
  ring

/-- The predicted fourth angle is exact for an arbitrary quadratic sampled
on an arithmetic progression. -/
theorem quadratic (α β γ x h : ℝ) :
    let f := fun y : ℝ => α + β*y + γ*y^2
    f (x+3*h) = 3*f (x+2*h) - 3*f (x+h) + f x := by
  dsimp
  ring

/-- Independent deterministic tolerances for each of the three readings. -/
theorem error_bound (a b c d u v w : ℝ) :
    |d - (3*w - 3*v + u)| ≤ |third a b c d| + |u-a| + 3*|v-b| + 3*|w-c| := by
  have e : d - (3*w - 3*v + u) =
      third a b c d - (u-a) + 3*(v-b) - 3*(w-c) := by
    rw [← residual]
    ring
  rw [e]
  have e₁ := abs_sub (third a b c d) (u-a)
  have e₂ := abs_add_le (third a b c d - (u-a)) (3*(v-b))
  have e₃ := abs_sub (third a b c d - (u-a) + 3*(v-b)) (3*(w-c))
  rw [abs_mul, abs_of_pos (by norm_num : (0:ℝ)<3)] at e₂ e₃
  linarith only [e₁, e₂, e₃]

end RecordOrder

#print axioms RecordOrder.cancellation
#print axioms RecordOrder.fourth
#print axioms RecordOrder.correction
#print axioms RecordOrder.residual
#print axioms RecordOrder.quadratic
#print axioms RecordOrder.error_bound

