import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Invitation
open Finset

def gain {ι : Type*} [Fintype ι] (p d : ι → ℝ) :=
  (∑ i, p i * d i) - max 0 (∑ i, d i)

/-- Both comparisons keep the same assignment, including people who later decline. -/
theorem better {ι : Type*} [Fintype ι] (p d : ι → ℝ) :
    gain p d = min (∑ i, p i * d i) (∑ i, -(1-p i) * d i) := by
  have h : (∑ i, -(1-p i) * d i) = (∑ i, p i * d i) - ∑ i, d i := by
    rw [← sum_sub_distrib]
    exact sum_congr rfl (by intros; ring)
  rw [h, gain]
  rcases le_total 0 (∑ i, d i) with a | a
  · rw [max_eq_right a, min_eq_right (by linarith : (∑ i, p i * d i) - ∑ i, d i ≤ ∑ i, p i * d i)]
  · rw [max_eq_left a, min_eq_left (by linarith : (∑ i, p i * d i) ≤ (∑ i, p i * d i) - ∑ i, d i)]
    ring

/-- A lower bound for every completion of the missing labels. -/
theorem floor {ι : Type*} [Fintype ι] (p l u d : ι → ℝ)
    (ph : ∀ i, 0 ≤ p i ∧ p i ≤ 1) (lh : ∀ i, l i ≤ d i) (uh : ∀ i, d i ≤ u i) :
    min (∑ i, p i * l i) (∑ i, -(1-p i) * u i) ≤ gain p d := by
  rw [better]
  apply min_le_min
  · exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (lh i) (ph i).1
  · exact sum_le_sum fun i _ => mul_le_mul_of_nonpos_left (uh i) (by linarith [(ph i).2])

theorem attained {ι : Type*} [Fintype ι] (p l u : ι → ℝ)
    (ph : ∀ i, 0 ≤ p i ∧ p i ≤ 1) (h : ∀ i, l i ≤ u i) :
    min (∑ i, p i * l i) (∑ i, -(1-p i) * u i) = min (gain p l) (gain p u) := by
  apply le_antisymm
  · exact le_min (floor p l u l ph (fun _ => le_rfl) h)
      (floor p l u u ph h (fun _ => le_rfl))
  · rw [better, better]
    exact le_min (le_trans (min_le_left _ _) (min_le_left _ _))
      (le_trans (min_le_right _ _) (min_le_right _ _))

theorem price {a b : ℝ} (h : 0 < a+b) :
    a*b/(a+b) ≤ (a+b)/4 := by
  rw [div_le_iff₀ h]
  nlinarith [sq_nonneg (a-b)]

theorem balance {a b P N : ℝ} (h : 0 < a+b) :
    let p := (P-N+b)/(a+b)
    min (P-a*p) (N-b*(1-p)) = (b*P+a*N-a*b)/(a+b) := by
  dsimp
  have eq : P-a*((P-N+b)/(a+b)) = N-b*(1-(P-N+b)/(a+b)) := by
    field_simp
    ring
  rw [eq, min_self]
  field_simp
  ring

theorem best {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : 0 < a+b) (P N p : ℝ) :
    min (P-a*p) (N-b*(1-p)) ≤ (b*P+a*N-a*b)/(a+b) := by
  rw [le_div_iff₀ h]
  have x := mul_le_mul_of_nonneg_right (min_le_left (P-a*p) (N-b*(1-p))) hb
  have y := mul_le_mul_of_nonneg_right (min_le_right (P-a*p) (N-b*(1-p))) ha
  linarith

theorem sharp (p : ℝ) :
    min (10-15*p) (10-15*(1-p)) ≤ 5/2 ∧
    (p=0 ∨ p=1 → min (10-15*p) (10-15*(1-p)) = -5) := by
  constructor
  · have e := best (a:=15) (b:=15) (by norm_num) (by norm_num) (by norm_num) 10 10 p
    linarith
  · rintro (rfl|rfl) <;> norm_num

theorem missing (s : ℝ) :
    min (10-(15-s/2)*(1/2)) (10-(15-s/2)*(1-1/2)) = 5/2+s/4 := by
  have e : (1-(1:ℝ)/2) = 1/2 := by ring
  rw [e,min_self]
  ring

end Invitation
#print axioms Invitation.better
#print axioms Invitation.floor
#print axioms Invitation.attained
#print axioms Invitation.price
#print axioms Invitation.balance
#print axioms Invitation.best
#print axioms Invitation.sharp
#print axioms Invitation.missing
