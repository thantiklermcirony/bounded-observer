import Mathlib

/-! Matrix-valued detector coefficients as a finite array of real scalars.
Complex arrays are treated by including real and imaginary coordinates. -/
namespace Volume383
open Finset Real
noncomputable section

theorem liftBound {I D : Type*} [Fintype I] [Fintype D]
    (g : I → I → ℝ) (a : D → I → ℝ) (K : ℝ)
    (h : ∀ x : I → ℝ, ∑ i, ∑ j, g i j*x i*x j ≤ K * ∑ i, (x i)^2) :
    (∑ k, ∑ i, ∑ j, g i j*a k i*a k j) ≤
      K * ∑ i, ∑ k, (a k i)^2 := by
  rw [Finset.sum_comm (f := fun i k => (a k i)^2), Finset.mul_sum]
  exact Finset.sum_le_sum (fun k _ => h (a k))

theorem contrast {E F : Type*} [SeminormedAddCommGroup E] [SeminormedAddCommGroup F]
    (x x₀ : E) (y y₀ : F) (P : E → E) (Q : F → F)
    (hx : ‖P x - P x₀‖ ≤ ‖x - x₀‖) (hy : ‖Q y - Q y₀‖ ≤ ‖y - y₀‖)
    (blank : ‖P x₀‖ = ‖Q y₀‖) :
    |‖P x‖ - ‖Q y‖| ≤ ‖x-x₀‖ + ‖y-y₀‖ := by
  have a := (abs_norm_sub_norm_le (P x) (P x₀)).trans hx
  have b := (abs_norm_sub_norm_le (Q y) (Q y₀)).trans hy
  rw [abs_le] at a b ⊢
  constructor <;> linarith

theorem sparse (b L k t r : ℝ) (hL : 0 < L)
    (ht : 0 ≤ t) (bound : b ≤ t^2*(k/L^3)^2*r)
    (time : t ≤ L) (hr : 0 ≤ r) : L*b ≤ k^2*(r/L^3) := by
  have up := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ ht time 2) (sq_nonneg (k/L^3))) hr
  refine (mul_le_mul_of_nonneg_left (bound.trans up) hL.le).trans_eq ?_
  field_simp

theorem fraction (x r : ℝ) (hr : 0 ≤ r) (hx : 418/10000 ≤ x)
    (hu : x ≤ 59/100 * √r) : 5/1000 ≤ r := by
  have a := pow_le_pow_left₀ (by norm_num) (hx.trans hu) 2
  rw [mul_pow, sq_sqrt hr] at a
  linarith

theorem pin (l : ℝ) (hl : 4 ≤ l) :
    128/l^4 ≤ 1/2 := by
  have p : 0 < l := by linarith
  rw [div_le_iff₀ (by positivity : 0 < l^4)]
  linarith [pow_le_pow_left₀ (by norm_num) hl 4]

end
end Volume383
#print axioms Volume383.liftBound
#print axioms Volume383.contrast
#print axioms Volume383.sparse
#print axioms Volume383.fraction
#print axioms Volume383.pin
