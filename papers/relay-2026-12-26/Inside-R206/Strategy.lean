import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Strategy
open Real Finset
open scoped ComplexConjugate
noncomputable section

theorem cancel {g x y : ℂ} (h : ‖g‖ = 1) :
    conj (g*x) * (g*y) = conj x * y := by
  rw [map_mul, show conj g * conj x * (g*y) = (conj g * g) * (conj x * y) by ring,
    mul_comm (conj g) g, Complex.mul_conj, Complex.normSq_eq_norm_sq, h]
  simp

theorem arithmetic {x y : ℝ} (a : 0 ≤ x) (b : 0 ≤ y) :
    √(x*y) ≤ (x+y)/2 := by
  apply Real.sqrt_le_iff.mpr
  exact ⟨by positivity, by nlinarith [sq_nonneg (x-y)]⟩

theorem sequence {n : ℕ} {k E : ℝ} {x y : ℕ → ℝ} (z : ℕ → ℂ)
    (hk : 0 ≤ k) (init : z 0 = 1)
    (hx : ∀ i < n, 0 ≤ x i) (hy : ∀ i < n, 0 ≤ y i)
    (costX : ∑ i ∈ range n, x i ≤ E) (costY : ∑ i ∈ range n, y i ≤ E)
    (gain : ∀ i < n, ‖z (i+1)-z i‖ ≤ k * √(x i * y i)) :
    max 0 (1-k*E) ≤ ‖z n‖ := by
  have bound : ‖z n-z 0‖ ≤ k * E := by
    calc
      _ = ‖∑ i ∈ range n, (z (i+1)-z i)‖ := by rw [sum_range_sub]
      _ ≤ _ := norm_sum_le _ _
      _ ≤ ∑ i ∈ range n, k*((x i+y i)/2) := by
        apply sum_le_sum
        intro i hi
        have t := mem_range.mp hi
        exact (gain i t).trans (mul_le_mul_of_nonneg_left (arithmetic (hx i t) (hy i t)) hk)
      _ ≤ _ := by
        simp only [div_eq_mul_inv, ← sum_mul, sum_add_distrib, ← mul_sum]
        exact mul_le_mul_of_nonneg_left (by linarith) hk
  have r := norm_sub_norm_le (z 0) (z n)
  rw [norm_sub_rev] at r
  rw [init, norm_one] at r
  rw [init] at bound
  exact max_le (norm_nonneg _) (by linarith)

theorem score {D l : ℝ} {z : ℂ} (h : D^2 ≤ 1-‖z‖^2)
    (hl : 0 ≤ l) (r : l ≤ ‖z‖) : D ≤ √(1-l^2) := by
  exact le_trans (le_abs_self D) (by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt (by linarith [pow_le_pow_left₀ hl r 2]))

theorem memory {p q : ℝ} {z d : ℂ} (a : 0 ≤ p) (b : 0 ≤ q)
    (hp : p ≤ (1-‖z‖)/2) (hq : q ≤ (1-‖z‖)/2)
    (hd : ‖d‖ ≤ √(p*q)) :
    ‖z-d‖ ≤ √((1-p)*(1-q)) := by
  have h := norm_nonneg z
  have m : √(p*q) ≤ (1-‖z‖)/2 := (arithmetic a b).trans (by linarith)
  have lo : (1+‖z‖)/2 ≤ √((1-p)*(1-q)) := by
    apply Real.le_sqrt_of_sq_le
    rw [pow_two]
    exact mul_le_mul (by linarith) (by linarith) (by positivity) (by linarith)
  exact (norm_sub_le z d).trans (by linarith)

theorem share {p q a b c : ℝ} (hc : 0 ≤ c) (ha : 0 < a) (hb : 0 < b)
    (pa : p*a = c) (qb : q*b = c) : √(p*q) = c/√(a*b) := by
  apply (eq_div_iff (by positivity : √(a*b) ≠ 0)).mpr
  rw [← Real.sqrt_mul' _ (by positivity : 0 ≤ a*b), show p*q*(a*b) = c^2 by
    calc
      _ = (p*a)*(q*b) := by ring
      _ = _ := by rw [pa,qb,pow_two], Real.sqrt_sq hc]

theorem align {z : ℂ} {gain : ℝ} (hz : 0 < ‖z‖) (hg : gain ≤ ‖z‖) :
    ‖z - ((gain/‖z‖ : ℝ) : ℂ)*z‖ = ‖z‖-gain := by
  rw [← one_sub_mul, norm_mul, ← Complex.ofReal_one, ← Complex.ofReal_sub,
      Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sub_nonneg.mpr
        ((div_le_one hz).mpr hg))]
  field_simp

end
end Strategy

#print axioms Strategy.cancel
#print axioms Strategy.arithmetic
#print axioms Strategy.sequence
#print axioms Strategy.score
#print axioms Strategy.memory
#print axioms Strategy.share
#print axioms Strategy.align
