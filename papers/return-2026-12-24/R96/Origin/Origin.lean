import InsideKernel.Law
namespace BO96.Origin
open InsideKernel.Reconstruction Matrix
variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

def Full (Q : QuantumWeb M n) : Prop :=
  ∀ A : Mat n, ∃ (k : ℕ) (a : Fin k → ℂ) (g : Fin k → M),
    A = ∑ i, a i • Q.act (g i)

theorem cyclic {Q : QuantumWeb M n} (span : Full Q)
    (F : Mat n →ₗ[ℂ] ℂ) (h : Law (fun g => F (Q.act g))) (A B : Mat n) :
    F (A*B) = F (B*A) := by
  have hh : ∀ g k, F (Q.act g * Q.act k) = F (Q.act k * Q.act g) := by
    intro g k
    simpa only [map_mul] using h.start g k
  have step (g : M) (T : Mat n) : F (Q.act g * T) = F (T * Q.act g) := by
    obtain ⟨r,a,f,rfl⟩ := span T
    simp only [Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul,
      map_sum, map_smul, hh g]
  obtain ⟨r,a,f,rfl⟩ := span A
  simp only [Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul,
    map_sum, map_smul, step]

theorem uniform [NeZero n] {Q : QuantumWeb M n} (span : Full Q)
    (F : Mat n →ₗ[ℂ] ℂ) (one : F 1 = (n:ℂ))
    (h : Law (fun g => F (Q.act g))) (i j : Fin n) :
    F (single i j 1) = if i=j then 1 else 0 := by
  have comm := cyclic span F h
  have diag (u v : Fin n) : F (single u u 1) = F (single v v 1) := by
    simpa using comm (single u v 1) (single v u 1)
  by_cases e : i = j
  · subst j
    rw [ite_eq_left rfl]
    have eq : ∑ k : Fin n, (single k k 1 : Mat n) = 1 := by
      ext a b
      by_cases he : a = b
      · subst b
        simp [Matrix.sum_apply, Matrix.single_apply]
      · simp [Matrix.sum_apply, he,
          show ∀ k, ¬ (k = a ∧ k = b) from fun k p => he (p.1.symm.trans p.2)]
    rw [← eq, map_sum] at one
    have res : (n:ℂ)*F (single i i 1) = n := by
      simpa only [fun k => diag k i, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul] using one
    exact mul_left_cancel₀ (NeZero.ne (n:ℂ)) (by rw [res, mul_one])
  · rw [ite_eq_right e]
    have key := comm (single i i 1) (single i j 1)
    have off : (single i j 1 : Mat n) * single i i 1 = 0 := by
      apply Matrix.single_mul_single_of_ne
      exact Ne.symm e
    simpa [off] using key


theorem unique [NeZero n] {Q : QuantumWeb M n} (span : Full Q)
    (F : Mat n →ₗ[ℂ] ℂ) (one : F 1 = (n:ℂ)) :
    Law (fun g => F (Q.act g)) ↔ ∀ A, F A = A.trace := by
  constructor
  · intro h A
    have eq : A = ∑ i, ∑ j, A i j • (single i j 1 : Mat n) := by
      simpa only [Matrix.smul_single, smul_eq_mul, mul_one] using (Matrix.matrix_eq_sum_single A)
    conv =>
      lhs
      rw [eq]
    simp only [map_sum, map_smul, uniform span F one h, Matrix.trace, Matrix.diag_apply, smul_eq_mul]
    simp
  · intro all
    simp only [all]
    exact Q.law

theorem calibrate [NeZero n] {Q : QuantumWeb M n} (span : Full Q)
    (F : Mat n →ₗ[ℂ] ℂ) (one : F 1 = (n:ℂ))
    (law : Law (fun g => F (Q.act g))) (X Y : Mat n) :
    F (X.conjTranspose * Y) = ∑ i, ∑ j, star (X j i) * Y j i := by
  rw [(unique span F one).mp law]
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]

#print axioms cyclic
#print axioms uniform
#print axioms unique
#print axioms calibrate
#print axioms InsideKernel.Reconstruction.one_law_iff_quantum
end BO96.Origin
