import Mathlib
noncomputable section
open Finset
namespace Capacity

variable {X : Type} [Fintype X]

def power (p e : X → ℝ) : ℝ := ∑ x, p x * e x
def weight (p : X → ℝ) (A : Finset X) : ℝ := ∑ x ∈ A, p x

/-- The rejection part can cost at most the threshold times the reference budget. -/
theorem ceiling (p g e : X → ℝ) (A : Finset X) (t b : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hg : ∀ x, 0 ≤ g x)
    (he : ∀ x, e x ∈ Set.Icc (0 : ℝ) 1)
    (ht : 0 ≤ t) (hb : power g e ≤ b)
    (outside : ∀ x, x ∉ A → p x ≤ t * g x) :
    power p e ≤ weight p A + t*b := by
  classical
  have h : power p e ≤ weight p A + t*power g e := by
    unfold weight power
    have expand : (∑ x ∈ A, p x) = ∑ x : X, if x ∈ A then p x else 0 := by
      rw [← Finset.sum_filter]
      simp
    rw [expand, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    have pos := mul_nonneg ht (mul_nonneg (hg i) (he i).1)
    split
    · exact le_add_of_le_of_nonneg (mul_le_of_le_one_right (hp i) (he i).2) pos
    · rename_i hn
      rw [zero_add, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (outside i hn) (he i).1
  exact h.trans (by gcongr)

/-- A valid history for each selected eigenvector is enough. -/
theorem floor (p e : X → ℝ) (A : Finset X) (a : ℝ)
    (hp : ∀ x, 0 ≤ p x) (he : ∀ x, 0 ≤ e x)
    (ok : ∀ x ∈ A, a ≤ e x) :
    a * weight p A ≤ power p e := by
  unfold weight power
  rw [Finset.mul_sum]
  refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ A)
      (f := fun x => p x * e x) (fun i _ _ => mul_nonneg (hp i) (he i)))
  exact sum_le_sum fun i hi => by rw [mul_comm a]; exact mul_le_mul_of_nonneg_left (ok i hi) (hp i)

/-- Per-shell dimension bound, including the space for a universal span. -/
theorem pack (p : X → ℝ) (A : Finset X) (g t : ℝ) (W C D : ℕ)
    (hp : ∀ x, 0 ≤ p x) (norm : ∑ x, p x = 1)
    (top : ∀ x ∈ A, t*g ≤ p x)
    (h : 0 < t*g) (room : (C : ℝ) * D ≤ (W : ℝ) * (t*g)) :
    A.card * C * D ≤ W := by
  have cap : (A.card : ℝ) * (t*g) ≤ 1 := by
    rw [← norm]
    calc
      _ = ∑ _x ∈ A, t*g := by simp
      _ ≤ ∑ x ∈ A, p x := sum_le_sum top
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ A) (fun i _ _ => hp i)
  have key : (A.card : ℝ) * C * D ≤ W := by
    apply le_of_mul_le_mul_right _ h
    calc
      _ = (A.card : ℝ) * (↑C * ↑D) * (t*g) := by ring
      _ ≤ (A.card : ℝ) * (↑W * (t*g)) * (t*g) := by gcongr
      _ = (A.card : ℝ) * (t*g) * (↑W * (t*g)) := by ring
      _ ≤ 1 * (↑W * (t*g)) := by gcongr
      _ = _ := one_mul _
  exact_mod_cast key

/-- Maximal rows of a partial test at a tied likelihood threshold attain the bound. -/
theorem optimal (p g e f : X → ℝ) (t : ℝ)
    (order : ∀ x, 0 ≤ (p x - t * g x) * (e x - f x))
    (balance : power g e = power g f) : power p f ≤ power p e := by
  have hs := Finset.sum_nonneg (s := Finset.univ) (fun i _ => order i)
  simp only [sub_mul,mul_sub,mul_assoc,Finset.sum_sub_distrib,← Finset.mul_sum] at hs
  unfold power at *
  rw [balance] at hs
  linarith

end Capacity

#print axioms Capacity.ceiling
#print axioms Capacity.floor
#print axioms Capacity.pack
#print axioms Capacity.optimal
