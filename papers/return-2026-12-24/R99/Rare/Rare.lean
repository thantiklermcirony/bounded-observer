import Bridge

namespace BO99.Rare
open Matrix InsideKernel.Reconstruction BO98.Certificate
noncomputable section

theorem null_readout (C : Four) (h : C.det = 0)
    (cal : (C.submatrix Fin.succ Fin.succ).det ≠ 0)
    (control : ∀ i : Fin 3, C i.succ 0 = 0) : C 0 0 = 0 := by
  rw [Matrix.det_succ_column_zero, Fin.sum_univ_succ] at h
  simpa [control,cal] using h

variable {I J S T : Type*} [Fintype I] [Fintype J] [Fintype S] [Fintype T]
variable {D : Type*} [Monoid D] [StarMul D] {W : D → ℂ}
theorem conditional_limit (hw : Law W) (hd : W 1=2)
    (s : I → S → D) (m : J → T → D)
    (hn : ∀ i, ∑ a, W (star (s i a)*s i a)=1)
    (r : Fin 4 → I → ℂ) (c : Fin 4 → J → ℂ) (hr : ∀ i, ∑ a, r i a=0)
    (C : Four) (fit : ∀ i j, C i j = ∑ a, ∑ b, r i a * (c j b *
       ∑ u, ∑ v, W (star (m b v*s a u)*(m b v*s a u))))
    (cal : (C.submatrix Fin.succ Fin.succ).det ≠ 0)
    (control : ∀ i : Fin 3, C i.succ 0 = 0) : C 0 0 = 0 := by
  obtain ⟨P,E,hp,he⟩ := BO98.Bridge.table hw hd s m hn
  let A := fun i => ∑ a, r i a • P a
  let B := fun j => ∑ b, c j b • E b
  have ha : ∀ i, trace (A i)=0 := by
    intro i
    simp only [A,trace_sum,trace_smul,hp,smul_eq_mul,mul_one,hr]
  apply null_readout C _ cal control
  have eq : C = Matrix.of (fun i j => trace (A i * B j)) := by
    ext i j : 1
    change C i j = trace (A i * B j)
    unfold A B
    rw [Finset.sum_mul,trace_sum]
    simp_rw [Finset.mul_sum, trace_sum, Matrix.smul_mul, Matrix.mul_smul, trace_smul, smul_eq_mul, he]
    exact fit i j
  rw [eq]
  exact zeroDet A B ha

theorem calibration (x : ℝ)
    (ineq : (846/1000 : ℝ)*x ≤ 48/1000 + Real.sqrt (70/4096) * Real.sqrt (1 + x^2)) :
    x < 22/100 := by
  by_contra! h
  have a : 0 < 846/1000*x - 48/1000 := by linarith
  have b : (846/1000*x - 48/1000)^2 ≤ (Real.sqrt (70/4096) * Real.sqrt (1 + x^2))^2 :=
    pow_le_pow_left₀ a.le (by linarith) 2
  rw [mul_pow,Real.sq_sqrt (by norm_num),Real.sq_sqrt (by positivity)] at b
  nlinarith [sq_nonneg (x-22/100)]

#print axioms null_readout
#print axioms conditional_limit
#print axioms calibration
end
end BO99.Rare
