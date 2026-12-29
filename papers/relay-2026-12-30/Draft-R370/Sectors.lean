import Mathlib

/-!
R370. In finite complex dimension a trace-preserving Kraus family
with a positive definite stationary matrix cannot have a support
which is invariant in just one direction.
-/

namespace Sectors370
open Matrix Finset
open scoped ComplexOrder MatrixOrder

variable {d ι : Type*} [Fintype d] [DecidableEq d] [Fintype ι]

theorem faithful_trace {σ B : Matrix d d ℂ} (hs : σ.PosDef)
    (hz : (B * σ * Bᴴ).trace = 0) : B = 0 := by
  obtain ⟨Y,hY,rfl⟩ := CStarAlgebra.isStrictlyPositive_iff_eq_star_mul_self.mp
    hs.isStrictlyPositive
  have ht : ((Y * Bᴴ)ᴴ * (Y * Bᴴ)).trace = 0 := by
    rw [star_eq_conjTranspose] at hz
    rw [conjTranspose_mul,conjTranspose_conjTranspose]
    simpa only [Matrix.mul_assoc] using hz
  have he := trace_conjTranspose_mul_self_eq_zero_iff.mp ht
  have hb : Bᴴ = 0 := hY.mul_left_cancel (by simpa only [mul_zero] using he)
  simpa using congrArg Matrix.conjTranspose hb

theorem faithful_sum {σ : Matrix d d ℂ} (hs : σ.PosDef) (B : ι → Matrix d d ℂ)
    (hz : (∑ i, (B i * σ * (B i)ᴴ).trace) = 0) (i : ι) : B i = 0 := by
  apply faithful_trace hs
  have hn : ∀ j ∈ (univ : Finset ι), 0 ≤ (B j * σ * (B j)ᴴ).trace :=
    fun j _ => (hs.posSemidef.mul_mul_conjTranspose_same (B j)).trace_nonneg
  exact (sum_eq_zero_iff_of_nonneg hn).mp hz i (mem_univ _)

omit [DecidableEq d] in
theorem projected_square {P : Matrix d d ℂ} (hP : Pᴴ = P) (hp : P*P = P)
    (Z : Matrix d d ℂ) : (P*Z)ᴴ * (P*Z) = Zᴴ * P * Z := by
  rw [conjTranspose_mul,hP,Matrix.mul_assoc,← Matrix.mul_assoc P P Z,hp,
    ← Matrix.mul_assoc]

/-- The hypothesis removes the block QKP. Only the reverse block PKQ
can contribute to the loss in Q, where Q = I - P. -/
theorem block_loss {P K : Matrix d d ℂ} (hP : Pᴴ = P) (hp : P*P = P)
    (hin : K*P = P*K*P) :
    let Q := 1-P
    (P*(K*Q))ᴴ * (P*(K*Q)) = Q*(Kᴴ*K)*Q - Kᴴ*Q*K := by
  let Q := 1-P
  have hQ : Qᴴ = Q := by simp [Q,hP]
  have hq : Q*Q = Q := by
    unfold Q
    rw [mul_sub,mul_one,sub_mul,one_mul,hp,sub_self,sub_zero]
  have hkill : Q*K*P = 0 := by
    unfold Q
    rw [sub_mul,one_mul,sub_mul,← hin,sub_self]
  have hkeep : Q*(K*Q) = Q*K := by
    rw [← Matrix.mul_assoc]
    change Q*K*(1-P) = Q*K
    rw [mul_sub,mul_one,hkill,sub_zero]
  have hsum : P+Q = 1 := by unfold Q; abel
  change (P*(K*Q))ᴴ * (P*(K*Q)) = Q*(Kᴴ*K)*Q - Kᴴ*Q*K
  apply eq_sub_iff_add_eq.mpr
  calc
    _ = (K*Q)ᴴ*P*(K*Q) + (K*Q)ᴴ*Q*(K*Q) := by
      rw [projected_square hP hp,← projected_square hQ hq (K*Q),hkeep,
        projected_square hQ hq]
    _ = (K*Q)ᴴ*(P+Q)*(K*Q) := by rw [mul_add,add_mul]
    _ = _ := by rw [hsum,mul_one,conjTranspose_mul,hQ]; simp only [Matrix.mul_assoc]

theorem total_loss {P : Matrix d d ℂ} {K : ι → Matrix d d ℂ}
    (hP : Pᴴ = P) (hp : P*P = P) (hin : ∀ i, K i * P = P * K i * P)
    (tp : ∑ i, (K i)ᴴ * K i = 1) :
    let Q := 1-P
    (∑ i, (P*(K i*Q))ᴴ * (P*(K i*Q))) = Q - ∑ i, (K i)ᴴ * Q * K i := by
  dsimp only
  simp only [fun i => block_loss hP hp (hin i)]
  rw [sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum,tp,mul_one,
    mul_sub,mul_one,sub_mul,one_mul,hp,sub_self,sub_zero]

omit [DecidableEq d] in
theorem stationary_trace {σ : Matrix d d ℂ} {K : ι → Matrix d d ℂ}
    (fixed : ∑ i, K i * σ * (K i)ᴴ = σ) (Q : Matrix d d ℂ) :
    ((Q - ∑ i, (K i)ᴴ * Q * K i) * σ).trace = 0 := by
  rw [sub_mul,trace_sub,sub_eq_zero,Finset.sum_mul,trace_sum]
  calc
    _ = (Q * (∑ i, K i * σ * (K i)ᴴ)).trace := by rw [fixed]
    _ = _ := by
      rw [Finset.mul_sum,trace_sum]
      apply sum_congr rfl
      intro i _
      rw [← Matrix.mul_assoc Q,trace_mul_cycle]
      simp only [Matrix.mul_assoc]

/-- A positive definite fixed matrix, without any choice of normalization,
turns each invariant support into a reducing support for every Kraus operator. -/
theorem invariant_reduces {σ P : Matrix d d ℂ} {K : ι → Matrix d d ℂ}
    (hP : Pᴴ = P) (hp : P*P = P) (hin : ∀ i, K i * P = P * K i * P)
    (tp : ∑ i, (K i)ᴴ * K i = 1) (hs : σ.PosDef)
    (fixed : ∑ i, K i * σ * (K i)ᴴ = σ) (i : ι) :
    Commute (K i) P := by
  let B := fun j => P*(K j*(1-P))
  have hz : (∑ j, (B j * σ * (B j)ᴴ).trace) = 0 := by
    simp_rw [trace_mul_cycle (B _) σ]
    rw [← trace_sum,← Finset.sum_mul]
    unfold B
    rw [total_loss hP hp hin tp]
    exact stationary_trace fixed _
  have hb := faithful_sum hs B hz i
  unfold B at hb
  rw [← Matrix.mul_assoc,mul_sub,mul_one,sub_eq_zero] at hb
  exact (hin i).trans hb.symm

#print axioms faithful_trace
#print axioms faithful_sum
#print axioms projected_square
#print axioms block_loss
#print axioms total_loss
#print axioms stationary_trace
#print axioms invariant_reduces

end Sectors370
