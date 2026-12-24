import Foundation

namespace BO98.Certificate
open InsideKernel.Reconstruction Matrix
noncomputable section

abbrev Two := Matrix (Fin 2) (Fin 2) ℂ
abbrev Four := Matrix (Fin 4) (Fin 4) ℂ

theorem spanThree (A B : Fin 4 → Two) (h : ∀ i, (A i).trace=0) :
    Through 3 (fun i j => trace (A i * B j)) := by
  refine ⟨fun i => ![A i 0 0, A i 0 1, A i 1 0],
    fun k j => ![B j 0 0-B j 1 1,B j 1 0,B j 0 1] k, ?_⟩
  intro i j
  have e := h i
  simp [Matrix.trace, Fin.sum_univ_succ] at e
  simp [Matrix.trace,Matrix.mul_apply, Fin.sum_univ_succ]
  linear_combination B j 1 1 * e

theorem zeroDet (A B : Fin 4 → Two) (h : ∀ i, (A i).trace=0) :
    (Matrix.of fun i j => trace (A i * B j)).det=0 := by
  exact (through_iff_windows.mp (spanThree A B h)) id id

def observed : Matrix (Fin 4) (Fin 4) ℝ :=
  !![573000,-2400,-2400,-1800;7500,-574200,8400,-3900;
     12000,-300,-571500,-9600;-130,2070,-1186,224970]

theorem gap (i : Fin 4) :
    (∑ j : Fin 4, |observed i j|)+4*54000 < 2*|observed i i| := by
  fin_cases i <;> norm_num [observed,Fin.sum_univ_succ]

theorem verifiedBox (C : Four) (h : ∀ i j, ‖C i j-(observed i j : ℂ)‖ ≤ 54000) :
    C.det ≠ 0 := by
  apply det_ne_zero_of_sum_row_lt_diag
  intro i
  have hd := norm_sub_norm_le (observed i i : ℂ) (C i i)
  rw [norm_sub_rev, Complex.norm_real, Real.norm_eq_abs] at hd
  have hb (j : Fin 4) : ‖C i j‖ ≤ |observed i j|+54000 := by
    have hh := norm_sub_norm_le (C i j) (observed i j : ℂ)
    rw [Complex.norm_real, Real.norm_eq_abs] at hh
    linarith [h i j]
  have hs := Finset.sum_le_sum (s:=Finset.univ.erase i) (fun j _ => hb j)
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.sum_erase_eq_sub (Finset.mem_univ i)] at hs
  have hc : (Finset.univ.erase i).card = 3 := by simp
  rw [hc,nsmul_eq_mul] at hs
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ i)] at hs ⊢
  norm_num at hs
  linarith [h i i, gap i]

theorem reject (A B : Fin 4 → Two) (h : ∀ i, (A i).trace=0) :
    ¬ ∀ i j, ‖trace (A i * B j)-(observed i j : ℂ)‖ ≤ 54000 := by
  intro fit
  exact verifiedBox (Matrix.of fun i j => trace (A i * B j)) fit (zeroDet A B h)

#print axioms spanThree
#print axioms zeroDet
#print axioms gap
#print axioms verifiedBox
#print axioms reject
end
end BO98.Certificate
