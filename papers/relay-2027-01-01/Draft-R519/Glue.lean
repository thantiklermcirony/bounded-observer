import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Glue

open Module

variable {ι V W U : Type*}
    [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    [AddCommGroup U] [Module ℝ U]
    (b : Basis ι ℝ V) (c : Basis ι ℝ W)

/-- A chart map is uniquely determined by the named records. -/
theorem unique (T : V ≃ₗ[ℝ] W) (matchLabels : ∀ i, T (b i) = c i) :
    T = b.equiv c (Equiv.refl ι) := by
  apply b.ext'
  intro i
  simp [matchLabels]

/-- Direct transport and transport through a third chart agree. -/
theorem compose (d : Basis ι ℝ U) :
    (b.equiv c (Equiv.refl ι)).trans (c.equiv d (Equiv.refl ι)) =
      b.equiv d (Equiv.refl ι) := by
  apply b.ext'
  intro i
  simp

theorem loop (d : Basis ι ℝ U) :
    ((b.equiv c (Equiv.refl ι)).trans (c.equiv d (Equiv.refl ι))).trans
      (d.equiv b (Equiv.refl ι)) = LinearEquiv.refl ℝ V := by
  rw [compose, compose, Basis.equiv_refl]

/-- Bilinear identities tested on every pair of named inputs extend to all
inputs. The output comparison may be scalar or vector valued. -/
theorem extendPairs {U' : Type*} [AddCommGroup U'] [Module ℝ U']
    (P : V →ₗ[ℝ] V →ₗ[ℝ] U) (Q : W →ₗ[ℝ] W →ₗ[ℝ] U') (R : U →ₗ[ℝ] U')
    (pairs : ∀ i j, R (P (b i) (b j)) = Q (c i) (c j)) (x y : V) :
    R (P x y) = Q (b.equiv c (Equiv.refl ι) x) (b.equiv c (Equiv.refl ι) y) := by
  let T := b.equiv c (Equiv.refl ι)
  have row (i : ι) : R.comp (P (b i)) = (Q (c i)).comp T.toLinearMap := by
    apply b.ext
    intro j
    simpa [T] using pairs i j
  have allRows : R.comp (P.flip y) = (Q.flip (T y)).comp T.toLinearMap := by
    apply b.ext
    intro i
    change R (P (b i) y) = Q (T (b i)) (T y)
    rw [show T (b i) = c i by simp [T]]
    exact LinearMap.congr_fun (row i) y
  exact LinearMap.congr_fun allRows x

variable (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (H : W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (table : ∀ i j, G (b i) (b j) = H (c i) (c j))

include table

/-- Matching Gram tables imply preservation of the full bilinear pairing.
No positivity, symmetry or nondegeneracy is needed for this step. -/
theorem gram (x y : V) :
    G x y = H (b.equiv c (Equiv.refl ι) x) (b.equiv c (Equiv.refl ι) y) := by
  exact extendPairs b c G H LinearMap.id table x y

variable (sep : H.SeparatingRight)

include sep

/-- Only the output pairing needs to distinguish records in its right slot. -/
theorem identify (x : V) (y : W) (seen : ∀ i, G (b i) x = H (c i) y) :
    b.equiv c (Equiv.refl ι) x = y := by
  let T := b.equiv c (Equiv.refl ι)
  have h : H.flip (T x - y) = 0 := by
    apply c.ext
    intro i
    change H (c i) (T x - y) = 0
    rw [map_sub, sub_eq_zero]
    have hi := gram b c G H table (b i) x
    rw [Basis.equiv_apply, Equiv.refl_apply] at hi
    exact hi.symm.trans (seen i)
  apply sub_eq_zero.mp
  apply sep
  intro u
  exact LinearMap.congr_fun h u

/-- Matching transition readings force the same chart map to transport
the transition itself. -/
theorem intertwine (M : V →ₗ[ℝ] V) (N : W →ₗ[ℝ] W)
    (seen : ∀ i j, G (b i) (M (b j)) = H (c i) (N (c j))) (v : V) :
    b.equiv c (Equiv.refl ι) (M v) = N (b.equiv c (Equiv.refl ι) v) := by
  let T := b.equiv c (Equiv.refl ι)
  have h : T.toLinearMap.comp M = N.comp T.toLinearMap := by
    apply b.ext
    intro j
    change T (M (b j)) = N (T (b j))
    rw [show T (b j) = c j by simp [T]]
    exact identify b c G H table sep _ _ (fun i => seen i j)
  exact LinearMap.congr_fun h v

/-- Matching triple readings suffice to transport a bilinear product.
No algebra identities for the products are assumed. -/
theorem product (P : V →ₗ[ℝ] V →ₗ[ℝ] V) (Q : W →ₗ[ℝ] W →ₗ[ℝ] W)
    (seen : ∀ i j k, G (b i) (P (b j) (b k)) = H (c i) (Q (c j) (c k))) (x y : V) :
    b.equiv c (Equiv.refl ι) (P x y) =
      Q (b.equiv c (Equiv.refl ι) x) (b.equiv c (Equiv.refl ι) y) := by
  apply extendPairs b c P Q (b.equiv c (Equiv.refl ι)).toLinearMap _ x y
  intro j k
  exact identify b c G H table sep _ _ (fun i => seen i j k)

end Inside519.Glue

#print axioms Inside519.Glue.unique
#print axioms Inside519.Glue.compose
#print axioms Inside519.Glue.loop
#print axioms Inside519.Glue.extendPairs
#print axioms Inside519.Glue.gram
#print axioms Inside519.Glue.identify
#print axioms Inside519.Glue.intertwine
#print axioms Inside519.Glue.product
