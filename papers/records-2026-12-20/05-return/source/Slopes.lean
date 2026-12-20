import Mathlib

/-! The physical identification of the two first derivatives with speeds
is made on paper. This file checks the compressed linear algebra, the
two signed speeds, and the drift including the third direction. -/
noncomputable section
namespace Delayed
open Matrix

/-- Embedding of the eigenspace at 1, using (0,1,1) without normalisation. -/
def embed : Matrix (Fin 3) (Fin 2) ℝ := !![1,0; 0,1; 0,1]
def project : Matrix (Fin 2) (Fin 3) ℝ := !![1,0,0; 0,1/2,1/2]
def base : Matrix (Fin 3) (Fin 3) ℝ := !![1,0,0; 0,0,1; 0,1,0]
def slope (j : ℝ) : Matrix (Fin 3) (Fin 3) ℝ := !![0,0,1;1,0,0;0,j,0]
def sub (j : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![0,1;1/2,j/2]

theorem pairing : project * embed = 1 ∧ base * embed = embed := by
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    norm_num [project,embed,base,Matrix.mul_apply,Fin.sum_univ_succ]

theorem compression (j : ℝ) : project * slope j * embed = sub j := by
  ext i k
  fin_cases i <;> fin_cases k <;>
    norm_num [project,embed,sub,slope,Matrix.mul_apply,Fin.sum_univ_succ]
  ring

theorem polynomial (j t : ℝ) :
    Matrix.det (t • (1 : Matrix (Fin 2) (Fin 2) ℝ) - sub j) =
      t^2 - (j/2)*t - 1/2 := by
  simp [Matrix.det_fin_two, sub]
  ring

theorem drift (j : ℝ) :
    Matrix.trace (sub j) = j/2 ∧ Matrix.trace (base.transpose * slope j) = j := by
  constructor <;> simp [Matrix.trace,sub,base,slope,Matrix.mul_apply,Fin.sum_univ_succ]

theorem reciprocal (t : ℝ) :
    Matrix.det (t • (1 : Matrix (Fin 2) (Fin 2) ℝ) - sub 0) = 0 ↔
    t = Real.sqrt 2 / 2 ∨ t = -Real.sqrt 2 / 2 := by
  rw [polynomial]
  have h : t^2 - 0/2*t - 1/2 =
      (t - Real.sqrt 2/2)*(t - -Real.sqrt 2/2) := by
    linear_combination (Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)) / 4
  rw [h, mul_eq_zero, sub_eq_zero, sub_eq_zero]

theorem biased (t : ℝ) :
    Matrix.det (t • (1 : Matrix (Fin 2) (Fin 2) ℝ) - sub 1) = 0 ↔
    t = 1 ∨ t = -(1/2:ℝ) := by
  rw [polynomial]
  have h : t^2 - 1/2*t - 1/2 = (t-1)*(t- -(1/2:ℝ)) := by ring
  rw [h,mul_eq_zero,sub_eq_zero,sub_eq_zero]

theorem all_slopes {m : ℝ} (hm : 2 ≤ m) (j : ℝ) (hj : |j| ≤ 1) :
    0 < j^2+4*m ∧ |j/m| ≤ 1/2 := by
  have mp : 0 < m := by linarith
  rw [abs_div, abs_of_pos mp, div_le_iff₀ mp]
  exact ⟨by positivity, by linarith⟩

#print axioms pairing
#print axioms compression
#print axioms polynomial
#print axioms drift
#print axioms reciprocal
#print axioms biased
#print axioms all_slopes
end Delayed
