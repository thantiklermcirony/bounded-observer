import Mathlib
namespace Transfer

variable {I J : Type} [Fintype I] [Fintype J]

noncomputable def budget (w : I → J → ℝ) (a : I → ℝ) (b : J → ℝ)
    (cost : I → J → ℝ) :=
  (∑ i, (1 - ∑ j, w i j)*a i) + (∑ j, (1 - ∑ i, w i j)*b j) +
  (∑ i, ∑ j, w i j * cost i j)

theorem identity (w : I → J → ℝ) (a : I → ℝ) (b : J → ℝ) (h : I → J → ℝ) :
    budget w a b (fun i j => a i+b j-2*h i j) =
    (∑ i, a i) + (∑ j, b j) - 2*(∑ i, ∑ j, w i j * h i j) := by
  unfold budget
  simp only [sub_mul,one_mul,Finset.sum_mul,Finset.sum_sub_distrib,mul_sub,mul_add,Finset.sum_add_distrib]
  have z : (∑ i, ∑ j, w i j * (2*h i j)) = 2*(∑ i, ∑ j, w i j * h i j) := by
    simp_rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [z, Finset.sum_comm (s := Finset.univ (α := J)) (t := Finset.univ (α := I))]
  ring

theorem estimate {k : ℝ} {w : I → J → ℝ} (pos : ∀ i j, 0 ≤ w i j)
    (rows : ∀ i, ∑ j, w i j ≤ 1) (cols : ∀ j, ∑ i, w i j ≤ 1)
    {a c : I → ℝ} {b d : J → ℝ} {f g : I → J → ℝ}
    (left : ∀ i, c i ≤ k * a i) (right : ∀ j, d j ≤ k * b j)
    (pairs : ∀ i j, g i j ≤ k * f i j) :
    budget w c d g ≤ k * budget w a b f := by
  unfold budget
  rw [mul_add,mul_add]
  refine add_le_add (add_le_add ?_ ?_) ?_
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (left i) (sub_nonneg.mpr (rows i))
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (right j) (sub_nonneg.mpr (cols j))
  · simp_rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    apply Finset.sum_le_sum
    intro j _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (pairs i j) (pos i j)

theorem cross (a b : J → ℝ) (a2 : ∑ j, a j ^ 2 ≤ 1) (b2 : ∑ j, b j ^ 2 ≤ 1) :
    ∑ j, a j*b j ≤ 1 := by
  have z : ∑ j, 2*(a j*b j) ≤ ∑ j, (a j^2 + b j^2) :=
    Finset.sum_le_sum fun j _ => by nlinarith [sq_nonneg (a j-b j)]
  rw [← Finset.mul_sum,Finset.sum_add_distrib] at z
  linarith

theorem mixture {x y u v : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (x1 : x ≤ 1) (a : 1-u ≤ x) (b : 1-v ≤ y) (p : 0 ≤ v) :
    1-u*v ≤ x+y := by
  nlinarith [mul_le_mul_of_nonneg_right a p, mul_le_mul_of_nonneg_left b
    (show 0 ≤ 1-x by linarith),mul_nonneg hx hy]

end Transfer

#print axioms Transfer.identity
#print axioms Transfer.estimate
#print axioms Transfer.cross
#print axioms Transfer.mixture
