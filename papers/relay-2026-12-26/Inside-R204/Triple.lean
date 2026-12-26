import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.LocallyConvex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology

namespace Triple
noncomputable section
variable {ι V : Type} [AddCommGroup V] [Module ℝ V]

-- Overlaps, squared length of the signed contrast and real three-point trace.
def hit (p : ℝ) := 1-(2*p-1)^2
def moment (a b c : ℝ) := 3/2-a-b+c/2
def infer (a b c q : ℝ) :=
  (4*(2*q-1)^3-2*moment a b c*(2*q-1)-1+a+b+c)/2

theorem root {a b c t q : ℝ}
    (cubic : (2*q-1)^3 - moment a b c/2 * (2*q-1) = (1-a-b-c+2*t)/4) :
    t = infer a b c q := by
  unfold infer
  linarith

theorem nine {q : ℝ} :
    infer (1/4) (1/4) (1/4) q = (16*(2*q-1)^3 - 9*(2*q-1) - 1)/8 := by
  unfold infer moment
  ring

-- Both rooms are pulled back to the same preparation basis.
structure Model (b : Module.Basis ι ℝ V) where
  inner : V →ₗ[ℝ] V →ₗ[ℝ] ℝ
  product : V →ₗ[ℝ] V →ₗ[ℝ] V
  separates : Function.Injective inner
  pair : ι → ι → ℝ
  mix : ι → ι → ι → ℝ
  pure : ∀ i j, inner (b i) (b j) = hit (pair i j)
  cubic : ∀ i j k,
    (2*mix i j k-1)^3 - moment (inner (b i) (b j)) (inner (b i) (b k))
      (inner (b j) (b k))/2 * (2*mix i j k-1) =
    (1-inner (b i) (b j)-inner (b i) (b k)-inner (b j) (b k)+
      2 * inner (product (b i) (b j)) (b k))/4

variable {b : Module.Basis ι ℝ V} {A B : Model b}

theorem gram (pairs : A.pair = B.pair) : A.inner = B.inner := by
  apply b.ext
  intro i
  apply b.ext
  intro j
  rw [A.pure,B.pure,pairs]

theorem jordan (pairs : A.pair = B.pair) (mixed : A.mix = B.mix) :
    A.product = B.product := by
  apply b.ext
  intro i
  apply b.ext
  intro j
  apply B.separates
  apply b.ext
  intro k
  have f := root (A.cubic i j k)
  rw [gram pairs,mixed] at f
  exact f.trans (root (B.cubic i j k)).symm

end
end Triple

#print axioms Triple.root
#print axioms Triple.nine
#print axioms Triple.gram
#print axioms Triple.jordan
