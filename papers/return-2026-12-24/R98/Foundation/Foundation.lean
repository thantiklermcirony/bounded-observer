import InsideKernel.Law

namespace BO98.Foundation
open InsideKernel.Reconstruction Matrix
open scoped Matrix ComplexOrder
variable {M : Type*} [Monoid M] [StarMul M] {d : ℕ}
noncomputable section

def defect (W : M → ℂ) (x y : M) :=
  (W (star x*x)-W (star y*x))-(W (star x*y)-W (star y*y))

theorem measure {W : M → ℂ} {Q : QuantumWeb M d}
    (h : ∀ x, (Q.act x).trace=W x) (x y : M) :
    defect W x y =
    ((Q.act x-Q.act y)ᴴ*(Q.act x-Q.act y)).trace := by
  unfold defect
  simp only [← h, map_mul, Q.echo, conjTranspose_sub, Matrix.mul_sub,
    Matrix.sub_mul, Matrix.trace_sub]

theorem zero {W : M → ℂ} {Q : QuantumWeb M d}
    (h : ∀ x, (Q.act x).trace=W x) (x y : M) :
    defect W x y=0 ↔ Q.act x=Q.act y := by
  rw [measure h, trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero]

theorem compareOrders {W : M → ℂ} (h : Law W) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), (∀ g, (Q.act g).trace=W g) ∧
    ∀ x y, defect W (x*y) (y*x)=0 ↔ Commute (Q.act x) (Q.act y) := by
  obtain ⟨n,Q,r⟩ := (one_law_iff_quantum W).mp h
  refine ⟨n,Q,r,fun x y => ?_⟩
  rw [zero r, map_mul, map_mul]
  rfl

theorem echo {Q : QuantumWeb M d} {x : M} (h : star x*x=1) :
    (Q.act x)ᴴ*Q.act x=1 := by
  rw [← Q.echo, ← map_mul,h,map_one]

theorem outcome {W : M → ℂ} {Q : QuantumWeb M d}
    (h : ∀ x, (Q.act x).trace=W x) (s g m : M) :
    W (star (m*g*s)*(m*g*s)) =
    ((Q.act m)ᴴ*Q.act m*(Q.act g*(Q.act s*(Q.act s)ᴴ)*(Q.act g)ᴴ)).trace := by
  let B := Q.act g
  let C := Q.act s
  rw [← h, map_mul, Q.echo, map_mul, map_mul]
  simp only [conjTranspose_mul, Matrix.mul_assoc]
  rw [trace_mul_comm Cᴴ]
  simp only [Matrix.mul_assoc]
  rw [trace_mul_comm Bᴴ]
  simp only [Matrix.mul_assoc]
  rfl

#print axioms measure
#print axioms zero
#print axioms compareOrders
#print axioms echo
#print axioms outcome
end
end BO98.Foundation
