import Mathlib
noncomputable section
open NormedSpace
namespace Clockwork

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V] [CompleteSpace V]

abbrev Op (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℂ V] := V →L[ℂ] V

/-- D applies the prefix selected by the hand. H and G are the coupled
and empty-clock generators on the same space. -/
theorem coupled (D H G : Op V) (h : H * D = D * G) (z : ℂ) :
    exp (z • H) * D = D * exp (z • G) := by
  have k : SemiconjBy D (z • G) (z • H) := by
    unfold SemiconjBy
    rw [mul_smul_comm,smul_mul_assoc,h]
  let _ : NormedAlgebra ℚ (Op V) := .restrictScalars ℚ ℂ (Op V)
  exact Eq.symm k.exp_right

/-- On a clock layer the whole vector is the same prefix times one scalar.
The clock's timing law is arbitrary. -/
theorem read (D H G P : Op V) (h : H * D = D * G)
    (comm : P*D = D*P) (v w : V) (z a : ℂ)
    (init : D v = v) (free : P (exp (z • G) v) = a • w) :
    P (exp (z • H) v) = a • D w := by
  have q := DFunLike.congr_fun (coupled D H G h z) v
  have t := DFunLike.congr_fun comm (exp (z • G) v)
  change exp (z • H) (D v) = D (exp (z • G) v) at q
  change P (D (exp (z • G) v)) = D (P (exp (z • G) v)) at t
  rw [init] at q
  rw [q,t,free,map_smul]

omit [CompleteSpace V] in
theorem conditional (R : Op V) (w : V) (a : ℂ) (h : a ≠ 0) :
    ‖R (a • w)‖^2 / ‖a • w‖^2 = ‖R w‖^2 / ‖w‖^2 := by
  rw [map_smul,norm_smul,norm_smul,mul_pow,mul_pow]
  exact mul_div_mul_left _ _ (pow_ne_zero 2 (norm_ne_zero_iff.mpr h))

omit [CompleteSpace V] in
theorem keeps (R U : Op V) (comm : R*U = U*R)
    (norm : ∀ v, ‖U v‖ = ‖v‖) (v : V) : ‖R (U v)‖^2 = ‖R v‖^2 := by
  have e := DFunLike.congr_fun comm v
  change R (U v) = U (R v) at e
  rw [e,norm]

end Clockwork

#print axioms Clockwork.coupled
#print axioms Clockwork.read
#print axioms Clockwork.conditional
#print axioms Clockwork.keeps
