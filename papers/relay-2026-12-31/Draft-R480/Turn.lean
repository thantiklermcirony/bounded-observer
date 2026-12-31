import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Algebra for the diagonal projection, inversion and finite gaps. -/
namespace Turn480
variable {J K : Type*} [Fintype J] [Fintype K]

theorem moments (v : J → K → ℂ) (x : K → ℂ) (c : J → ℂ)
    (sep : ∀ u w : K → ℂ, (∀ i, ∑ k, v i k * u k = ∑ k, v i k * w k) → u=w)
    (eq : ∀ i, ∑ j, (∑ k, v i k * v j k) * c j = ∑ k, v i k * x k) :
    (fun k => ∑ j, v j k * c j) = x := by
  apply sep
  intro i
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [← mul_assoc, ← Finset.sum_mul]
  exact eq i

theorem power_moment (z : K → ℂ) (i j : ℕ) :
    ∑ k, z k ^ (i+j) = ∑ k, z k ^ i * z k ^ j := by simp_rw [pow_add]

theorem invert (A : J → K → ℝ) (B : K → J → ℝ) (d y : J → ℝ)
    (x : K → ℝ) [DecidableEq K]
    (inv : ∀ i k, ∑ j, B i j * A j k = if k=i then 1 else 0)
    (obs : ∀ i, y i = d i + ∑ k, A i k * x k) (i : K) :
    ∑ j, B i j * (y j - d j) = x i := by
  simp_rw [obs,add_sub_cancel_left,Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [← mul_assoc, ← Finset.sum_mul, inv]
  simp

theorem propagated (a x : J → ℝ)
    (cap : ∑ j, |a j| ≤ 268)
    (err : ∀ j, |x j| ≤ 471/10000000+32/100000) :
    |∑ j, a j*x j| < 1/10 := by
  calc
    _ ≤ ∑ j, |a j*x j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j, |a j| * (471/10000000+32/100000) := by
      apply Finset.sum_le_sum
      intro j _
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (err j) (abs_nonneg _)
    _ < _ := by rw [← Finset.sum_mul]; linarith

theorem pair_contribution (s d : ℝ) (pos : 0 ≤ d)
    (local_bound : 1-((171:ℝ)^2-1)*d^2/12 ≤ s) (all_pairs : 2*s < 145/1000) :
    19/1000 < d := by
  by_contra! h
  nlinarith

theorem radius (x : ℝ) (h : x^2 ≤ 20) : 2*x ≤ 471*(19/1000) := by nlinarith

theorem sign_margin (c ε : ℝ) (hc : 268/10000 < c) (he : |ε| ≤ 471/100000) :
    22/1000 < c+ε ∧ -c+ε < -(22/1000) := by
  have b := abs_le.mp he
  constructor <;> linarith

theorem exponents :
    (45000:ℚ)*(22/1000)^2/2 = 1089/100 ∧
    (300000000:ℚ)*(32/100000)^2/2=384/25 := by norm_num

theorem degree : 2*(∑ i ∈ Finset.range 20, i) = 380 ∧ 3*380=(1140:ℕ) := by decide

end Turn480

#print axioms Turn480.moments
#print axioms Turn480.power_moment
#print axioms Turn480.invert
#print axioms Turn480.propagated
#print axioms Turn480.pair_contribution
#print axioms Turn480.radius
#print axioms Turn480.sign_margin
#print axioms Turn480.exponents
#print axioms Turn480.degree
