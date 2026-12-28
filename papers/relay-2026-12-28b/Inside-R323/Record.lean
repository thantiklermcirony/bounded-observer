import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Record323
open Finset

def residue (D : ℕ) (k : ℕ → ℤ) (i : ℕ) : ℤ := i + (D:ℤ) * k i
def scatter (D : ℕ) (k : ℕ → ℤ) : ℤ :=
  (D:ℤ) * (∑ i ∈ range D, (residue D k i)^2) - (∑ i ∈ range D, residue D k i)^2
def shift (D : ℕ) (k : ℕ → ℤ) : ℤ :=
  (∑ i ∈ range D, (2 * (i:ℤ) * k i + (D:ℤ) * (k i)^2)) -
    ((D:ℤ)-1) * (∑ i ∈ range D, k i) - (∑ i ∈ range D, k i)^2

theorem index_sum (D : ℕ) :
    2 * (∑ i ∈ range D, (i:ℤ)) = (D:ℤ) * (D-1:ℤ) := by
  induction D with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    linarith

theorem square_sum (D : ℕ) :
    6 * (∑ i ∈ range D, (i:ℤ)^2) = (D:ℤ) * (D-1:ℤ) * (2*D-1:ℤ) := by
  induction D with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    linarith

theorem scatter_shift (D : ℕ) (k : ℕ → ℤ) :
    12 * scatter D k = (D:ℤ)^2 * ((D:ℤ)^2-1 + 12 * shift D k) := by
  have h1 : (∑ i ∈ range D, residue D k i) =
      (∑ i ∈ range D, (i:ℤ)) + (D:ℤ) * (∑ i ∈ range D, k i) := by
    simp only [residue, sum_add_distrib, mul_sum]
  have h2 : (∑ i ∈ range D, (residue D k i)^2) =
      (∑ i ∈ range D, (i:ℤ)^2) +
      (D:ℤ) * (∑ i ∈ range D, (2 * (i:ℤ) * k i + (D:ℤ) * (k i)^2)) := by
    rw [mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    unfold residue
    ring
  unfold scatter shift
  rw [h1, h2]
  have h := index_sum D
  have h3 := congrArg (fun x : ℤ => x^2) h
  linarith only [h3, congrArg (fun x : ℤ => x * (D:ℤ)) (square_sum D),
    congrArg (fun x : ℤ => x * (D:ℤ) * (∑ i ∈ range D, k i)) h]

theorem forced_residue (D : ℕ) (m : ℤ) (k l : ℕ → ℤ) (hD : 0 < D)
    (hm : scatter D k + scatter D l = 2 * m^2 * (D:ℤ)^4) :
    (6:ℤ) ∣ (D:ℤ)^2-1 := by
  refine ⟨2 * m^2 * (D:ℤ)^2 - shift D k - shift D l, ?_⟩
  have hp : (D:ℤ) ≠ 0 := by omega
  apply mul_left_cancel₀ (pow_ne_zero 2 hp)
  linarith only [scatter_shift D k, scatter_shift D l, hm]

theorem spare_state (D : ℕ) (m : ℤ) (k l : ℕ → ℤ) (hD : 0 < D)
    (hd : 2 ∣ D ∨ 3 ∣ D) :
    scatter D k + scatter D l ≠ 2 * m^2 * (D:ℤ)^4 := by
  intro hm
  obtain ⟨b, hb⟩ := forced_residue D m k l hD hm
  have h : (2:ℤ) ∣ (D:ℤ) ∨ (3:ℤ) ∣ (D:ℤ) := by omega
  rcases h with ⟨z,hz⟩ | ⟨z,hz⟩
  · rw [hz] at hb
    have : 2 * (2*z^2 - 3*b) = 1 := by linarith
    omega
  · rw [hz] at hb
    have : 3 * (3*z^2 - 2*b) = 1 := by linarith
    omega

section
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem tangent_variance (a b r : E) (v : ℝ) (hr : ‖r‖ = 1)
    (h : b - a = v • r) (ho : ⟪b, a⟫ = 0) :
    ‖a‖^2 + ‖b‖^2 = v^2 := by
  have p := norm_sub_sq_real b a
  rw [h, norm_smul, hr, mul_one, Real.norm_eq_abs, sq_abs, ho] at p
  linarith

theorem tangent_interference (a b r : E) (v : ℝ)
    (h : b - a = v • r) (ho : ⟪b, a⟫ = 0) :
    v * ⟪r, a⟫ = -‖a‖^2 := by
  rw [← real_inner_smul_left, ← h, inner_sub_left, ho, zero_sub,
    real_inner_self_eq_norm_sq]

theorem silent_edge (a b r : E) (v : ℝ)
    (h : b - a = v • r) (ho : ⟪b, a⟫ = 0) (hs : ⟪r, a⟫ = 0) :
    a = 0 := by
  have p := tangent_interference a b r v h ho
  rw [hs, mul_zero] at p
  apply norm_eq_zero.mp
  nlinarith

end

#print axioms index_sum
#print axioms square_sum
#print axioms scatter_shift
#print axioms forced_residue
#print axioms spare_state
#print axioms tangent_variance
#print axioms tangent_interference
#print axioms silent_edge

end Record323
