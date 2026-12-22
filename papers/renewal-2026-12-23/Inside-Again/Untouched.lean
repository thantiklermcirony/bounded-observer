import Mathlib
namespace Untouched
open Matrix
open scoped ComplexOrder
variable {S A : Type*} [Fintype S] [DecidableEq S] [Fintype A]
local notation "M" => Matrix S S ℂ

theorem expand (X L : M) (h : Xᴴ=X) :
    (L*X-X*L)*(L*X-X*L)ᴴ =
    L*(X*X)*Lᴴ - (L*X*Lᴴ)*X - X*(L*X*Lᴴ) + X*(L*Lᴴ)*X := by
  rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_mul,h]
  noncomm_ring

theorem variance (X : M) (K : A → M) (h : Xᴴ=X)
    (unital : ∑ i, K i * (K i)ᴴ = 1)
    (fixed : ∑ i, K i * X * (K i)ᴴ = X) :
    ∑ i, (K i*X-X*K i)*(K i*X-X*K i)ᴴ =
      (∑ i, K i*(X*X)*(K i)ᴴ) - X*X := by
  simp_rw [expand X _ h, Finset.sum_add_distrib,Finset.sum_sub_distrib,
    ←Finset.sum_mul, ←Finset.mul_sum, fixed,unital]
  simp

theorem invariantTrace (B : M) (K : A → M)
    (tp : ∑ i, (K i)ᴴ*K i=1) :
    trace (∑ i, K i*B*(K i)ᴴ)=trace B := by
  rw [trace_sum]
  have e : ∀ i, trace (K i*B*(K i)ᴴ)=trace ((K i)ᴴ*K i*B) := fun i => trace_mul_cycle _ _ _
  simp_rw [e]
  rw [←trace_sum,←Finset.sum_mul,tp,one_mul]

omit [DecidableEq S] in
theorem nonneg (B : M) : 0 ≤ trace (B*Bᴴ) := by
  unfold trace
  apply Finset.sum_nonneg;intro i _
  rw [diag_apply,Matrix.mul_apply]
  apply Finset.sum_nonneg;intro j _
  rw [conjTranspose_apply]
  exact mul_star_self_nonneg _

theorem commute (X : M) (K : A → M) (h : Xᴴ=X)
    (tp : ∑ i, (K i)ᴴ*K i=1)
    (unital : ∑ i, K i * (K i)ᴴ = 1)
    (fixed : ∑ i, K i * X * (K i)ᴴ = X) (j : A) :
    K j*X=X*K j := by
  have e := congrArg Matrix.trace (variance X K h unital fixed)
  rw [trace_sub,invariantTrace _ K tp,sub_self,trace_sum] at e
  have z := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => nonneg (K i*X-X*K i))).mp e j
      (Finset.mem_univ _)
  exact sub_eq_zero.mp (trace_mul_conjTranspose_self_eq_zero_iff.mp z)

theorem fromEnsemble (K : A → M) {D : Type*} [Fintype D] (X : D → M)
    (total : ∑ d, X d = 1) (fixed : ∀ d, ∑ i, K i*X d*(K i)ᴴ=X d) :
    ∑ i, K i * (K i)ᴴ=1 := by
  have e := Finset.sum_congr (s₁:=Finset.univ) rfl (fun d _ => fixed d)
  rw [Finset.sum_comm] at e
  simp_rw [←Finset.sum_mul,←Finset.mul_sum,total,mul_one] at e
  exact e

end Untouched

#print axioms Untouched.expand
#print axioms Untouched.variance
#print axioms Untouched.invariantTrace
#print axioms Untouched.nonneg
#print axioms Untouched.commute
#print axioms Untouched.fromEnsemble
