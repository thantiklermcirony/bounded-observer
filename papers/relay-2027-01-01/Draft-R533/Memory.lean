import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

namespace Inside533.Memory
open Finset

noncomputable def axis (x y : ℝ) (i : Fin 4) : ℝ :=
  if i=0 then x else if i=1 then -x else if i=2 then y else -y

noncomputable def test (x y : ℝ) (i : Fin 4) (b : Bool) : ℝ :=
  3*(1-axis x y i)+(if b then 1 else -1)*(if i.val<2 then y else x)

noncomputable def used (x y : ℝ) (i : Fin 4) (b : Bool) : ℕ :=
  if test x y i b < 1/2 then 1 else 0

noncomputable def pair (x y : ℝ) : ℕ :=
  (if 3*(1-x)+y < 1/2 then 1 else 0) + (if 3*(1-x)-y < 1/2 then 1 else 0)

theorem pairCap (x y : ℝ) (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    pair x y ≤ (if 1/2 < x then (if 1/2 < |y| then 1 else 2) else 0) := by
  obtain ⟨_,h1⟩ := abs_le.mp hx
  obtain ⟨h2,h3⟩ := abs_le.mp hy
  unfold pair
  by_cases s : 1/2 < x
  · rw [ite_eq_left s]
    by_cases t : 1/2 < |y|
    · rw [ite_eq_left t]
      rcases lt_abs.mp t with l|l <;> split_ifs <;> first | omega | linarith
    · rw [ite_eq_right t]
      split_ifs <;> norm_num
  · rw [ite_eq_right s,ite_eq_right (show ¬(3*(1-x)+y < 1/2) by linarith),
      ite_eq_right (show ¬(3*(1-x)-y < 1/2) by linarith)]

theorem atom (x y : ℝ) (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    ∑ i : Fin 4, ∑ b : Bool, used x y i b ≤ 2 := by
  have h := pairCap x y hx hy
  have g := pairCap (-x) y (by rwa [abs_neg]) hy
  have r := pairCap y x hy hx
  have s := pairCap (-y) x (by rwa [abs_neg]) hx
  have t : pair x y + pair (-x) y + pair y x + pair (-y) x ≤ 2 := by
    have ax := neg_le_abs x
    have ay := neg_le_abs y
    have bx := le_abs_self x
    have byy := le_abs_self y
    split_ifs at h g r s <;> first | omega | linarith
  simp only [Fintype.sum_bool,Fin.sum_univ_succ]
  norm_num [used,test,axis,sub_eq_add_neg,pair] at t ⊢
  omega

variable {I : Type} [Fintype I]
theorem someGood (p a : I → ℝ) (h : ∀ k, 0 ≤ p k)
    (one : ∑ k, p k = 1) (mean : ∑ k, p k * a k < 1/2) :
    ∃ k, a k < 1/2 := by
  by_contra! bad
  have t := sum_le_sum (s := (univ : Finset I))
    (fun k _ => mul_le_mul_of_nonneg_left (bad k) (h k))
  rw [← sum_mul,one,one_mul] at t
  exact (not_le_of_gt mean) t

theorem atLeastFour (x y : I → ℝ) (hx : ∀ k, |x k| ≤ 1) (hy : ∀ k, |y k| ≤ 1)
    (p : Fin 4 → I → ℝ) (hp : ∀ i k, 0 ≤ p i k) (norm : ∀ i, ∑ k, p i k = 1)
    (low : ∀ i b, ∑ k, p i k * test (x k) (y k) i b < 1/2) :
    4 ≤ Fintype.card I := by
  have h : ∀ i b, 1 ≤ ∑ k, used (x k) (y k) i b := by
    intro i b
    obtain ⟨k,hk⟩ := someGood _ _ (hp i) (norm i) (low i b)
    have t := single_le_sum (f := fun j => used (x j) (y j) i b)
      (fun _ _ => Nat.zero_le _) (mem_univ k)
    simpa only [used,ite_eq_left hk] using t
  have big : (8:ℕ) ≤ ∑ i : Fin 4, ∑ b : Bool, ∑ k, used (x k) (y k) i b := by
    have z := sum_le_sum (s := (univ : Finset (Fin 4))) (fun i _ =>
      sum_le_sum (s := (univ : Finset Bool)) (fun b _ => h i b))
    simpa using z
  have small := sum_le_sum (s := (univ : Finset I))
    (fun k _ => atom _ _ (hx k) (hy k))
  rw [sum_comm] at small
  simp_rw [sum_comm (s := (univ : Finset I)) (t := (univ : Finset Bool))] at small
  simp only [sum_const,card_univ,smul_eq_mul] at small
  omega

theorem robustness (d z : ℝ) (h : z ≤ 2186/1000) (tv : d ≤ 224/10000) :
    z+14*d-2 < 1/2 := by linarith

end Inside533.Memory

#print axioms Inside533.Memory.pairCap
#print axioms Inside533.Memory.atom
#print axioms Inside533.Memory.someGood
#print axioms Inside533.Memory.atLeastFour
#print axioms Inside533.Memory.robustness
