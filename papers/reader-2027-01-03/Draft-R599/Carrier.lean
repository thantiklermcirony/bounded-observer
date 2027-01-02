import Mathlib
open Finset
namespace Carrier

theorem exactBranch (x y z : ℂ) (σ : ℝ) (h : σ ≤ ‖x+y‖)
    (nearest : ‖x^2-z‖ ≤ ‖y^2-z‖) :
    σ * ‖x-y‖ ≤ 2 * ‖y^2-z‖ := by
  calc
    _ ≤ ‖x+y‖ * ‖x-y‖ := mul_le_mul_of_nonneg_right h (norm_nonneg _)
    _ = ‖(x^2-z)-(y^2-z)‖ := by rw [← norm_mul]; congr 1; ring
    _ ≤ ‖x^2-z‖+‖y^2-z‖ := norm_sub_le _ _
    _ ≤ _ := by linarith

theorem spectral {ι : Type*} [Fintype ι] (p a b : ι → ℝ) (σ : ℝ)
    (hp : ∀ i, 0 ≤ p i) (ha : ∀ i, 0 ≤ a i) (hs : 0 ≤ σ)
    (h : ∀ i, σ * a i ≤ 2 * b i) :
    σ^2*(∑ i, p i*(a i)^2) ≤ 4*(∑ i, p i*(b i)^2) := by
  rw [mul_sum, mul_sum]
  refine sum_le_sum fun i _ => ?_
  have m := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (mul_nonneg hs (ha i)) (h i) 2) (hp i)
  linarith

theorem flipPair (x y : ℝ) :
    (x+y)^2-(x-y)^2=4*x*y := by ring

theorem pairedFloor {ι : Type*} [Fintype ι] (x : ι → ℝ) (b : ι → ℝ)
    (r : ℝ) (hr : 0 < r) (h : ∀ i, 0 < b i)
    (bound : ∀ i, b i ≤ (Real.cos (x i))^2) :
    0 < r * ∏ i, (Real.cos (x i))^2 := by
  exact mul_pos hr (prod_pos fun i _ => lt_of_lt_of_le (h i) (bound i))

theorem exchangeStep (M k : ℝ) (hm : 250000 ≤ M)
    (hr : |k-M/2| ≤ 10001) : (45/100)*M ≤ M-1-k := by
  linarith [(abs_le.mp hr).2]

theorem bias (α β : ℝ) (m : ℕ → ℂ) (n p : ℕ)
    (h : ∀ j, n ≤ j → j < p → ‖m (j+1)-m j‖ ≤ α/β) (le : n ≤ p) :
    ‖m p - m n‖ ≤ (p-n:ℕ)*(α/β) := by
  have z := norm_sum_le (Ico n p) (fun j => m (j+1)-m j)
  rw [sum_Ico_sub m le] at z
  refine z.trans ?_
  have k := sum_le_sum (s := Ico n p)
    (fun j hj => h j (mem_Ico.mp hj).1 (mem_Ico.mp hj).2)
  simpa [sum_const, nsmul_eq_mul] using k

theorem parityBound (F G e o t u : ℝ)
    (hs : e+o=1) (h : F=t+u) (k : G=t-u) (ht : t ≤ e^2+o^2) :
    2*e*o ≤ max (1-F) (1-G) := by
  nlinarith [le_max_left (1-F) (1-G), le_max_right (1-F) (1-G),
    congrArg (fun s : ℝ => s^2) hs]

theorem phaseParity (k M odd : ℤ) :
    (k-2*odd) - (k-M) = M - 2*odd := by ring

end Carrier
#print axioms Carrier.exactBranch
#print axioms Carrier.spectral
#print axioms Carrier.flipPair
#print axioms Carrier.pairedFloor
#print axioms Carrier.exchangeStep
#print axioms Carrier.bias
#print axioms Carrier.parityBound
#print axioms Carrier.phaseParity
