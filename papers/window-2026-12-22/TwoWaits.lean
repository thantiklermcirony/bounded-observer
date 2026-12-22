import SwapTest
import Mathlib.Topology.Instances.AddCircle.DenseSubgroup
noncomputable section
open Matrix ExchangeCut LocalSwap
open scoped Kronecker
namespace TwoWaits

variable {A B : Type*} [DecidableEq A] [DecidableEq B] [Fintype A] [Fintype B]
  {V : ℝ → Sq (A × B)} {Z W : Sq (A × B)}

structure Motion (V : ℝ → Sq (A × B)) : Prop where
  zero : V 0 = 1
  add : ∀ s t, V (s+t) = V s * V t
  unit : ∀ t, V t ∈ unitaryGroup (A × B) ℂ
  regular : Continuous V

theorem inverse (g : Motion V) (t : ℝ) : V (-t) = (V t)ᴴ := by
  have a := mem_unitaryGroup_iff'.mp (g.unit t)
  rw [star_eq_conjTranspose] at a
  rw [← Matrix.one_mul (V (-t)),← a,Matrix.mul_assoc,← g.add,add_neg_cancel,g.zero,Matrix.mul_one]

def times (g : Motion V) : AddSubgroup ℝ where
  carrier := {t | ExchangeCut.split (V t)}
  zero_mem' := ⟨1,1,g.zero.trans one_kronecker_one.symm⟩
  add_mem' := by
    rintro t s ⟨L,R,l⟩ ⟨P,Q,m⟩
    exact ⟨L*P,R*Q,by rw [g.add,l,m,mul_kronecker_mul]⟩
  neg_mem' := by
    rintro t ⟨L,R,l⟩
    exact ⟨Lᴴ,Rᴴ,by rw [inverse g,l,conjTranspose_kronecker]⟩

theorem closed (g : Motion V) : IsClosed (times g : Set ℝ) := by
  have e : (times g : Set ℝ) =
      {t | exchange A B * (V t ⊗ₖ V t) = (V t ⊗ₖ V t) * exchange A B} := by
    ext t
    exact (cut _).symm
  have h : Continuous (fun t => V t ⊗ₖ V t) := by
    apply continuous_matrix
    rintro ⟨i,k⟩ ⟨j,l⟩
    simp only [kronecker_apply]
    have y := g.regular
    fun_prop
  rw [e]
  exact isClosed_eq (continuous_const.mul h) (h.mul continuous_const)

theorem global (g : Motion V) {a b : ℝ} (irr : Irrational (a/b))
    (x : ExchangeCut.split (V a)) (y : ExchangeCut.split (V b)) :
    ∀ t, ExchangeCut.split (V t) := by
  have u : AddSubgroup.closure {a,b} ≤ times g := by
    rw [AddSubgroup.closure_le,Set.pair_subset_iff]
    exact ⟨x,y⟩
  have d : Dense (times g : Set ℝ) :=
    (dense_addSubgroupClosure_pair_iff.mpr irr).mono u
  intro t
  exact (closed g).closure_subset (d t)

theorem two (g : Motion V) (inv : Z*W=1) (one : (Z*Zᴴ).trace=1)
    {a b : ℝ} (irr : Irrational (a/b)) :
    ((singleCopy (Z*Zᴴ) (V a)).re = 1 ∧ (singleCopy (Z*Zᴴ) (V b)).re = 1) ↔
      ∀ t, ExchangeCut.split (V t) := by
  rw [SwapTest.localCriterion inv one (g.unit a),SwapTest.localCriterion inv one (g.unit b)]
  exact ⟨fun ⟨x,y⟩ => global g irr x y,fun h => ⟨h a,h b⟩⟩

end TwoWaits

#print axioms TwoWaits.inverse
#print axioms TwoWaits.closed
#print axioms TwoWaits.global
#print axioms TwoWaits.two
