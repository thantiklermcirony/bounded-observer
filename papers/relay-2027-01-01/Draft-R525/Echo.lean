import Balance

namespace Inside525.Echo

open Matrix Finset Inside525.Balance

variable {I A : Type*} [Fintype I] [Fintype A]
noncomputable def mass (X : Matrix I I ℂ) : ℝ := (X * Xᴴ).trace.re
noncomputable def total (B : A → Matrix I I ℂ) := ∑ i, mass (B i)
noncomputable def pool (B : A → Matrix I I ℂ) := ∑ i, ∑ j, mass (B i * (B j)ᴴ)
noncomputable def twice (B : A → Matrix I I ℂ) := ∑ i, mass (B i * B i)

theorem rotate (X Y : Matrix I I ℂ) :
    mass (X * Yᴴ) = ((Xᴴ * X) * (Yᴴ * Y)).trace.re := by
  unfold mass
  rw [conjTranspose_mul,conjTranspose_conjTranspose,
    Matrix.mul_assoc Xᴴ,trace_mul_comm Xᴴ]
  simp only [Matrix.mul_assoc]

theorem dominant (B : A → Matrix I I ℂ) (i : A) :
    mass (B i * B i) ≤ ∑ j, mass (B i * (B j)ᴴ) := by
  apply (noGain (B i)).trans
  exact single_le_sum (f := fun j => mass (B i * (B j)ᴴ))
    (fun j _ => square _) (mem_univ i)

theorem symmetry (B : A → Matrix I I ℂ) (h : pool B ≤ twice B) (i : A) :
    B i * (B i)ᴴ = (B i)ᴴ * B i := by
  have eq : twice B = pool B := le_antisymm (sum_le_sum fun j _ => dominant B j) h
  unfold twice pool at eq
  have same := (sum_eq_sum_iff_of_le (fun j _ => dominant B j)).mp eq i (mem_univ i)
  apply Inside525.Balance.normal
  change mass (B i * (B i)ᴴ) ≤ mass (B i * B i)
  rw [same]
  exact single_le_sum (f := fun j => mass (B i * (B j)ᴴ))
    (fun j _ => square _) (mem_univ i)

variable [DecidableEq I]

set_option maxHeartbeats 1000000

theorem residual (B : A → Matrix I I ℂ) :
    mass ((∑ i, (B i)ᴴ * B i) - 1) = pool B - total B - total B + Fintype.card I := by
  let S := ∑ i, (B i)ᴴ * B i
  have self : Sᴴ = S := by
    simp only [S,conjTranspose_sum,conjTranspose_mul,conjTranspose_conjTranspose]
  have hsq : (S*S).trace.re = pool B := by
    unfold S pool
    rw [Finset.sum_mul]
    simp only [Finset.mul_sum,trace_sum,Complex.re_sum,rotate]
  have htr : S.trace.re = total B := by
    simp only [S,total,mass,trace_sum,Complex.re_sum]
    exact sum_congr rfl (fun i _ => congrArg Complex.re (trace_mul_comm _ _))
  change ((S - 1) * (S - 1)ᴴ).trace.re = _
  rw [conjTranspose_sub,self,conjTranspose_one,sub_mul,mul_sub,one_mul,mul_one,
    trace_sub,trace_sub,trace_sub,Complex.sub_re,Complex.sub_re,Complex.sub_re,
    hsq,htr,trace_one,Complex.natCast_re]
  ring

theorem resolution (B : A → Matrix I I ℂ)
    (score : 2 * pool B + Fintype.card I ≤ 2 * total B + twice B) :
    (∑ i, (B i)ᴴ * B i) = 1 ∧ (∑ i, B i * (B i)ᴴ) = 1 := by
  have floor : twice B ≤ pool B := sum_le_sum (fun i _ => dominant B i)
  have pos : 0 ≤ mass ((∑ i, (B i)ᴴ * B i) - 1) := square _
  rw [residual] at pos
  have upper : pool B ≤ twice B := by linarith only [floor,pos,score]
  have incoming : (∑ i, (B i)ᴴ * B i) = 1 := by
    apply sub_eq_zero.mp
    apply Inside525.Balance.clear
    change mass ((∑ i, (B i)ᴴ * B i) - 1) ≤ 0
    rw [residual]
    linarith only [score,floor]
  exact ⟨incoming, (sum_congr rfl (fun i _ => symmetry B upper i)).trans incoming⟩

end Inside525.Echo

#print axioms Inside525.Echo.rotate
#print axioms Inside525.Echo.dominant
#print axioms Inside525.Echo.symmetry
#print axioms Inside525.Echo.residual
#print axioms Inside525.Echo.resolution
