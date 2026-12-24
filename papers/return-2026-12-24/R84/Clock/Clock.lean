import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ExchangeClock
noncomputable section
open Finset Real

-- m active coefficients j=1,...,m, with b_0=b_(m+1)=0.
def power (m : ℕ) (b u : ℕ → ℝ) :=
  ∑ j ∈ range m, (b (j+1)*u (j+1))^2

def edge (m : ℕ) (b u : ℕ → ℝ) :=
  ∑ j ∈ range m, b j*b (j+1)*u j*u (j+1)

theorem defect (m : ℕ) (b u : ℕ → ℝ) (c : ℝ)
    (lo : b 0 = 0) (hi : b (m+1) = 0)
    (row : ∀ j < m, b j + b (j+2) = 2*c*b (j+1)) :
    2*c*power m b u - 2*edge m b u =
      ∑ j ∈ range m, b j*b (j+1)*(u j-u (j+1))^2 := by
  let f := fun j => b j*b (j+1)*u j^2
  have hz : ∑ j ∈ range m, (f (j+1)-f j) = 0 := by
    rw [sum_range_sub]
    simp [f, lo, hi]
  unfold power edge
  rw [mul_sum,mul_sum,← sum_sub_distrib]
  conv_rhs => rw [← add_zero (∑ j ∈ range m, b j*b (j+1)*(u j-u (j+1))^2), ← hz, ← sum_add_distrib]
  apply sum_congr rfl
  intro i hi'
  have e := row i (mem_range.mp hi')
  unfold f
  linear_combination -(b (i+1)*u (i+1)^2)*e

def weight (m j : ℕ) := sin ((j : ℝ)*(π/((m:ℝ)+1)))

theorem sineFacts (m : ℕ) :
    weight m 0 = 0 ∧ weight m (m+1) = 0 ∧
    (∀ j ≤ m, 0 ≤ weight m j) ∧
    (∀ j < m, weight m j + weight m (j+2) = 2*cos (π/(m+1))*weight m (j+1)) := by
  unfold weight
  refine ⟨by simp, ?_, ?_, ?_⟩
  · push_cast
    rw [mul_div_cancel₀ _ (by positivity : (m:ℝ)+1 ≠ 0), sin_pi]
  · intro j hj
    apply sin_nonneg_of_nonneg_of_le_pi (by positivity)
    rw [← mul_div_assoc,div_le_iff₀ (by positivity : (0:ℝ)<m+1)]
    have h : (j:ℝ) ≤ m := by exact_mod_cast hj
    nlinarith [pi_pos]
  · intro j _
    push_cast
    set a := π/((m:ℝ)+1)
    rw [show (j:ℝ)*a = ((j:ℝ)+1)*a - a by ring,
      show ((j:ℝ)+2)*a = ((j:ℝ)+1)*a + a by ring, sin_sub, sin_add]
    ring

theorem cosine_bound (m : ℕ) (u : ℕ → ℝ) :
    edge m (weight m) u ≤ cos (π/(m+1)) * power m (weight m) u := by
  obtain ⟨lo,hi,h,row⟩ := sineFacts m
  have g := defect m (weight m) u _ lo hi row
  have v : 0 ≤ ∑ j ∈ range m, weight m j*weight m (j+1)*(u j-u (j+1))^2 := by
    apply sum_nonneg
    intro i hi'
    have l := mem_range.mp hi'
    exact mul_nonneg (mul_nonneg (h _ l.le) (h _ l)) (sq_nonneg _)
  linarith only [g,v]

theorem equality (m : ℕ) (a : ℝ) :
    edge m (weight m) (fun _ => a) =
      cos (π/(m+1)) * power m (weight m) (fun _ => a) := by
  obtain ⟨lo,hi,_,row⟩ := sineFacts m
  have g := defect m (weight m) (fun _ => a) _ lo hi row
  simp at g
  linarith only [g]

-- At equality, l times the squared sum is the peak acceptance.
theorem throughput (l s b : ℝ) (hs : 0<s) (hb : 0≤b) (peak : l*s^2≤1) :
    l*b ≤ b/s^2 := by
  rw [le_div_iff₀ (pow_pos hs 2)]
  nlinarith only [mul_le_mul_of_nonneg_right peak hb]

end
end ExchangeClock

#print axioms ExchangeClock.defect
#print axioms ExchangeClock.sineFacts
#print axioms ExchangeClock.cosine_bound
#print axioms ExchangeClock.equality
#print axioms ExchangeClock.throughput
