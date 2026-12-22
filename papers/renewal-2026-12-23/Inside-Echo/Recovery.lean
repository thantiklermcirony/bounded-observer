import Mathlib
import Noise

namespace Recovery

/-! K = i times the observable addressed by the pulse. Randomising its sign and
    multiplying the answer by that sign isolates the commutator. -/
theorem difference {R : Type*} [Ring R] (K A : R) :
    (1+K)*A*(1-K) - (1-K)*A*(1+K) = (K*A-A*K)+(K*A-A*K) := by
  noncomm_ring

theorem randomWrite {R : Type*} [Ring R] (K A : R) (k : K*K= -1) :
    (1+K)*(1+A)*(1-K) + (1-K)*(1-A)*(1+K) =
      (1+1)+(1+1) + ((K*A-A*K)+(K*A-A*K)) := by
  calc
    _ = (1-K*K)+(1-K*K)+((K*A-A*K)+(K*A-A*K)) := by noncomm_ring
    _ = _ := by rw [k,sub_neg_eq_add]

open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A,C are the initial and returning signs, P is dephasing at the midpoint.
L,T are the signed write and read vectors. The last hypotheses spell out what
must be checked about the instrument before using the bound. -/
theorem oneCycle (A C L T : E) (P : E →ₗ[ℝ] E)
    (unitA : ‖A‖ = 1) (unitC : ‖C‖ = 1)
    (proj : ‖P (A+C)‖ ≤ ‖A+C‖) (mirror : ‖P C‖ = ‖P A‖)
    (split : ‖L‖^2 + ‖P A‖^2 = 1) (invariant : ‖T‖ = ‖L‖)
    (pulse : ‖T-L‖ ≤ 2*‖A+C‖) :
    1 - (5*(1+⟪A,C⟫)-⟪P A,P C⟫)/2 ≤ (1+⟪L,T⟫)/2 := by
  have base : ‖A+C‖^2 = 2*(1+⟪A,C⟫) := by
    rw [norm_add_sq_real,unitA,unitC]
    ring
  have val := pow_le_pow_left₀ (norm_nonneg _) proj 2
  rw [map_add,norm_add_sq_real,base,mirror] at val
  have gap := pow_le_pow_left₀ (norm_nonneg _) pulse 2
  rw [mul_pow, base] at gap
  have expansion := norm_sub_sq_real T L
  rw [invariant,real_inner_comm L T] at expansion
  linarith

theorem shifted (c signal p : ℝ) (h : 1-(5*(1+c)-signal)/2 ≤ p)
    (eta q : ℝ) (a : c ≤ -1+eta) (b : -q ≤ signal) :
    1 - (5*eta+q)/2 ≤ p := by linarith

theorem readGuarantee (c signal p : ℝ) (h : 1-(5*(1+c)-signal)/2 ≤ p)
    (a : c ≤ -999/1000) (b : -5/1000 ≤ signal) : 995/1000 ≤ p := by
  linarith

end Recovery

#print axioms Recovery.difference
#print axioms Recovery.randomWrite
#print axioms Recovery.oneCycle
#print axioms Recovery.shifted
#print axioms Recovery.readGuarantee
