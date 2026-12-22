import Sign
import Spectrum

noncomputable section
open scoped ComplexOrder
open Matrix Fresh InsideKernel.Reconstruction ObserverClosure Motion Return

namespace Visible

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
    {n : ℕ} {Q : QuantumWeb M n}

theorem saturated (A : Mat n) (hu : Aᴴ * A = 1) (a : ℂ)
    (ha : ‖a‖^2 = 1) (h : A.trace = a*n) : A = a • (1 : Mat n) := by
  have s : a * star a = 1 := by rw [Blind.sq,ha,Complex.ofReal_one]
  apply sub_eq_zero.mp
  rw [← Matrix.trace_conjTranspose_mul_self_eq_zero_iff,conjTranspose_sub,conjTranspose_smul,
    conjTranspose_one,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,hu,Matrix.smul_mul,
    Matrix.smul_mul,Matrix.mul_smul,Matrix.mul_one,Matrix.one_mul,Matrix.one_mul,
    trace_sub,trace_sub,trace_sub,trace_smul,trace_smul,trace_smul,trace_smul,
    trace_conjTranspose,h,star_mul,star_natCast,trace_one,Fintype.card_fin]
  simp only [smul_eq_mul]
  linear_combination - (n : ℂ) * s

theorem exists_loss (hn : 1 < n) (hQ : ∀ g, (Q.act g).trace = W g)
    (g : Pair n → M) (h : IsUnit (Matrix.of (fun i j => W (star (g i) * g j))))
    (u : ∀ i, star (g i) * g i = 1) : ∃ i, ‖unitReturn W (g i)‖^2 ≠ 1 := by
  by_contra! hall
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  have scalar (i : Pair n) : Q.act (g i) = unitReturn W (g i) • (1 : Mat n) := by
    apply saturated _ _ _ (hall i)
    · rw [hQ, unitReturn,dim_read Q hQ,div_mul_cancel₀ _ nz]
    · rw [← Q.echo,← map_mul,u,map_one]
  let a : Fin n := ⟨0, by omega⟩
  let b : Fin n := ⟨1, hn⟩
  have ne : a ≠ b := by simp [a,b]
  let S : Mat n := Matrix.single a b 1
  have m : S ∈ Submodule.span ℂ (Set.range (fun i => Q.act (g i))) := by
    rw [frame (by omega) hQ g h]
    trivial
  have van : S a b = 0 := by
    refine Submodule.span_induction (p := fun x _ => x a b = 0) ?_ ?_ ?_ ?_ m
    · rintro _ ⟨i,rfl⟩
      simp [scalar,ne]
    · rfl
    · intro x y _ _ c d
      simp [c,d]
    · intro r x _ c
      simp [c]
  simp [S] at van

end Visible

#print axioms Visible.saturated
#print axioms Visible.exists_loss
