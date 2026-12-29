import Mathlib

/-! R377. Finite path weights and transport of a weighted tail estimate.
The reversed weight may vanish. No division by a path weight is used. -/
namespace Arrow377
open Finset
noncomputable section

theorem jump_step {x y z a b : ℝ} (h : x*y ≤ z^2) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (x*a)*(y*b) ≤ (z*((a+b)/2))^2 := by
  have hav : a*b ≤ ((a+b)/2)^2 := by linarith only [sq_nonneg (a-b)]
  calc
    _ = x*y*(a*b) := by ring
    _ ≤ z^2*(a*b) := mul_le_mul_of_nonneg_right h (mul_nonneg ha hb)
    _ ≤ z^2*((a+b)/2)^2 := mul_le_mul_of_nonneg_left hav (sq_nonneg z)
    _ = _ := (mul_pow _ _ 2).symm

theorem path_weight {I : Type*} (s : Finset I) (a b : I → ℝ) (d : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b i) :
    (d * ∏ i ∈ s, a i) * (d * ∏ i ∈ s, b i) ≤
      (d * ∏ i ∈ s, ((a i+b i)/2))^2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [pow_two]
  | @insert i s hi ih =>
    have h := ih (fun j hj => ha j (mem_insert_of_mem hj))
      (fun j hj => hb j (mem_insert_of_mem hj))
    have step := jump_step h (ha i (mem_insert_self i s)) (hb i (mem_insert_self i s))
    simp only [prod_insert hi]
    convert step using 1 <;> ring

theorem point_bound {p q r t : ℝ} (hp : 0 ≤ p) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (hpath : p*q ≤ r^2) (hbad : p ≤ q*t^2) : p ≤ r*t := by
  refine le_of_sq_le_sq ?_ (mul_nonneg hr ht)
  calc
    p^2 = p*p := pow_two p
    _ ≤ p*(q*t^2) := mul_le_mul_of_nonneg_left hbad hp
    _ = p*q*t^2 := (mul_assoc _ _ _).symm
    _ ≤ r^2*t^2 := mul_le_mul_of_nonneg_right hpath (sq_nonneg t)
    _ = (r*t)^2 := (mul_pow _ _ 2).symm

theorem transport {I : Type*} [Fintype I] (bad : Finset I) {p q r w : I → ℝ} {c K : ℝ}
    (hc : 0 ≤ c) (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 ≤ p i) (hr : ∀ i, 0 ≤ r i)
    (hpath : ∀ i, p i*q i ≤ (r i)^2) (hbudget : ∑ i, r i*w i ≤ K)
    (hbad : ∀ i ∈ bad, p i ≤ q i*(c*w i)^2) :
    (∑ i ∈ bad, p i) ≤ c*K := by
  have hsub : (∑ i ∈ bad, r i*w i) ≤ ∑ i, r i*w i :=
    sum_le_sum_of_subset_of_nonneg (subset_univ bad)
      (fun i _ _ => mul_nonneg (hr i) (hw i))
  calc
    _ ≤ ∑ i ∈ bad, r i*(c*w i) :=
      sum_le_sum fun i hi =>
        point_bound (hp i) (hr i) (mul_nonneg hc (hw i)) (hpath i) (hbad i hi)
    _ = c * ∑ i ∈ bad, r i*w i := by
      rw [Finset.mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ c*K := mul_le_mul_of_nonneg_left (hsub.trans hbudget) hc

#print axioms jump_step
#print axioms path_weight
#print axioms point_bound
#print axioms transport

end
end Arrow377
