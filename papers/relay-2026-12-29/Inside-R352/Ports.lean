import InsideKernel.Law
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
open Matrix InsideKernel.Reconstruction

/-! R352. Build the common Hilbert space for the short-time test from the
original law. The choice of operations is additional physical input. -/

namespace Ports352
noncomputable section
open scoped ComplexOrder
variable {M : Type*} [Monoid M] [StarMul M] {F : M → ℂ} {d : ℕ}

theorem rankOne {P : Matrix (Fin d) (Fin d) ℂ} (hi : P * P = P)
    (ht : P.trace = 1) : Module.finrank ℂ (LinearMap.range P.mulVecLin) = 1 := by
  have h : IsIdempotentElem P.mulVecLin := by
    change P.mulVecLin ∘ₗ P.mulVecLin = P.mulVecLin
    rw [← Matrix.mulVecLin_mul,hi]
  have e := (LinearMap.IsIdempotentElem.isProj_range P.mulVecLin h).trace
  rw [Matrix.trace_mulVecLin_eq,ht] at e
  apply (Nat.cast_inj (R:=ℂ)).mp
  simpa using e.symm

theorem preserve {U : Matrix (Fin d) (Fin d) ℂ}
    (h : (Uᴴ * U).trace = d)
    (k : ((Uᴴ * U)*(Uᴴ * U)).trace = d) : Uᴴ * U = 1 := by
  apply sub_eq_zero.mp
  apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
  rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_one,
      sub_mul,mul_sub,one_mul,mul_one,trace_sub,trace_sub,trace_sub,h,k,
      trace_one,Fintype.card_fin,sub_self]

def record (F : M → ℂ) (e u p : M) : ℂ :=
  F (star (p * u * e) * (p * u * e))

theorem reading (Q : QuantumWeb M d) (hQ : ∀ g, (Q.act g).trace = F g)
    (e u p : M) :
    record F e u p =
    ((Q.act p * Q.act u * Q.act e)ᴴ * (Q.act p * Q.act u * Q.act e)).trace := by
  unfold record
  rw [← hQ,map_mul,Q.echo,map_mul,map_mul]

theorem exclusive (Q : QuantumWeb M d) (hQ : ∀ g, (Q.act g).trace = F g)
    {e p : M} (quiet : record F e 1 p = 0) : Q.act p * Q.act e = 0 := by
  rw [reading Q hQ,map_one,mul_one] at quiet
  exact Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp quiet

theorem realize {I S : Type*} (h : Law F) (p : I → M) (u : S → ℝ → M)
    (symm : ∀ i, star (p i) = p i) (idem : ∀ i, p i * p i = p i)
    (one : ∀ i, F (p i) = 1)
    (apart : ∀ i j, i ≠ j → record F (p i) 1 (p j) = 0)
    (start : ∀ s, u s 0 = 1)
    (flow : ∀ s t r, u s (t+r) = u s t * u s r)
    (first : ∀ s t, F (star (u s t) * u s t) = F 1)
    (second : ∀ s t, F ((star (u s t) * u s t)*(star (u s t) * u s t)) = F 1) :
    ∃ n : ℕ, ∃ Q : QuantumWeb M n,
      (∀ g, (Q.act g).trace = F g) ∧ F 1 = n ∧
      (∀ i, (Q.act (p i))ᴴ = Q.act (p i) ∧ Q.act (p i) * Q.act (p i) = Q.act (p i) ∧
        Module.finrank ℂ (LinearMap.range (Q.act (p i)).mulVecLin) = 1) ∧
      (∀ i j, i ≠ j → Q.act (p j) * Q.act (p i) = 0) ∧
      (∀ s, Q.act (u s 0) = 1) ∧
      (∀ s t r, Q.act (u s (t+r)) = Q.act (u s t) * Q.act (u s r)) ∧
      (∀ s t, (Q.act (u s t))ᴴ * Q.act (u s t) = 1) ∧
      ∀ i j v, record F (p i) v (p j) =
        ((Q.act (p j) * Q.act v * Q.act (p i))ᴴ *
         (Q.act (p j) * Q.act v * Q.act (p i))).trace := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum F).mp h
  have count : F 1 = n := by rw [← hQ,map_one,trace_one,Fintype.card_fin]
  refine ⟨n,Q,hQ,count,?_,fun i j k => exclusive Q hQ (apart i j k),?_,?_,?_,
    fun i j v => reading Q hQ _ _ _⟩
  · intro i
    have hi : Q.act (p i) * Q.act (p i) = Q.act (p i) := by rw [← map_mul,idem]
    exact ⟨by rw [← Q.echo,symm],hi,rankOne hi ((hQ _).trans (one i))⟩
  · intro s; rw [start,map_one]
  · intro s t r; rw [flow,map_mul]
  · intro s t
    apply preserve
    · rw [← Q.echo,← map_mul,hQ,first,count]
    · rw [← Q.echo,← map_mul,← map_mul,hQ,second,count]

end
end Ports352
#print axioms Ports352.rankOne
#print axioms Ports352.preserve
#print axioms Ports352.reading
#print axioms Ports352.exclusive
#print axioms Ports352.realize
