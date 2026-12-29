import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Four407

noncomputable def P (z : ℝ) := 1/2 + (z-1/4) - 4/9*(z-1/4)^2

theorem majorant (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) : x ≤ P (x^2) := by
  have q : P (x^2) - x = 4/9 * (x-1/2)^2 * (1-x) * (2+x) := by unfold P; ring
  have h : 0 ≤ 1-x := by linarith
  apply sub_nonneg.mp
  rw [q]
  positivity

theorem projectionMoments (a b c : ℝ) (hab : a^2+b^2=1) (hc : c^2=3)
    (u v w : ℝ) (hu : u = b^2) (hv : v = ((b-c*a)/2)^2)
    (hw : w = ((b+c*a)/2)^2) :
    u+v+w=3/2 ∧ u^2+v^2+w^2=9/8 := by
  subst u v w
  constructor
  · linarith [congrArg (fun x => x * a^2) hc]
  · have h4 : c^4=9 := by rw [show c^4 = (c^2)^2 by ring, hc]; norm_num
    have h : (a^2+b^2)^2=1 := by rw [hab]; norm_num
    linarith only [h, congrArg (fun x => x*a^4) h4,
      congrArg (fun x => x*a^2*b^2) hc]

theorem branchBound (r u v w x y z : ℝ)
    (one : u+v+w=3/2) (two : u^2+v^2+w^2=9/8)
    (hx : x^2=1-r^2*u) (hy : y^2=1-r^2*v) (hz : z^2=1-r^2*w)
    (lx : 0 ≤ x) (ly : 0 ≤ y) (lz : 0 ≤ z)
    (mx : x ≤ 1) (my : y ≤ 1) (mz : z ≤ 1) :
    (x+y+z)/3+r ≤ 5/3 := by
  have a := majorant x lx mx
  have b := majorant y ly my
  have c := majorant z lz mz
  rw [hx] at a
  rw [hy] at b
  rw [hz] at c
  unfold P at a b c
  have h : 0 ≤ (1-r)^2*((r+1)^2+3) := by positivity
  linarith only [a,b,c,h,congrArg (fun t => r^2*t) one,
    congrArg (fun t => r^4*t) two]

theorem aggregate {ι : Type*} (s : Finset ι) (p v r : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (unit : ∑ i ∈ s, p i = 1)
    (branch : ∀ i ∈ s, v i + r i ≤ 5/3)
    (W y : ℝ) (hW : W ≤ ∑ i ∈ s, p i * v i)
    (hy : y ≤ ∑ i ∈ s, p i * r i) : (2+W+y)/4 ≤ 11/12 := by
  have q : (∑ i ∈ s, p i * v i) + (∑ i ∈ s, p i * r i) ≤
      (∑ i ∈ s, p i) * (5/3) := by
    rw [← Finset.sum_add_distrib, Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i hi
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (branch i hi) (hp i hi)
  rw [unit] at q
  linarith

end Four407

#print axioms Four407.majorant
#print axioms Four407.projectionMoments
#print axioms Four407.branchBound
#print axioms Four407.aggregate
