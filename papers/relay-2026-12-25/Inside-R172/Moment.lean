import Flight
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp

open Real Finset
noncomputable section
namespace Moment
set_option maxHeartbeats 1800000

def witness (n : ℕ) (x : ℝ) : ℝ :=
  sin (x * π) * ∏ i ∈ range n, ((i:ℝ)+1-x)

theorem step (n : ℕ) (x : ℝ) :
    witness (n+1) x = (x-1) * witness n (x-1) := by
  unfold witness
  rw [prod_range_succ', sub_mul x 1 π, one_mul, Real.sin_sub_pi]
  have e : (∏ i ∈ range n, ((↑(i+1 : ℕ) : ℝ) + 1 - x)) =
      ∏ i ∈ range n, ((i:ℝ) + 1 - (x - 1)) := by
    apply prod_congr rfl
    intro i _
    push_cast
    ring
  rw [e, Nat.cast_zero]
  ring

theorem sign (n : ℕ) (x : ℝ) (h : 0 ≤ x) (h' : x ≤ n+1) :
    (∃ j : ℕ, j ≤ n+1 ∧ x = j) ∨ 0 < witness n x := by
  induction n generalizing x with
  | zero =>
    rw [Nat.cast_zero, zero_add] at h'
    rcases h.eq_or_lt with hz | hp
    · exact Or.inl ⟨0, by omega, by simp [← hz]⟩
    rcases h'.eq_or_lt with he | hl
    · exact Or.inl ⟨1, by omega, by simp [he]⟩
    right
    simpa [witness] using sin_pos_of_pos_of_lt_pi (mul_pos hp pi_pos)
      (by simpa using mul_lt_mul_of_pos_right hl pi_pos)
  | succ n ih =>
    rcases h.eq_or_lt with hz | hp
    · exact Or.inl ⟨0, by omega, by simp [← hz]⟩
    rcases lt_trichotomy x 1 with hl | he | hg
    · right
      refine mul_pos (sin_pos_of_pos_of_lt_pi (mul_pos hp pi_pos)
        (by simpa using mul_lt_mul_of_pos_right hl pi_pos)) (prod_pos ?_)
      intro i _
      linarith [Nat.cast_nonneg (α := ℝ) i]
    · exact Or.inl ⟨1, by omega, by simp [he]⟩
    rw [Nat.cast_succ] at h'
    rcases ih (x-1) (by linarith) (by linarith) with ⟨j, hj, e⟩ | a
    · exact Or.inl ⟨j+1, by omega, by push_cast; linarith⟩
    · rw [step]
      exact Or.inr (mul_pos (sub_pos.mpr hg) a)

variable {ι : Type*} [Fintype ι]

structure Spectrum (n : ℕ) (x p : ι → ℝ) : Prop where
  ground : ∃ i, x i = 0
  low : ∀ i, 0 ≤ x i
  active : ∀ i, 0 < p i
  sine : ∑ i, p i * witness n (x i) = 0
  cosine : ∀ S : Finset ℕ, S.card ≤ n →
    ∑ i, p i * cos (x i * π) * ∏ j ∈ S, ((j:ℝ)-x i) = 0

variable {n : ℕ} {x p : ι → ℝ} (s : Spectrum n x p)
include s

theorem grid (h : ∀ i, x i ≤ n+1) (i : ι) :
    ∃ j : ℕ, j ≤ n+1 ∧ x i = j := by
  have nn : ∀ a ∈ (univ : Finset ι), 0 ≤ p a * witness n (x a) := by
    intro a _
    apply mul_nonneg (s.active a).le
    rcases sign n (x a) (s.low a) (h a) with ⟨j, _, e⟩ | hp
    · simp [e, witness, Real.sin_nat_mul_pi]
    · exact hp.le
  rcases sign n (x i) (s.low i) (h i) with r | hp
  · exact r
  · exact False.elim ((mul_pos (s.active i) hp).ne
      ((sum_eq_zero_iff_of_nonneg nn).mp s.sine i (mem_univ _)).symm)

theorem filled (h : ∀ i, x i ≤ n+1) (k : ℕ) (hk : k ≤ n+1) :
    ∃ i, x i = k := by
  obtain ⟨a, ha⟩ := s.ground
  by_cases z : k = 0
  · exact ⟨a, by simpa [z] using ha⟩
  by_contra missing
  let S := ((range (n+2)).erase 0).erase k
  have small : S.card ≤ n := by
    unfold S
    rw [card_erase_of_mem (by simp; omega), card_erase_of_mem (by simp), card_range]
    omega
  have positive (i : ι) (hi : x i = 0) :
      0 < p i * cos (x i * π) * ∏ j ∈ S, ((j:ℝ)-x i) := by
    rw [hi, zero_mul, Real.cos_zero, mul_one]
    refine mul_pos (s.active i) (prod_pos ?_)
    intro j hj
    have ne : j ≠ 0 := (mem_erase.mp (mem_erase.mp hj).2).1
    simp [show 0 < j by omega]
  have nn : ∀ i ∈ (univ : Finset ι),
      0 ≤ p i * cos (x i * π) * ∏ j ∈ S, ((j:ℝ)-x i) := by
    intro i _
    by_cases hi : x i = 0
    · exact (positive i hi).le
    obtain ⟨j, hj, e⟩ := grid s h i
    have j0 : j ≠ 0 := fun e0 => hi (by simp [e,e0])
    have jk : j ≠ k := fun ek => missing ⟨i, by rw [e,ek]⟩
    have js : j ∈ S := by simp [S,jk,j0]; omega
    rw [prod_eq_zero js (sub_eq_zero.mpr e.symm), mul_zero]
  exact (sum_pos' nn ⟨a, mem_univ _, positive a ha⟩).ne' (s.cosine S small)

theorem speed : ∃ i, (n:ℝ)+1 ≤ x i := by
  by_contra! h
  obtain ⟨i, e⟩ := filled s (fun a => (h a).le) (n+1) le_rfl
  rw [Nat.cast_succ] at e
  exact (h i).ne e

end Moment
#print axioms Moment.step
#print axioms Moment.sign
#print axioms Moment.grid
#print axioms Moment.filled
#print axioms Moment.speed
