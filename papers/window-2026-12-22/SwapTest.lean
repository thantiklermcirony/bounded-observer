import LocalSwap
noncomputable section
open Matrix ExchangeCut LocalSwap
open scoped Kronecker ComplexOrder
namespace SwapTest

variable {I : Type*} [Fintype I] [DecidableEq I]

theorem faithful {Z W T : Sq I} (inv : Z*W=1) (unit : Tᴴ*T=1) (one : (Z*Zᴴ).trace=1) :
    ((Z*Zᴴ*T).trace).re = 1 ↔ T = 1 := by
  constructor
  · intro a
    have x : (Zᴴ*Z).trace = 1 := by rw [trace_mul_comm,one]
    have l : (Zᴴ * (T * Z)).trace.re = 1 := by
      rw [← Matrix.mul_assoc,trace_mul_cycle]
      exact a
    have e : ((T*Z-Z)ᴴ * (T*Z-Z)).trace = 0 := by
      rw [conjTranspose_sub,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,
        trace_sub,trace_sub,trace_sub,conjTranspose_mul,Matrix.mul_assoc,
        ← Matrix.mul_assoc Tᴴ T,unit,Matrix.one_mul,x]
      have m := trace_conjTranspose (Zᴴ*(T*Z))
      rw [conjTranspose_mul,conjTranspose_mul,conjTranspose_conjTranspose] at m
      rw [m]
      apply Complex.ext <;> simp [l]
    have g := sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp e)
    rw [← Matrix.mul_one T,← inv,← Matrix.mul_assoc,g]
  · rintro rfl
    rw [Matrix.mul_one,one,Complex.one_re]

theorem flipTest {Z W U S : Sq I} (inv : Z*W=1) (one : (Z*Zᴴ).trace=1)
    (u : U ∈ unitaryGroup I ℂ) (v : Sᴴ=S) (w : S*S=1) :
    ((Z*Zᴴ*(S*flow U S)).trace).re = 1 ↔ flow U S = S := by
  have a := mem_unitaryGroup_iff.mp u
  have b := mem_unitaryGroup_iff'.mp u
  rw [star_eq_conjTranspose] at a b
  have e : (flow U S)ᴴ * flow U S = 1 := by
    simp only [flow,conjTranspose_mul,conjTranspose_conjTranspose,v]
    rw [Matrix.mul_assoc,Matrix.mul_assoc,Matrix.mul_assoc Uᴴ S U,← Matrix.mul_assoc U Uᴴ,a,
      Matrix.one_mul,← Matrix.mul_assoc S S,w,Matrix.one_mul,b]
  have j : (S*flow U S)ᴴ*(S*flow U S)=1 := by
    rw [conjTranspose_mul,v,Matrix.mul_assoc,← Matrix.mul_assoc S S,w,Matrix.one_mul,e]
  rw [faithful inv j one]
  constructor
  · intro h
    rw [← Matrix.one_mul (flow U S),← w,Matrix.mul_assoc,h,Matrix.mul_one]
  · intro h
    rw [h,w]

variable {A B : Type*} [DecidableEq A] [DecidableEq B] [Fintype A] [Fintype B]

theorem localCriterion {Z W V : Sq (A × B)} (inv : Z*W=1) (one : (Z*Zᴴ).trace=1)
    (v : V ∈ unitaryGroup (A × B) ℂ) :
    (singleCopy (Z*Zᴴ) V).re = 1 ↔ ExchangeCut.split V := by
  have u : V ⊗ₖ V ∈ unitaryGroup (Pair A B) ℂ := by
    rw [mem_unitaryGroup_iff,star_eq_conjTranspose,conjTranspose_kronecker,
      ← mul_kronecker_mul,← star_eq_conjTranspose,mem_unitaryGroup_iff.mp v,one_kronecker_one]
  have m : (Z ⊗ₖ Z) * (W ⊗ₖ W) = 1 := by
    rw [← mul_kronecker_mul,inv,one_kronecker_one]
  have n : ((Z ⊗ₖ Z) * (Z ⊗ₖ Z)ᴴ).trace=1 := by
    rw [conjTranspose_kronecker,← mul_kronecker_mul,trace_kronecker,one,one_mul]
  rw [← reconstruct,← factor V v,mul_kronecker_mul Z Zᴴ Z Zᴴ,← conjTranspose_kronecker]
  exact flipTest m n u ExchangeCut.herm ExchangeCut.twice

end SwapTest

#print axioms SwapTest.faithful
#print axioms SwapTest.flipTest
#print axioms SwapTest.localCriterion
