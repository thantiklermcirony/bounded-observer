import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside530.Delay
open Finset
variable {I : Type} [Fintype I]

theorem pair (u v c : I → ℝ) (h : ∀ i, c i ^ 2 ≤ 1) :
    (∑ i, u i*(v i*c i))^2 ≤ (∑ i, u i^2)*(∑ i, v i^2) := by
  have hx := sum_mul_sq_le_sq_mul_sq (univ : Finset I) u (fun i => v i*c i)
  apply hx.trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg (fun _ _ => sq_nonneg _))
  apply sum_le_sum
  intro i _
  rw [mul_pow]
  exact mul_le_of_le_one_right (sq_nonneg _) (h i)

theorem simultaneous (a b c t : I → ℝ) (h : ∑ i, t i ^ 2 = 1) :
    (∑ i, t i * (t i * (a i*b i*c i)))^2 ≤
    ∑ i, (t i * (a i*b i*c i))^2 := by
  have hx := sum_mul_sq_le_sq_mul_sq (univ : Finset I) t
    (fun i => t i * (a i*b i*c i))
  simpa only [h,one_mul] using hx

theorem twoLimited (w p q d : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (h : w^2 ≤ p*q) (h1 : p ≤ d) (h2 : q ≤ d) : |w| ≤ d := by
  have h3 := h.trans (mul_le_mul h1 h2 hq (hp.trans h1))
  exact abs_le.mpr ⟨by nlinarith,by nlinarith⟩

theorem bottleneck (w p q d N : ℝ) (hp : 0 ≤ p) (height : p*N ≤ d)
    (size : 0 ≤ N) (hq : q ≤ 1) (h : w^2 ≤ p*q) :
    w^2*N ≤ d := by
  exact (mul_le_mul_of_nonneg_right (h.trans (mul_le_of_le_one_right hp hq)) size).trans height

theorem fourth (a b c t : I → ℝ) :
    (∑ i, t i ^ 2 * (a i*b i*c i))^4 ≤
    (∑ i, (t i * (a i*b i*c i))^2) *
    (∑ i, (t i*a i)^2) * (∑ i, (t i*b i)^2) * (∑ i, (t i*c i)^2) := by
  let A := fun i => |(t i * (a i*b i*c i)) * (t i*a i)|
  let B := fun i => |(t i*b i)*(t i*c i)|
  have ha : ∀ i, 0 ≤ A i := fun _ => abs_nonneg _
  have hb : ∀ i, 0 ≤ B i := fun _ => abs_nonneg _
  have hs : |∑ i, t i ^ 2 * (a i*b i*c i)| ≤
      ∑ i, Real.sqrt (A i) * Real.sqrt (B i) := by
    apply (abs_sum_le_sum_abs _ _).trans
    apply sum_le_sum
    intro i _
    rw [← Real.sqrt_mul (ha i),← Real.sqrt_sq_eq_abs]
    apply Real.sqrt_le_sqrt
    unfold A B
    rw [← abs_mul]
    apply le_trans _ (le_abs_self _)
    exact le_of_eq (by ring)
  have hc := sum_mul_sq_le_sq_mul_sq (univ : Finset I)
    (fun i => Real.sqrt (A i)) (fun i => Real.sqrt (B i))
  simp_rw [Real.sq_sqrt (ha _),Real.sq_sqrt (hb _)] at hc
  have h2 := (pow_le_pow_left₀ (abs_nonneg _) hs 2).trans hc
  rw [sq_abs] at h2
  have h4 := pow_le_pow_left₀ (sq_nonneg _) h2 2
  rw [← pow_mul, mul_pow] at h4
  have x := sum_mul_sq_le_sq_mul_sq (univ : Finset I)
    (fun i => |t i * (a i*b i*c i)|) (fun i => |t i*a i|)
  have y := sum_mul_sq_le_sq_mul_sq (univ : Finset I)
    (fun i => |t i*b i|) (fun i => |t i*c i|)
  simp_rw [sq_abs, ← abs_mul] at x y
  rw [mul_assoc _ (∑ i, (t i*b i)^2)]
  exact h4.trans (mul_le_mul x y (sq_nonneg _)
    (mul_nonneg (sum_nonneg (fun _ _ => sq_nonneg _)) (sum_nonneg (fun _ _ => sq_nonneg _))))

end Inside530.Delay

#print axioms Inside530.Delay.pair
#print axioms Inside530.Delay.simultaneous
#print axioms Inside530.Delay.twoLimited
#print axioms Inside530.Delay.bottleneck
#print axioms Inside530.Delay.fourth
