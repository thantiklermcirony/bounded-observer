import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Ring.GeomSum

namespace Inside523.Device

open Polynomial Matrix

variable {K ι : Type*} [Field K] [Fintype ι] [DecidableEq ι]

/-- Takes a matrix power identity to polynomial divisibility. -/
theorem factor (M : Matrix ι ι K) (n : ℕ) (a : K) (eq : M^n = Matrix.scalar ι a) :
    M.charpoly ∣ (X^n - C a)^Fintype.card ι := by
  have ringMap : (C : K →+* K[X]).mapMatrix (Matrix.scalar ι a) = Matrix.scalar ι (C a) := by
    ext i j
    by_cases e : i = j <;> simp [e,Matrix.scalar_apply]
  have sub := (Matrix.scalar_commute (X : K[X]) (Commute.all X) ((C : K →+* K[X]).mapMatrix M)).sub_dvd_pow_sub_pow n
  rw [← map_pow,← map_pow, eq,ringMap,← map_sub] at sub
  obtain ⟨Y,hy⟩ := sub
  refine ⟨Y.det, ?_⟩
  unfold Matrix.charpoly Matrix.charmatrix
  rw [← Matrix.det_mul,← hy,Matrix.scalar_apply,Matrix.det_diagonal, Finset.prod_const,Finset.card_univ]

theorem budget [Nonempty ι] (M : Matrix ι ι K) (q : ℕ) (big : 1 < q)
    (sparse : ∃ f, expand K q f = M.charpoly) :
    q ∣ Fintype.card ι ∧ M.trace = 0 := by
  obtain ⟨f,hf⟩ := sparse
  have d : q ∣ Fintype.card ι := by
    rw [← M.charpoly_natDegree_eq_dim,← hf,natDegree_expand]
    exact dvd_mul_left _ _
  have small : ¬ q ∣ Fintype.card ι - 1 := by
    intro h
    have pos := Fintype.card_pos (α := ι)
    have h1 : q ∣ 1 := by
      have hd := Nat.dvd_sub d h
      rwa [show Fintype.card ι - (Fintype.card ι - 1) = 1 by omega] at hd
    have := Nat.le_of_dvd (by decide : 0 < 1) h1
    omega
  refine ⟨d, ?_⟩
  rw [M.trace_eq_neg_charpoly_coeff, ← hf, coeff_expand (by omega), ite_eq_right small,neg_zero]

end Inside523.Device

#print axioms Inside523.Device.factor
#print axioms Inside523.Device.budget
