import Surface
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Plane219

noncomputable section
open Surface219

-- Evolution of the time derivatives of the spatial generating function
-- at one real covector. First two entries are position and velocity.
structure State (ι : Type) where
  u : ℝ
  du : ℝ
  y : ι → ℝ
  dy : ι → ℝ

structure PairState where
  u : ℝ
  du : ℝ
  y : ℝ
  dy : ℝ

variable {ι : Type} [Fintype ι]

def lift (w : ι → ℝ) (x : PairState) : State ι :=
  ⟨x.u,x.du,fun i => w i*x.y,fun i => w i*x.dy⟩

def pair (c d g A B m : ℝ) (x : PairState) : PairState :=
  ⟨x.du,c*x.u+d*x.du+g*x.y,x.dy,g*x.u+A*x.dy+(B-m)*x.y⟩

def full (c d g : ℝ) (w a b : ι → ℝ) (H : ι → ι → ℝ) (x : State ι) : State ι :=
  ⟨x.du,c*x.u+d*x.du+g*∑ i, w i*x.y i,x.dy,
    fun i => g*w i*x.u+a i*x.dy i+b i*x.y i-∑ j, H i j*x.y j⟩

theorem step {w a b : ι → ℝ} {H : ι → ι → ℝ} {A B m : ℝ}
    (unit : ∑ i, (w i)^2=1)
    (geom : ∀ i, w i ≠ 0 → a i=A ∧ b i=B)
    (mass : ∀ i, ∑ j, H i j*w j=m*w i)
    (c d g : ℝ) (x : PairState) :
    full c d g w a b H (lift w x)=lift w (pair c d g A B m x) := by
  have hu : ∑ i, w i * (w i * x.y)=x.y := by
    simp_rw [← mul_assoc, ← sq]
    rw [← Finset.sum_mul,unit,one_mul]
  have hm : ∀ i, ∑ j, H i j * (w j * x.y)=m*w i*x.y := by
    intro i
    simp_rw [← mul_assoc]
    rw [← Finset.sum_mul,mass]
  dsimp [full,lift,pair]
  rw [hu]
  congr 1
  funext i
  rw [hm]
  by_cases h : w i=0
  · simp [h]
  · rw [(geom i h).1,(geom i h).2]
    ring

-- Assuming the two positivity tests in Shape.md, no further power of
-- the generator can reveal the extra coordinates via the visible port.
theorem every_order {w a b E l r : ι → ℝ} {H : ι → ι → ℝ} {A B m : ℝ}
    (unit : ∑ i, (w i)^2=1)
    (pos : ∀ i, 0 ≤ E i) (rigid : ∀ i, E i=0 → a i=A ∧ b i=B)
    (test : ∑ i, (w i)^2*E i=0)
    (width : ∀ i, 0 < r i)
    (test8 : ∑ i, ((∑ j, H i j*w j)-m*w i)^2*(ray (l i) (r i) 8/(2*r i))=0)
    (c d g : ℝ) (x : PairState) (n : ℕ) :
    (full c d g w a b H)^[n] (lift w x) = lift w ((pair c d g A B m)^[n] x) := by
  have geom : ∀ i, w i ≠ 0 → a i=A ∧ b i=B := by
    intro i hw
    exact rigid i (supported Finset.univ w E (fun j _ => pos j) test i (Finset.mem_univ i) hw)
  have mass : ∀ i, ∑ j, H i j*w j=m*w i := by
    intro i
    apply sub_eq_zero.mp
    exact hidden_mass Finset.univ (fun k => (∑ j, H k j*w j)-m*w k)
      l r (fun j _ => width j) test8 i (Finset.mem_univ i)
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply',ih]
    exact step unit geom mass c d g _

end
end Plane219

#print axioms Plane219.step
#print axioms Plane219.every_order
