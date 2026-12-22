import Peaks
noncomputable section
open Finset
namespace Certify

variable {I : Type*} [Fintype I]
variable (w c x y : I → ℝ) (X Y : ℝ)

def residual (i : I) := 1 - (c i)^2 - 2*X*x i - 2*Y*y i + X^2 + Y^2

theorem account (unit : ∑ i, w i = 1)
    (mx : ∑ i, w i*x i = X) (my : ∑ i, w i*y i = Y) :
    ∑ i, w i * residual c x y X Y i =
    1 - (∑ i, w i*(c i)^2) - X^2 - Y^2 := by
  have p i : w i * residual c x y X Y i =
      w i - w i*(c i)^2 - 2*X*(w i*x i) - 2*Y*(w i*y i) + X^2*w i + Y^2*w i := by
    unfold residual
    ring
  simp only [p,sum_add_distrib,sum_sub_distrib,← Finset.mul_sum,unit,mx,my]
  ring

omit [Fintype I] in
theorem nonneg (h : ∀ i, (c i)^2+(x i)^2+(y i)^2 ≤ 1) (i : I) :
    0 ≤ residual c x y X Y i := by
  unfold residual
  linarith [h i,sq_nonneg (x i-X),sq_nonneg (y i-Y)]

theorem rigidity (unit : ∑ i, w i = 1) (pos : ∀ i, 0 < w i)
    (mx : ∑ i, w i*x i = X) (my : ∑ i, w i*y i = Y)
    (h : ∀ i, (c i)^2+(x i)^2+(y i)^2 ≤ 1)
    (b : ℝ) (mc : ∑ i, w i*(c i)^2 = b^2)
    (tight : b^2+X^2+Y^2=1) (i : I) :
    x i = X ∧ y i = Y ∧ (c i = b ∨ c i = -b) := by
  have z : ∑ i, w i * residual c x y X Y i = 0 := by
    rw [account w c x y X Y unit mx my,mc]
    linarith
  have d := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j _ => mul_nonneg (pos j).le (nonneg c x y X Y h j))).mp z i (mem_univ i)
  have r := (mul_eq_zero.mp d).resolve_left (pos i).ne'
  unfold residual at r
  have u : x i = X := by nlinarith [h i,sq_nonneg (y i-Y)]
  have v : y i = Y := by nlinarith [h i,sq_nonneg (x i-X)]
  rw [u,v] at r
  refine ⟨u,v,?_⟩
  apply sq_eq_sq_iff_eq_or_eq_neg.mp
  linarith

theorem allTests (unit : ∑ i, w i = 1)
    (balanced : ∑ i, w i*c i = 0) (b : ℝ)
    (two : ∀ i, c i = b ∨ c i = -b) (f : ℝ → ℝ) :
    ∑ i, w i * f (c i) = (f b + f (-b))/2 := by
  by_cases z : b = 0
  · subst b
    have t i : c i = 0 := by simpa using two i
    simp [t,← Finset.sum_mul,unit]
  have p i : w i * f (c i) = (f b+f (-b))/2*w i +
      ((f b-f (-b))/(2*b))*(w i*c i) := by
    rcases two i with e|e <;> rw [e] <;> field_simp <;> ring
  simp only [p,sum_add_distrib,← Finset.mul_sum,unit,balanced,mul_one,mul_zero,add_zero]

end Certify

#print axioms Certify.account
#print axioms Certify.nonneg
#print axioms Certify.rigidity
#print axioms Certify.allTests
