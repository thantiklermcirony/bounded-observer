import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring

namespace Cycle481
open Matrix
open scoped Kronecker

variable {ι : Type*}
abbrev UnitMat (ι : Type*) := Matrix ι ι ℂ
abbrev Three (ι : Type*) := ι × ι × ι
abbrev Box (ι : Type*) := UnitMat (Three ι)

noncomputable def triple (a b c : UnitMat ι) : Box ι := a ⊗ₖ (b ⊗ₖ c)
noncomputable def rot (x : Box ι) : Box ι :=
  fun i j => x (i.2.1,i.2.2,i.1) j

theorem period (x : Box ι) : rot (rot (rot x))=x := rfl

variable [Fintype ι]

theorem left (x y : Box ι) : rot x * y = rot (x*y) := rfl

theorem right (a b c : UnitMat ι) (x : Box ι) :
    triple a b c * rot x = rot (triple b c a * x) := by
  ext i j
  change (triple a b c * rot x) i j = (triple b c a * x) (i.2.1,i.2.2,i.1) j
  rw [Matrix.mul_apply,Matrix.mul_apply]
  let e : Equiv.Perm (Three ι) :=
    ⟨fun k => (k.2.1,k.2.2,k.1),fun k => (k.2.2,k.1,k.2.1),fun _ => rfl,fun _ => rfl⟩
  refine Fintype.sum_equiv e _ _ ?_
  intro k
  change a i.1 k.1 * (b i.2.1 k.2.1 * c i.2.2 k.2.2) * x (e k) j =
    b i.2.1 k.2.1 * (c i.2.2 k.2.2 * a i.1 k.1) * x (e k) j
  ring

theorem product (a b c d e f : UnitMat ι) :
    triple a b c * triple d e f = triple (a*d) (b*e) (c*f) := by
  simp only [triple,Matrix.mul_kronecker_mul]

theorem plain (a b c : UnitMat ι) :
    (triple a b c).trace = a.trace * b.trace * c.trace := by
  simp only [triple,Matrix.trace_kronecker,mul_assoc]

theorem backward (a b c : UnitMat ι) :
    (rot (rot (triple a b c))).trace = (a*b*c).trace := by
  rw [Matrix.trace_mul_cycle, Matrix.trace_mul_cycle]
  change (∑ i : Three ι, a i.2.2 i.1 * (b i.1 i.2.1 * c i.2.1 i.2.2)) =
    ∑ j, (b*c*a) j j
  rw [Fintype.sum_prod_type]
  simp only [Fintype.sum_prod_type,Matrix.mul_apply,Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ =>
    Finset.sum_congr rfl fun k _ => ?_
  ring

theorem forward (a b c : UnitMat ι) :
    (rot (triple a b c)).trace = (a*c*b).trace := by
  rw [Matrix.trace_mul_cycle, Matrix.trace_mul_cycle]
  change (∑ i : Three ι, a i.2.1 i.1 * (b i.2.2 i.2.1 * c i.1 i.2.2)) =
    ∑ j, (c*b*a) j j
  simp only [Fintype.sum_prod_type,Matrix.mul_apply,Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
  ring

theorem rotated (a b c d e f : UnitMat ι) :
    (rot (triple a b c) * rot (triple d e f)).trace =
    ((b*d)*(c*e)*(a*f)).trace := by
  rw [left,right,product,backward]

theorem measure (a b c : UnitMat ι) :
    (rot (triple a b c)ᴴ * rot (triple a b c)).trace =
    star ((aᴴ * b) * (cᴴ * a) * (bᴴ * c)).trace := by
  rw [show (triple a b c)ᴴ = triple aᴴ bᴴ cᴴ by
    simp only [triple,Matrix.conjTranspose_kronecker],rotated]
  rw [← Matrix.trace_conjTranspose]
  simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  rw [← mul_assoc (cᴴ * b) (aᴴ * c) (bᴴ * a),
    Matrix.trace_mul_cycle (cᴴ * b) (aᴴ * c) (bᴴ * a)]

end Cycle481

#print axioms Cycle481.period
#print axioms Cycle481.left
#print axioms Cycle481.right
#print axioms Cycle481.product
#print axioms Cycle481.plain
#print axioms Cycle481.backward
#print axioms Cycle481.forward
#print axioms Cycle481.rotated
#print axioms Cycle481.measure
