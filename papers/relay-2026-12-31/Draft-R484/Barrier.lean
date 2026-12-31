import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Tauto
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Push
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Barrier484

noncomputable def mark (m n : ℕ) : ℕ → ℝ
  | 0 => 1
  | j+1 => mark m n j * (((m:ℝ)/n)^2 - ((j:ℝ)+1)^2 * (1/(n:ℝ)^2))

theorem positive (m n j : ℕ) (hn : 0 < n) (h : j < m) :
    0 < mark m n j := by
  induction j with
  | zero => simp [mark]
  | succ j ih =>
    rw [mark]
    apply mul_pos (ih (by omega))
    have e : (j:ℝ)+1 < m := by exact_mod_cast h
    have u : (0:ℝ)<n := by exact_mod_cast hn
    field_simp
    nlinarith [mul_pos (show 0 < (m:ℝ)-(j+1) by linarith)
      (show 0 < (m:ℝ)+(j+1) by positivity)]

theorem vanishes (m n j : ℕ) (hm : 0 < m) (hn : 0 < n) (h : m ≤ j) :
    mark m n j = 0 := by
  induction j with
  | zero => omega
  | succ j ih =>
    rw [mark]
    by_cases e : m ≤ j
    · rw [ih e,zero_mul]
    have q : m=j+1 := by omega
    have u : (0:ℝ)<n := by exact_mod_cast hn
    rw [q,Nat.cast_add,Nat.cast_one]
    have zero : (((j:ℝ)+1)/n)^2 - ((j:ℝ)+1)^2 * (1/(n:ℝ)^2) = 0 := by
      field_simp
      ring
    rw [zero,mul_zero]

theorem detects (m n j : ℕ) (hm : 0 < m) (hn : 0 < n) :
    0 < mark m n j ↔ j < m := by
  refine ⟨?_,positive m n j hn⟩
  intro e
  by_contra g
  rw [vanishes m n j hm hn (le_of_not_gt g)] at e
  exact (lt_irrefl _ e)

variable {ι : Type} [Fintype ι]
noncomputable def test (m n : ι → ℕ) (j : ℕ) : ℝ :=
  ∑ i, (m i : ℝ) * n i * mark (m i) (n i) j

theorem capacity (m n : ι → ℕ) (hm : ∀ i, 0 < m i) (hn : ∀ i, 0 < n i) (k : ℕ) :
    0 < test m n k ↔ ∃ i, k+1 ≤ m i := by
  constructor
  · intro h
    by_contra g
    have z : test m n k = 0 := by
      apply Finset.sum_eq_zero
      intro i _
      rw [vanishes _ _ _ (hm i) (hn i) (by
        have u : ¬ k+1 ≤ m i := fun e => g ⟨i,e⟩
        omega),mul_zero]
    rw [z] at h
    exact lt_irrefl _ h
  · rintro ⟨i,e⟩
    have pos (x : ι) : 0 < (m x:ℝ)*n x := by exact_mod_cast Nat.mul_pos (hm x) (hn x)
    apply Finset.sum_pos'
    · intro x _
      by_cases b : k < m x
      · exact (mul_pos (pos x) (positive _ _ _ (hn x) b)).le
      · rw [vanishes _ _ _ (hm x) (hn x) (le_of_not_gt b),mul_zero]
    exact ⟨i,Finset.mem_univ _,mul_pos (pos i) (positive _ _ _ (hn i) e)⟩

theorem firstStep (m n : ℕ) (hn : 0 < n) :
    (m:ℝ) * n * mark m n 1 = ((m:ℝ)^3-m)/n := by
  have h : (0:ℝ)<n := by exact_mod_cast hn
  simp [mark]
  field_simp
end Barrier484

#print axioms Barrier484.positive
#print axioms Barrier484.vanishes
#print axioms Barrier484.detects
#print axioms Barrier484.capacity
#print axioms Barrier484.firstStep
