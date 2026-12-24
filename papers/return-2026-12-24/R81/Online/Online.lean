import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Online
open Finset
noncomputable section

-- A weight allocation in nonincreasing rank order cannot beat a top sum.
theorem splitBound {a b u v : ℝ} (h : b≤a) (hu : u≤1)
    (mass : u+v≤1) (bp : 0≤b) :
    u*a+v*b ≤ a := by
  linarith only [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr h),
    mul_nonneg (sub_nonneg.mpr mass) bp]

theorem first {a b x y : ℝ} (ha : 0≤a) (hx : 0≤x)
    (ba : b≤a) (by0 : 0≤b) (yx : y≤x) :
    b*y ≤ a*x ∧ a*y ≤ a*x := by
  exact ⟨(mul_le_mul_of_nonneg_left yx by0).trans (mul_le_mul_of_nonneg_right ba hx),
    mul_le_mul_of_nonneg_left yx ha⟩

theorem second {a b x y : ℝ} (bp : 0≤b) (xp : 0≤x) (ba : b≤a) (yx : y≤x) :
    b*y ≤ max (b*x) (a*y) ∧ max (b*x) (a*y) ≤ a*x := by
  exact ⟨(mul_le_mul_of_nonneg_left yx bp).trans (le_max_left _ _),
    max_le (mul_le_mul_of_nonneg_right ba xp)
      (mul_le_mul_of_nonneg_left yx (bp.trans ba))⟩

theorem ratio {I : Type*} [Fintype I] (a b : I → ℝ) (h : ∀ i, 0<a i)
    (A S v : ℝ) (ha : 0<A) (hs : 0<S) :
    (∑ i, max ((A*v)*a i) (A*b i))/(A*S) =
      ∑ i, (a i/S)*max v (b i/a i) := by
  rw [div_eq_mul_inv,Finset.sum_mul]
  apply sum_congr rfl
  intro i _
  have w := h i
  rcases le_total v (b i/a i) with e|e
  · have f := mul_le_mul_of_nonneg_left ((le_div_iff₀ w).mp e) ha.le
    rw [max_eq_right e,max_eq_right (show A*v*a i ≤ A*b i by linarith only [f])]
    field_simp
  · have f := mul_le_mul_of_nonneg_left ((div_le_iff₀ w).mp e) ha.le
    rw [max_eq_left e,max_eq_left (show A*b i ≤ A*v*a i by linarith only [f])]
    field_simp

def decision (x : ℝ) := max 0 x / 4 + max (1/2) x / 2 + max 1 x / 4

theorem nextValue : decision 0 = 1/2 := by
  unfold decision
  norm_num [max_def]

theorem noAccess : decision (decision 0) = 5/8 := by
  rw [nextValue]
  unfold decision
  norm_num [max_def]

theorem access : (1:ℝ)/2*((3/4)^2-(1/4)^2)+(1-(3/4)^2)=11/16 := by
  norm_num

theorem sixCells :
    let fit := (15:ℝ)/9-1
    (2/3)^2*(1+fit*(5/8))=17/27 ∧
    (2/3)^2*(1+fit*(11/16))=35/54 ∧
    (35:ℝ)/54-17/27=1/54 := by norm_num

end
end Online

#print axioms Online.splitBound
#print axioms Online.first
#print axioms Online.second
#print axioms Online.ratio
#print axioms Online.nextValue
#print axioms Online.noAccess
#print axioms Online.access
#print axioms Online.sixCells
