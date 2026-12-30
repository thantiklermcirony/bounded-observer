import InsideKernel.Law

open Matrix InsideKernel.Reconstruction
open scoped Matrix ComplexOrder

namespace Nest417

variable {ι : Type*} [Fintype ι]

theorem defect (P Q : Matrix ι ι ℂ)
    (p : Pᴴ = P) (q : Qᴴ = Q) (p2 : P * P = P) (q2 : Q * Q = Q) :
    trace ((Q-P*Q)ᴴ*(Q-P*Q)) = trace Q - trace (P*Q) := by
  have h : trace (Q*P*Q) = trace (P*Q) := by
    rw [Matrix.trace_mul_cycle, q2, Matrix.trace_mul_comm]
  rw [conjTranspose_sub, conjTranspose_mul, p, q]
  rw [sub_mul, mul_sub, mul_sub, q2, ← mul_assoc Q P Q, ← mul_assoc (Q*P) P Q,
    mul_assoc Q P P, p2, sub_self, sub_zero, trace_sub, h]

theorem nested (P Q : Matrix ι ι ℂ)
    (p : Pᴴ = P) (q : Qᴴ = Q) (p2 : P * P = P) (q2 : Q * Q = Q) :
    trace (P*Q) = trace Q ↔ P*Q = Q := by
  rw [eq_comm, ← sub_eq_zero, ← defect P Q p q p2 q2,
    Matrix.trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero, eq_comm]

theorem collapse (P Q : Matrix ι ι ℂ)
    (p : Pᴴ = P) (q : Qᴴ = Q) (p2 : P * P = P) (q2 : Q * Q = Q)
    (inc : P*Q = Q) (same : trace Q = trace P) : Q = P := by
  have rev : Q*P = P := (nested Q P q p q2 p2).mp (by
    rw [Matrix.trace_mul_comm, inc, same])
  have t := congrArg Matrix.conjTranspose inc
  rw [conjTranspose_mul, p, q, rev] at t
  exact t.symm

variable {M : Type*} [Monoid M] [StarMul M]

theorem projected {n : ℕ} (Q : QuantumWeb M n) (x : M) (h : star x * x = x) :
    (Q.act x)ᴴ = Q.act x ∧ Q.act x * Q.act x = Q.act x := by
  have hx := congrArg star h
  rw [star_mul, star_star, h] at hx
  have hx' : x*x = x := by rw [← hx] at h; exact h
  rw [← Q.echo, ← map_mul, hx', ← hx]
  exact ⟨rfl,rfl⟩

theorem oneLawNesting (W : M → ℂ) (law : Law W) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), (∀ g, trace (Q.act g) = W g) ∧
      ∀ x y : M, star x*x=x → star y*y=y →
        (∃ m : ℕ, W y = m) ∧
        (W (x*y) = W y ↔ Q.act x * Q.act y = Q.act y) ∧
        (W (x*y) = W y → W y = W x → Q.act y = Q.act x) := by
  obtain ⟨n,Q,hw⟩ := (one_law_iff_quantum W).mp law
  refine ⟨n,Q,hw,?_⟩
  intro x y hx hy
  obtain ⟨px,p2⟩ := projected Q x hx
  obtain ⟨qy,q2⟩ := projected Q y hy
  refine ⟨law.share_whole hy, ?_⟩
  rw [← hw, ← hw, ← hw, map_mul]
  have h := nested _ _ px qy p2 q2
  exact ⟨h, fun t same => collapse _ _ px qy p2 q2 (h.mp t) same⟩

end Nest417

#print axioms Nest417.defect
#print axioms Nest417.nested
#print axioms Nest417.collapse
#print axioms Nest417.projected
#print axioms Nest417.oneLawNesting
