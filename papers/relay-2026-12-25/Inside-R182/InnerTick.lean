import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace InnerTick


/- A finite-frequency factorization of the orbit Gram matrix. -/
theorem diagonalRank {K : Type*} [Field K] {ι κ : Type*} [Fintype ι] [Fintype κ]
    (v : ι → κ → K) (read : ι → (κ → K) →ₗ[K] K)
    (on : ∀ i, read i (v i) = 1)
    (off : ∀ i j, i ≠ j → read i (v j) = 0) :
    Fintype.card ι ≤ Fintype.card κ := by
  classical
  have lin : LinearIndependent K v := by
    apply Fintype.linearIndependent_iff.mpr
    intro c h j
    have t := congrArg (read j) h
    rw [map_sum,map_zero] at t
    simp only [map_smul,smul_eq_mul] at t
    rw [sum_eq_single j] at t
    · rwa [on j,mul_one] at t
    · intro i _ hi
      rw [off j i (Ne.symm hi),mul_zero]
    · simp
  simpa using lin.fintype_card_le_finrank

/- Translation of both comparison indices moves the larger to the last tick.
   Orthogonality there implies the full rank count with no ambient dimension input. -/
theorem lateRank {K : Type*} [Field K] {κ : Type*} [Fintype κ] (d : ℕ)
    (v : ℕ → κ → K) (read : ℕ → (κ → K) →ₗ[K] K)
    (norm : ∀ i, read i (v i) = 1)
    (move : ∀ i j s, read (i+s) (v (j+s)) = read i (v j))
    (last : ∀ k < d, read k (v d) = 0 ∧ read d (v k) = 0) :
    d+1 ≤ Fintype.card κ := by
  have tri (i j : ℕ) (lt : i < j) (le : j ≤ d) :
      read i (v j) = 0 ∧ read j (v i) = 0 := by
    rw [← move i j (d-j),← move j i (d-j),Nat.add_sub_of_le le]
    exact last _ (by omega)
  rw [← Fintype.card_fin (d+1)]
  apply diagonalRank (K := K) (fun i : Fin (d+1) => v i) (fun i => read i)
  · intro i
    exact norm i
  · intro i j hij
    have ne : i.val ≠ j.val := fun h => hij (Fin.ext h)
    rcases lt_or_gt_of_ne ne with h|h
    · exact (tri i j h (by omega)).1
    · exact (tri j i h (by omega)).2

theorem opposite {K : Type*} [Field K] [CharZero K] (x y : K)
    (same : x = y) (flip : x = -y) : x = 0 := by
  have h : (2 : K)*x = 0 := by rw [two_mul,show x+x=x+(-x) by rw [← same] at flip; exact congrArg (x+·) flip,add_neg_cancel]
  exact (mul_eq_zero.mp h).resolve_left (by norm_num)

theorem conditionalVariance {ι : Type*} (s : Finset ι) (w z : ι → ℝ) (a c d : ℝ)
    (ha : ∑ i ∈ s, w i = a)
    (hc : ∑ i ∈ s, w i*(3-4*z i) = c-a)
    (hd : ∑ i ∈ s, w i*(3-4*z i)^2 = d) :
    (∑ i ∈ s, w i * (a*(3-4*z i)-(c-a))^2) = a*(a*d-(c-a)^2) := by
  have ex (i : ι) : w i * (a*(3-4*z i)-(c-a))^2 =
      a^2*(w i*(3-4*z i)^2) - 2*a*(c-a)*(w i*(3-4*z i)) + (c-a)^2*w i := by ring
  simp only [ex,sum_add_distrib,sum_sub_distrib,← mul_sum,ha,hc,hd]
  ring

theorem reflect (z : ℝ) :
    4*(1-z)*(1-(1-z)) = 4*z*(1-z) ∧
    (1-z)*(3-4*(1-z))^2 = 1-z*(3-4*z)^2 := by constructor <;> ring

theorem lowerEdge (a c : ℝ) (h : 0 < a) (hc : 0 ≤ c) (le : c ≤ 4*a*(1-a)) :
    let z := 1-c/(4*a)
    a ≤ z ∧ z ≤ 1 ∧ a*(3-4*z)^2=(c-a)^2/a := by
  dsimp
  constructor
  · field_simp
    linarith
  constructor
  · exact sub_le_self _ (by positivity)
  · field_simp
    ring

theorem positiveGap {ι : Type*} (s : Finset ι) (w z : ι → ℝ) (a c d : ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (h : 0 < a)
    (ha : ∑ i ∈ s, w i = a)
    (hc : ∑ i ∈ s, w i*(3-4*z i) = c-a)
    (hd : ∑ i ∈ s, w i*(3-4*z i)^2 = d) :
    (c-a)^2 ≤ a*d := by
  have t : 0 ≤ a*(a*d-(c-a)^2) := by
    rw [← conditionalVariance s w z a c d ha hc hd]
    exact sum_nonneg (fun i hi => mul_nonneg (pos i hi) (sq_nonneg _))
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right t h)

theorem oneShift {ι : Type*} (s : Finset ι) (w z : ι → ℝ) (a c d : ℝ)
    (pos : ∀ i ∈ s, 0 < w i)
    (ha : ∑ i ∈ s, w i = a)
    (hc : ∑ i ∈ s, w i*(3-4*z i) = c-a)
    (hd : ∑ i ∈ s, w i*(3-4*z i)^2 = d)
    (h : (c-a)^2 = a*d) (i : ι) (hi : i ∈ s) :
    a*(3-4*z i) = c-a := by
  have eq := conditionalVariance s w z a c d ha hc hd
  rw [h,sub_self,mul_zero] at eq
  have hv := (sum_eq_zero_iff_of_nonneg (fun j hj =>
    mul_nonneg (pos j hj).le (sq_nonneg (a*(3-4*z j)-(c-a))))).mp eq i hi
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp hv).resolve_left (pos i hi).ne'))

theorem width (u lo hi m : ℝ) (left : u ≤ m-lo) (right : u ≤ hi-m) :
    2*u ≤ hi-lo := by linarith

theorem timing (x : ℝ) (h : x ≤ 325/1000 + 3/8*(2*x+5/4)) : x < 16/5 := by
  linarith
end InnerTick

#print axioms InnerTick.diagonalRank
#print axioms InnerTick.lateRank
#print axioms InnerTick.opposite
#print axioms InnerTick.conditionalVariance
#print axioms InnerTick.reflect
#print axioms InnerTick.lowerEdge
#print axioms InnerTick.positiveGap
#print axioms InnerTick.oneShift
#print axioms InnerTick.width
#print axioms InnerTick.timing
