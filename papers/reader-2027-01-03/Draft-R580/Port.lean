import Mathlib

/-! The algebraic implication behind the two-channel finite-grid test.
The field may in particular be the fraction field of the Laurent ring. -/
namespace TransferPort
open Matrix
variable {F : Type*} [Field F]
local notation "Mat" => Matrix (Fin 2) (Fin 2) F

theorem cayley (A : Mat) :
    A*A = trace A • A - det A • (1:Mat) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two, det_fin_two] <;>
    ring

theorem difference (W S K : Mat) (hw : W*K = K*S) :
    (trace W - trace S) • (W*K) = (det W - det S) • K := by
  have eq : W*W*K=K*(S*S) := by
    rw [mul_assoc, hw, ← mul_assoc, hw, mul_assoc]
  rw [cayley W, cayley S, sub_mul, mul_sub, smul_mul_assoc, smul_mul_assoc,
    mul_smul_comm, mul_smul_comm, one_mul, mul_one, ← hw] at eq
  rw [sub_smul, sub_smul]
  apply sub_eq_zero.mp
  rw [← sub_eq_zero.mpr eq]
  abel

theorem no_line (W K : Mat) (hk : K ≠ 0)
    (irr : ∀ c : F, c^2 - trace W*c + det W ≠ 0)
    (c : F) : W*K ≠ c • K := by
  intro h
  have t : (c^2 - trace W*c + det W) • K = 0 := by
    have e : W*(W*K)=(W*W)*K := (mul_assoc ..).symm
    rw [h, mul_smul_comm, h, cayley, sub_mul, smul_mul_assoc, h, smul_mul_assoc,
      one_mul, smul_smul, smul_smul] at e
    rw [add_smul,sub_smul,pow_two,e]
    abel
  exact (smul_eq_zero.mp t).elim (irr c) hk

theorem matched (W S K : Mat) (hk : K ≠ 0) (hw : W*K=K*S)
    (irr : ∀ c : F, c^2 - trace W*c + det W ≠ 0) :
    trace W = trace S ∧ det W = det S := by
  have e := difference W S K hw
  have t : trace W = trace S := by
    by_contra h
    have n := sub_ne_zero.mpr h
    apply no_line W K hk irr ((trace W - trace S)⁻¹ * (det W - det S))
    rw [mul_smul, ← e, inv_smul_smul₀ n]
  rw [t, sub_self, zero_smul] at e
  exact ⟨t,sub_eq_zero.mp ((smul_eq_zero.mp e.symm).resolve_right hk)⟩

theorem axis_grid {ι : Type*} [Fintype ι] (p : Polynomial F) (r m : ℕ)
    (f : ι → F) (distinct : Function.Injective f)
    (vanish : ∀ i, Polynomial.eval (f i) p = 0)
    (radius : p.natDegree ≤ 2 * (r+m)) (samples : 2 * (r+m) < Fintype.card ι) :
    p = 0 :=
  Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero p distinct vanish
    (lt_of_le_of_lt radius samples)

end TransferPort
#print axioms TransferPort.cayley
#print axioms TransferPort.difference
#print axioms TransferPort.no_line
#print axioms TransferPort.matched
#print axioms TransferPort.axis_grid
