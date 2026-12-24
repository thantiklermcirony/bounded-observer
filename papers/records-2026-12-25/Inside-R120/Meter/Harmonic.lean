import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/- The spectral formula and flux law are inputs. Complete arithmetic
   characterization of the harmonics after that reduction. -/
namespace Harmonic

def x : ℕ → ℤ
  | 0 => 1
  | 1 => 3
  | n+2 => 6*x (n+1)-x n

def y : ℕ → ℤ
  | 0 => 0
  | 1 => 1
  | n+2 => 6*y (n+1)-y n

theorem step (k : ℕ) :
    x (k+1) = 3*x k + 8*y k ∧ y (k+1) = x k + 3*y k := by
  induction k with
  | zero => norm_num [x,y]
  | succ k ih =>
    change x (k+2) = 3*x (k+1)+8*y (k+1) ∧ y (k+2) = x (k+1)+3*y (k+1)
    rw [x, y, ih.1, ih.2]
    constructor <;> ring

theorem invariant (k : ℕ) : 0 < x k ∧ 0 ≤ y k ∧ x k ^ 2 - 8*y k ^ 2 = 1 := by
  induction k with
  | zero => norm_num [x,y]
  | succ k ih =>
    rw [(step k).1, (step k).2]
    rcases ih with ⟨a,b,c⟩
    refine ⟨by linarith,by linarith,?_⟩
    linear_combination c

theorem descend (a b : ℤ) (ha : 0 < a) (hb : 0 < b) (h : a^2 - 8*b^2 = 1) :
    0 < 3*a-8*b ∧ 0 ≤ 3*b-a ∧ 3*b-a < b ∧
    (3*a-8*b)^2 - 8*(3*b-a)^2 = 1 := by
  have f : 1 ≤ b := by omega
  have f2 : 1 ≤ b^2 := by nlinarith
  have lo : 8*b < 3*a := by
    by_contra z
    have u := mul_nonneg (show 0 ≤ 8*b-3*a by omega) (show 0 ≤ 8*b+3*a by omega)
    nlinarith only [u,h,f2]
  have hi : a ≤ 3*b := by
    by_contra z
    have u := mul_pos (show 0 < a-3*b by omega) (show 0 < a+3*b by omega)
    nlinarith only [u,h,f2]
  refine ⟨by omega,by omega,by omega,?_⟩
  linear_combination h

theorem exhaustive (a b : ℤ) (ha : 0 < a) (hb : 0 ≤ b) (h : a^2 - 8*b^2 = 1) :
    ∃ k : ℕ, x k = a ∧ y k = b := by
  by_cases z : b = 0
  · subst b
    have a1 : a = 1 := by nlinarith
    exact ⟨0,a1.symm,rfl⟩
  · obtain ⟨u,v,w,t⟩ := descend a b ha (by omega) h
    obtain ⟨k,c,d⟩ := exhaustive _ _ u v t
    refine ⟨k+1,?_,?_⟩
    · rw [(step k).1,c,d]
      ring
    · rw [(step k).2,c,d]
      ring
termination_by b.toNat
decreasing_by omega

theorem odd_form (k : ℕ) : ∃ j : ℤ, 0 ≤ j ∧ x k = 2*j+1 := by
  induction k with
  | zero => exact ⟨0,le_refl _,rfl⟩
  | succ k ih =>
    rcases ih with ⟨j,p,q⟩
    have s := (invariant k).2.1
    refine ⟨3*j+4*y k+1, by omega, ?_⟩
    rw [(step k).1,q]
    ring

theorem all_harmonics (n : ℤ) (hn : 0 ≤ n) :
    (∃ j : ℤ, 0 ≤ j ∧ j*(j+1)=2*n^2) ↔ (∃ k : ℕ, y k = n) := by
  constructor
  · rintro ⟨j,h,t⟩
    obtain ⟨k,_,b⟩ := exhaustive (2*j+1) n (by omega) hn (by linear_combination 4*t)
    exact ⟨k,b⟩
  · rintro ⟨k,rfl⟩
    obtain ⟨j,h,t⟩ := odd_form k
    have z := (invariant k).2.2
    rw [t] at z
    exact ⟨j,h,by nlinarith only [z]⟩

theorem growth (k : ℕ) : y k < y (k+1) := by
  have e := invariant k
  rw [(step k).2]
  omega

#print axioms step
#print axioms invariant
#print axioms descend
#print axioms exhaustive
#print axioms odd_form
#print axioms all_harmonics
#print axioms growth
end Harmonic
