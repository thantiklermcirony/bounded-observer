import Mathlib.RingTheory.Polynomial.RationalRoot
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
noncomputable section
open Polynomial IsFractionRing
namespace Arithmetic
theorem descending (k : ℤ) (n m : ℕ) (hn : 0 < n) (lt : n < m)
    (eq : (n:ℤ)^2+(m:ℤ)^2 = k*n*m) : False := by
  induction n using Nat.strong_induction_on generalizing m with
  | ind n ih =>
  have np : 0 < (n:ℤ) := by exact_mod_cast hn
  have lm : (n:ℤ) < m := by exact_mod_cast lt
  have mp : 0 < (m:ℤ) := lt_trans np lm
  have key : (k*n-m)*m = (n:ℤ)^2 := by linarith
  have pp : 0 < k*n-m := by
    apply pos_of_mul_pos_left _ mp.le
    rw [key]; positivity
  have sl : k*n-m < n := by
    apply lt_of_mul_lt_mul_right _ mp.le
    rw [key]; nlinarith
  let u := (k*n-m).toNat
  have eu : (u:ℤ) = k*n-m := Int.toNat_of_nonneg pp.le
  have ue : (u:ℤ)^2+(n:ℤ)^2 = k*u*n := by
    rw [eu]
    linear_combination eq
  have ul : u < n := by exact_mod_cast (show (u:ℤ) < n by rw [eu]; exact sl)
  have up : 0 < u := by exact_mod_cast (show (0:ℤ) < u by rw [eu]; exact pp)
  exact ih u ul n up ul ue

def value (n m : ℕ) : ℚ := 2*n*m/((n:ℚ)^2+(m:ℚ)^2)
theorem survives {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (h : n ≠ m)
    (P : ℤ[X]) (c : P.coeff 0 = -2) : aeval (value n m) P ≠ 0 := by
  intro zero
  have d := num_dvd_of_is_root zero
  rw [c] at d
  obtain ⟨z,hz⟩ := d
  let N := num ℤ (value n m)
  let D : ℤ := den ℤ (value n m)
  have dv : (N:ℚ)/(D:ℚ) = value n m := by
    simpa [N,D] using mk'_num_den' ℤ (value n m)
  have dn : D ≠ 0 := nonZeroDivisors.ne_zero (den ℤ (value n m)).property
  have dp : (D:ℚ) ≠ 0 := by exact_mod_cast dn
  have l : (n:ℤ)^2+(m:ℤ)^2 = (-z*D)*n*m := by
    have mp : 0 < (m:ℚ) := by positivity
    have q : (N:ℚ)*z = -2 := by exact_mod_cast hz.symm
    unfold value at dv
    field_simp at dv
    have t : (n:ℚ)^2+(m:ℚ)^2 = (-z*(D:ℚ))*n*m := by
      linear_combination (-z/2)*dv + ((n:ℚ)^2+(m:ℚ)^2)/2*q
    exact_mod_cast t
  rcases lt_or_gt_of_ne h with t|t
  · exact descending _ _ _ hn t l
  · exact descending (-z*D) _ _ hm t (by linarith)
end Arithmetic

#print axioms Arithmetic.descending
#print axioms Arithmetic.survives
