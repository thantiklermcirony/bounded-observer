import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Uniform finite-window error for a coherent source.
The two input inequalities are the operator bounds on the perturbed
carrier overlaps and the column bounds of a contraction on held records.
The concrete dyadic estimates in finite.py are independent. -/
namespace Finite480

noncomputable section

variable {J E : Type*} [Fintype J] [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem test (x y : J → J → E) (r : J → J → ℝ) (a : J → ℝ) (C : ℝ)
    (pos : 0 ≤ C) (unit : ∑ i, a i ^ 2 = 1)
    (row : ∀ i, ∑ j, (r i j)^2 ≤ C^2)
    (overlap : ∀ i j, ‖x i j‖ ≤ r i j * a i)
    (contraction : ∀ j, ∑ i, ‖y i j‖^2 ≤ a j ^ 2) :
    ‖∑ i, ∑ j, inner ℂ (y i j) (x i j)‖ ≤ C := by
  have hx : ∑ i, ∑ j, ‖x i j‖^2 ≤ C^2 := by
    calc
      _ ≤ ∑ i, ∑ j, (r i j)^2 * a i ^ 2 := by
        apply Finset.sum_le_sum
        intro i _
        apply Finset.sum_le_sum
        intro j _
        rw [← mul_pow]
        exact pow_le_pow_left₀ (norm_nonneg _) (overlap i j) 2
      _ ≤ ∑ i, C^2 * a i ^ 2 := by
        apply Finset.sum_le_sum
        intro i _
        rw [← Finset.sum_mul]
        exact mul_le_mul_of_nonneg_right (row i) (sq_nonneg _)
      _ = _ := by rw [← Finset.mul_sum,unit,mul_one]
  have hy : ∑ i, ∑ j, ‖y i j‖^2 ≤ 1 := by
    rw [Finset.sum_comm]
    exact (Finset.sum_le_sum fun j _ => contraction j).trans unit.le
  have cs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun ij : J × J => ‖y ij.1 ij.2‖) (fun ij => ‖x ij.1 ij.2‖)
  simp only [Fintype.sum_prod_type] at cs
  have bound : (∑ i, ∑ j, ‖y i j‖ * ‖x i j‖)^2 ≤ C^2 := by
    apply cs.trans
    have h : 0 ≤ ∑ i, ∑ j, ‖x i j‖^2 :=
      Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _
    exact (mul_le_of_le_one_left h hy).trans hx
  calc
    _ ≤ ∑ i, ∑ j, ‖y i j‖ * ‖x i j‖ := by
      apply (norm_sum_le _ _).trans
      apply Finset.sum_le_sum
      intro i _
      apply (norm_sum_le _ _).trans
      exact Finset.sum_le_sum fun j _ => norm_inner_le_norm _ _
    _ ≤ C := le_of_sq_le_sq bound pos

theorem chord (x y u v : ℝ) (p : x^2+y^2=1) (q : u^2+v^2=1) :
    (1-(x*u-y*v))^2 + (x*v+y*u)^2 = (x-u)^2+(y+v)^2 := by
  have h : (x^2+y^2)*(u^2+v^2)=1 := by rw [p,q,one_mul]
  linarith

theorem planes (a b c d x y : ℝ) :
    ((a+d)*x+(b-c)*y)^2 + ((c-b)*x+(a+d)*y)^2 =
      ((a+d)^2+(b-c)^2)*(x^2+y^2) ∧
    ((a-d)*x+(b+c)*y)^2 + ((b+c)*x-(a-d)*y)^2 =
      ((a-d)^2+(b+c)^2)*(x^2+y^2) := by
  constructor <;> ring

theorem scaled_bound (x y z w p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (e : x^2+y^2 ≤ p^2) (f : z^2+w^2 ≤ q^2) :
    (x+z)^2+(y+w)^2 ≤ (p+q)^2 := by
  have cs : (x*z+y*w)^2 ≤ (p*q)^2 := by
    rw [mul_pow]
    have k := mul_le_mul e f (show 0 ≤ z^2+w^2 by positivity) (sq_nonneg p)
    nlinarith [sq_nonneg (x*w-y*z)]
  have h := le_of_sq_le_sq cs (mul_nonneg hp hq)
  linarith

theorem real_matrix (a b c d x y p q : ℝ) (unit : x^2+y^2=1)
    (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ep : (a+d)^2+(b-c)^2 ≤ p^2) (eq : (a-d)^2+(b+c)^2 ≤ q^2) :
    (a*x+b*y)^2+(c*x+d*y)^2 ≤ ((p+q)/2)^2 := by
  obtain ⟨h,k⟩ := planes a b c d x y
  rw [unit,mul_one] at h k
  have m := scaled_bound _ _ _ _ _ _ hp hq (h.le.trans ep) (k.le.trans eq)
  linarith

theorem geometric (z : ℂ) (hz : ‖z‖=1) (base n : ℕ) :
    ‖∑ i ∈ Finset.range n, z^(base+i)‖ * ‖1-z‖ ≤ 2 := by
  simp_rw [pow_add]
  rw [← Finset.mul_sum,norm_mul,norm_pow,hz,one_pow,one_mul,← norm_mul,geom_sum_mul_neg]
  have h := norm_sub_le (1:ℂ) (z^n)
  rw [norm_one,norm_pow,hz,one_pow] at h
  linarith

theorem block_error {K : Type*} [Fintype K] (z : K → ℂ)
    (a : K → E) (hz : ∀ k, ‖z k‖ = 1) (nz : ∀ k, z k ≠ 1)
    (base n : ℕ) :
    ‖∑ k, (∑ i ∈ Finset.range n, z k ^ (base+i)) • a k‖ ≤
      ∑ k, 2/‖1-z k‖ * ‖a k‖ := by
  apply (norm_sum_le _ _).trans
  apply Finset.sum_le_sum
  intro k _
  rw [norm_smul]
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  have p : 0 < ‖1-z k‖ := norm_pos_iff.mpr (sub_ne_zero.mpr (nz k).symm)
  exact (le_div_iff₀ p).mpr (geometric (z k) (hz k) base n)

end

end Finite480

#print axioms Finite480.test
#print axioms Finite480.chord
#print axioms Finite480.planes
#print axioms Finite480.scaled_bound
#print axioms Finite480.real_matrix
#print axioms Finite480.geometric
#print axioms Finite480.block_error
