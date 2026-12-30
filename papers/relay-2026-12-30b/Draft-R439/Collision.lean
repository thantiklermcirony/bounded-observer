import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Collision439
noncomputable section
variable {X Y S : Type*} [Fintype X] [Fintype Y] [Fintype S] [DecidableEq Y]

def weight (p : X → ℝ) (b : X → Y) (y : Y) : ℝ :=
  ∑ x, if b x = y then p x else 0

theorem push (p : X → ℝ) (b : X → Y) (f : Y → ℝ) :
    ∑ y, weight p b y * f y = ∑ x, p x * f (b x) := by
  simp only [weight, sum_mul, ite_mul, zero_mul]
  rw [sum_comm]
  simp

theorem square (p : X → ℝ) (b : X → Y) :
    ∑ y, (weight p b y)^2 = ∑ x, p x * weight p b (b x) := by
  simpa only [pow_two] using push p b (weight p b)

variable [DecidableEq X] (p : X → ℝ) (b : S → X → Y) (c t : ℝ)

omit [Fintype Y] in
theorem oneWord (hp : ∀ x, 0 ≤ p x) (total : ∑ x, p x ≤ 1)
    (hc : 0 ≤ c) (ht : ∀ x, p x ≤ t)
    (pair : ∀ x z : X, z ≠ x →
      (∑ s, if b s z = b s x then (1:ℝ) else 0) ≤ (Fintype.card S:ℝ)*c)
    (x : X) :
    (∑ s, weight p (b s) (b s x)) ≤ (Fintype.card S:ℝ)*(t+c) := by
  let a := (Fintype.card S:ℝ)
  have h : 0 ≤ a := Nat.cast_nonneg _
  have e (z : X) : (∑ s, if b s z = b s x then p z else 0) ≤
      (if z = x then a*t else 0) + a*c*p z := by
    by_cases hzx : z = x
    · subst z
      simp only [ite_true, sum_const, card_univ, nsmul_eq_mul]
      exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left (ht x) h)
        (mul_nonneg (mul_nonneg h hc) (hp x))
    · have u := mul_le_mul_of_nonneg_right (pair x z hzx) (hp z)
      simpa only [sum_mul, ite_mul, one_mul, zero_mul, ite_eq_right hzx, zero_add] using u
  unfold weight
  rw [sum_comm]
  refine le_trans (sum_le_sum (fun z _ => e z)) ?_
  rw [sum_add_distrib, ← mul_sum]
  simp only [sum_ite_eq', mem_univ, ite_true]
  rw [mul_add]
  exact add_le_add le_rfl (mul_le_of_le_one_right (mul_nonneg h hc) total)

theorem chooseBins [Nonempty S] (hp : ∀ x, 0 ≤ p x) (total : ∑ x, p x ≤ 1)
    (hc : 0 ≤ c) (ht : ∀ x, p x ≤ t) (ht0 : 0 ≤ t)
    (pair : ∀ x z : X, z ≠ x →
      (∑ s, if b s z = b s x then (1:ℝ) else 0) ≤ (Fintype.card S:ℝ)*c) :
    ∃ s, ∑ y, weight p (b s) y ^ 2 ≤ t+c := by
  have h : (∑ s, ∑ y, weight p (b s) y ^ 2) ≤ ∑ _s : S, (t+c) := by
    simp_rw [square]
    rw [sum_comm]
    simp_rw [← mul_sum]
    refine le_trans (sum_le_sum (fun x _ => mul_le_mul_of_nonneg_left
      (oneWord p b c t hp total hc ht pair x) (hp x))) ?_
    rw [← sum_mul, sum_const, card_univ, nsmul_eq_mul]
    exact mul_le_of_le_one_left (mul_nonneg (Nat.cast_nonneg _) (add_nonneg ht0 hc)) total
  by_contra no
  push Not at no
  exact (not_lt_of_ge h) (sum_lt_sum_of_nonempty univ_nonempty fun s _ => no s)

omit [DecidableEq X] [DecidableEq Y] in
theorem capture (v z : Y → ℝ) (m δ : ℝ) (hv : ∀ y, 0 ≤ v y)
    (cap : ∀ y, v y ≤ 1) (trace : ∑ y, v y ≤ m)
    (pos : 0 ≤ δ) (hit : δ ≤ ∑ y, v y * z y)
    (sq : ∑ y, z y^2 ≤ t+c) : δ^2 ≤ m*(t+c) := by
  have hv' : ∑ y, v y^2 ≤ m := by
    refine le_trans (sum_le_sum fun y _ => ?_) trace
    rw [pow_two]
    exact mul_le_of_le_one_right (hv y) (cap y)
  exact le_trans ((sq_le_sq₀ pos (pos.trans hit)).mpr hit)
    (le_trans (sum_mul_sq_le_sq_mul_sq univ v z)
      (mul_le_mul hv' sq (sum_nonneg fun _ _ => sq_nonneg _)
        (le_trans (sum_nonneg fun _ _ => sq_nonneg _) hv')))

end

end Collision439

#print axioms Collision439.push
#print axioms Collision439.square
#print axioms Collision439.oneWord
#print axioms Collision439.chooseBins
#print axioms Collision439.capture
