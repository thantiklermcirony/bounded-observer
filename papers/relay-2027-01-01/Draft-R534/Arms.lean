import InsideKernel.Law
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.Matrix.Notation

namespace Inside534.Arms
open scoped RealInnerProductSpace
open Finset

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def left : Fin 12 → Fin 8 := ![0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 3, 4]
def right : Fin 12 → Fin 8 := ![2, 6, 7, 5, 6, 7, 4, 5, 4, 5, 7, 6]

noncomputable def blocked (z : Fin 8 → V) (e : Fin 12) : V :=
  (∑ i, z i) - z (left e) - z (right e)

theorem total (z : Fin 8 → V) :
    ∑ e, blocked z e = (9:ℝ) • (∑ i, z i) := by
  apply ext_inner_left ℝ
  intro v
  simp only [blocked,inner_sum,inner_sub_right,real_inner_smul_right]
  norm_num [Fin.sum_univ_succ,left,right]
  ring

theorem force (z : Fin 8 → V) (g : V)
    (h : ∀ e, z (left e) + z (right e) = g) (i : Fin 8) :
    z i = (1/2:ℝ) • g := by
  apply ext_inner_left ℝ
  intro v
  rw [real_inner_smul_right]
  have f (e : Fin 12) : ⟪v, z (left e)⟫ + ⟪v, z (right e)⟫ = ⟪v,g⟫ := by
    rw [← inner_add_right,h]
  have h0 := f 0
  have h1 := f 1
  have h2 := f 2
  have h3 := f 3
  have h4 := f 4
  have h5 := f 5
  have h6 := f 6
  have h7 := f 7
  have h8 := f 8
  have h9 := f 9
  have h10 := f 10
  have h11 := f 11
  norm_num [left,right] at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11
  fin_cases i <;> norm_num <;> linarith

theorem dispersion (z : Fin 8 → V) :
    ∑ e, ‖blocked z e - (3/4:ℝ) • (∑ i, z i)‖^2 =
    (∑ e, ‖blocked z e‖^2) - (27/4:ℝ) * ‖∑ i, z i‖^2 := by
  simp only [← real_inner_self_eq_norm_sq,inner_sub_left,inner_sub_right,
    real_inner_smul_left,real_inner_smul_right, sum_sub_distrib,
    ← mul_sum,← sum_inner,← inner_sum,total]
  norm_num [← Nat.cast_smul_eq_nsmul ℝ,real_inner_smul_left,real_inner_smul_right]
  ring

theorem floorBound (z : Fin 8 → V) :
    27/4 * ‖∑ i, z i‖^2 ≤ ∑ e, ‖blocked z e‖^2 := by
  apply sub_nonneg.mp
  rw [← dispersion]
  exact sum_nonneg (fun _ _ => sq_nonneg _)

theorem equalArms (z : Fin 8 → V)
    (h : (∑ e, ‖blocked z e‖^2) ≤ 27/4 * ‖∑ i, z i‖^2)
    (i : Fin 8) : z i = (1/8:ℝ) • (∑ j, z j) := by
  have s := le_antisymm h (floorBound z)
  have t := dispersion z
  rw [s, sub_self] at t
  have k := (sum_eq_zero_iff_of_nonneg (fun e _ => sq_nonneg _)).mp t
  have p (e : Fin 12) : z (left e) + z (right e) = (1/4:ℝ) • (∑ j, z j) := by
    have zero := k e (mem_univ e)
    have d := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp zero))
    unfold blocked at d
    rw [← sub_add_eq_sub_sub] at d
    calc
      _ = (∑ i, z i) - ((∑ i, z i) - (z (left e) + z (right e))) := by abel
      _ = _ := by rw [d]; module
  rw [force z _ p i]
  module

end Inside534.Arms

namespace Inside534.Paths
open InsideKernel.Reconstruction hiding left right
open Matrix Finset Inside534.Arms

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}
noncomputable def flat (Q : QuantumWeb M n) (x : M) :
    EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun t => Q.act x t.1 t.2

noncomputable def mass (W : M → ℂ) (p : Fin 8 → M) (s : Finset (Fin 8)) : ℝ :=
  (∑ i ∈ s, ∑ j ∈ s, W (p i * star (p j))).re

def remaining (e : Fin 12) := (univ.erase (left e)).erase (right e)

theorem distinct (e : Fin 12) : right e ≠ left e := by
  fin_cases e <;> decide

theorem omitPair {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (z : Fin 8 → V) (e : Fin 12) :
    ∑ i ∈ remaining e, z i = blocked z e := by
  unfold remaining blocked
  rw [sum_erase_eq_sub (mem_erase.mpr ⟨distinct e,mem_univ _⟩),sum_erase_eq_sub (mem_univ _)]

theorem pairing (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x y : M) :
    inner ℂ (flat Q y) (flat Q x) = W (x * star y) := by
  rw [t,map_mul,Q.echo,EuclideanSpace.inner_eq_star_dotProduct]
  simp [flat,dotProduct,Fintype.sum_prod_type,trace,Matrix.mul_apply]

theorem measured (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (p : Fin 8 → M) (s : Finset (Fin 8)) :
    mass W p s = ‖∑ i ∈ s, flat Q (p i)‖^2 := by
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ)]
  simp only [inner_sum,sum_inner,pairing W Q t]
  rfl

theorem commonFuture (W : M → ℂ) (law : Law W) (p : Fin 8 → M)
    (pass : (∑ e, mass W p (remaining e)) ≤ 27/4 * mass W p univ)
    (i j : Fin 8) (a b : M) :
    W (a * p i * b) = W (a * p j * b) := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have ht : ∀ x, W x = (Q.act x).trace := fun x => (t x).symm
  let z := fun i => flat Q (p i)
  have h : (∑ e, ‖blocked z e‖^2) ≤ 27/4 * ‖∑ i, z i‖^2 := by
    simp only [measured W Q ht] at pass
    simp_rw [← omitPair z]
    exact pass
  have pair : z i = z j := (equalArms z h i).trans (equalArms z h j).symm
  have same : Q.act (p i) = Q.act (p j) := by
    ext u v
    exact congrArg (fun w : EuclideanSpace ℂ (Fin n × Fin n) => w (u,v)) pair
  simp only [ht, map_mul, same]

end Inside534.Paths

#print axioms Inside534.Arms.total
#print axioms Inside534.Arms.force
#print axioms Inside534.Arms.dispersion
#print axioms Inside534.Arms.floorBound
#print axioms Inside534.Arms.equalArms
#print axioms Inside534.Paths.distinct
#print axioms Inside534.Paths.omitPair
#print axioms Inside534.Paths.pairing
#print axioms Inside534.Paths.measured
#print axioms Inside534.Paths.commonFuture
