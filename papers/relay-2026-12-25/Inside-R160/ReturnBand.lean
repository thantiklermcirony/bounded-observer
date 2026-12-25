import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ReturnBand
open Finset

/-- x and y are the components of the second moment after aligning the first.
    v is the variance of the aligned real part. -/
theorem doubleTime (s x y v : ℝ) (h : x = 2*s-1+2*v) :
    x*x+y*y-(2*s-1)^2 = 4*(2*s-1)*v+4*v^2+y^2 := by
  rw [h]
  ring

theorem exact (s x y v : ℝ) (hs : 1/2 < s) (hv : 0 ≤ v)
    (h : x = 2*s-1+2*v) (e : x*x+y*y=(2*s-1)^2) : v = 0 := by
  by_contra hy
  have z : 0 < v := lt_of_le_of_ne hv (Ne.symm hy)
  have u : 0 < 2*s-1 := by linarith
  nlinarith [doubleTime s x y v h, mul_pos u z, sq_nonneg y, sq_nonneg v]

theorem equalParts {ι : Type*} [Fintype ι] (f : ι → ℝ) (u : ℝ)
    (h : ∑ i, (f i-u)^2 = 0) (j : ι) : f j = u := by
  have e : (f j-u)^2 ≤ ∑ i, (f i-u)^2 :=
    single_le_sum (f:=fun i => (f i-u)^2) (fun i _ => sq_nonneg _) (mem_univ j)
  nlinarith [sq_nonneg (f j-u)]

theorem twoSigns (x u y : ℝ) (a : x^2+y^2=1) (b : u^2+y^2=1) :
    x=u ∨ x= -u := by
  have h : (x-u)*(x+u)=0 := by nlinarith
  rcases mul_eq_zero.mp h with h|h
  · left; linarith
  · right; linarith

theorem equalCounts (p q : ℕ) (v : ℝ) (hv : 0 < v)
    (h : (p:ℝ)*v+(q:ℝ)*(-v)=0) : p=q := by
  have h1 : (p:ℝ)=(q:ℝ) := mul_right_cancel₀ (ne_of_gt hv) (by linarith : (p:ℝ)*v=(q:ℝ)*v)
  exact_mod_cast h1

theorem loss (within cross observed err : ℝ) (he : 1/2-err ≤ observed)
    (h : observed = 1/2-within+cross) : within ≤ cross+err := by linarith

theorem width (D u N budget : ℝ) (h : 2*(2/15*u) ≤ N^2*D)
    (e : D ≤ budget) : u ≤ 15/4*N^2*budget := by
  linarith [mul_le_mul_of_nonneg_left e (sq_nonneg N)]

theorem ifSmall (x B : ℝ) (h : min (x^2) 1 ≤ B) (hb : B < 1) :
    x^2 ≤ B := by
  rcases le_total (x^2) 1 with a|a
  · rwa [min_eq_left a] at h
  · rw [min_eq_right a] at h
    linarith

theorem untagged {n : ℝ} (hn : 1 < n) (s o : ℝ) :
    (n*(s+o/n^2)+(1-o/n))/(n+1) = (1+n*s)/(n+1) := by
  have h : 0 < n := by linarith
  field_simp
  ring

theorem simple (s o : ℝ) : ((s+o)+(1-o))/2 = (1+s)/2 := by ring

theorem contrast {n : ℝ} (hn : 1 < n) :
    n^2/(n^2-1)*(1-1/n) = n/(n+1) := by
  have h : 0 < n := by linarith
  have h2 : 0 < n^2-1 := by nlinarith
  field_simp
  ring

theorem countLeakage {n : ℝ} (hn : 1 < n) :
    ((n+1)*(1/(n+1))-1)/n = 0 ∧ ((n+1)*0-1)/n = -(1/n) := by
  have h : 0 < n := by linarith
  constructor <;> field_simp <;> ring

end ReturnBand
#print axioms ReturnBand.doubleTime
#print axioms ReturnBand.exact
#print axioms ReturnBand.equalParts
#print axioms ReturnBand.twoSigns
#print axioms ReturnBand.equalCounts
#print axioms ReturnBand.loss
#print axioms ReturnBand.width
#print axioms ReturnBand.ifSmall
#print axioms ReturnBand.untagged
#print axioms ReturnBand.simple
#print axioms ReturnBand.contrast
#print axioms ReturnBand.countLeakage
