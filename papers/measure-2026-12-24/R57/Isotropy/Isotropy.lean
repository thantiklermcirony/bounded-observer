import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Scalar and diagonal algebra of the isotropic test. The spatial current,
availability of its jets and identification of the material energy are
inputs. No inverse gravitational Hessian is used.
-/
namespace IsotropicResponse
noncomputable section

theorem shear_shape {a d ap dp u v t : ℝ} (ht : t ≠ 0)
    (htr : d*ap-a*dp = t) (hs : d*u-a*v = -2*t) (hm : dp*u-ap*v = 0) :
    u = -2*ap ∧ v = -2*dp := by
  constructor
  · apply mul_left_cancel₀ ht
    rw [← htr] at hs ⊢
    linear_combination ap * hs - a * hm
  · apply mul_left_cancel₀ ht
    rw [← htr] at hs ⊢
    linear_combination dp * hs - d * hm

abbrev Diag := ℝ × ℝ × ℝ
def cross (a b : Diag) : Diag :=
  ((a.2.1*b.2.2+a.2.2*b.2.1)/2, (a.1*b.2.2+a.2.2*b.1)/2, (a.1*b.2.1+a.2.1*b.1)/2)

/-- Group the differentiated exterior product, with S,T denoting the
images of the two test directions under L. -/
theorem variation (ap dp : ℝ) (S T uS uT vS vT : Diag) :
    cross vS (ap • T) + cross (dp • S) uT - cross vT (ap • S) - cross (dp • T) uS =
    cross (ap • vS - dp • uS) T - cross (ap • vT - dp • uT) S := by
  ext <;> simp [cross] <;> ring

def diagnostic (b c : Diag) : ℝ := 2*b.1+2*b.2.1-2*b.2.2+4*c.1

/-- Eliminate all entries of the two unknown differentiated shear maps. -/
theorem contraction (η : ℝ) (v w : Diag) :
    diagnostic (cross (η,-η,0) (1,0,0) - cross v (1,1,1))
      (cross v (0,1,0) - cross w (1,0,0)) = η := by
  simp [diagnostic, cross]
  ring

theorem response {a d ap dp app dpp t η : ℝ}
    (htr : d*ap-a*dp = t) (hd : d*app-a*dpp = 0)
    (hj : η = -2*(ap*dpp-dp*app)) :
    2*t*app = -a*η ∧ 2*t*dpp = -d*η := by
  rw [← htr, hj]
  constructor
  · linear_combination 2*ap*hd
  · linear_combination 2*dp*hd

theorem zero_test {a d ap dp app dpp t : ℝ} (ht : t ≠ 0)
    (htr : d*ap-a*dp = t) (hd : d*app-a*dpp = 0)
    (hj : 0 = -2*(ap*dpp-dp*app)) :
    app = 0 ∧ dpp = 0 := by
  have h := response htr hd hj
  simpa [ht] using h

variable {a p ρ : ℝ → ℝ} {x y t η app : ℝ}

/-- Rate and density differentiated along the same homogeneous curve. -/
theorem slope (ha : a x ≠ 0) (hp : HasDerivAt a (p x) x)
    (hr : HasDerivAt ρ (-3*a x) x) :
    deriv (fun z => (a z/2)^2) x / deriv ρ x = -p x/6 := by
  rw [((hp.div_const 2).fun_pow 2).deriv, hr.deriv]
  norm_num
  field_simp
  ring

theorem running (ha : a x ≠ 0) (ht : t ≠ 0)
    (hp : HasDerivAt p app x) (hr : HasDerivAt ρ (-3*a x) x)
    (hj : 2*t*app = -a x*η) :
    deriv (fun z => -(p z)/6) x / deriv ρ x = -η/(36*t) := by
  rw [(hp.fun_neg.div_const 6).deriv, hr.deriv]
  field_simp
  linarith

theorem constant_on {f : ℝ → ℝ} {s : Set ℝ} (hs : Convex ℝ s)
    (hx : x ∈ s) (hy : y ∈ s) (hd : ∀ z ∈ s, HasDerivAt f 0 z) : f y = f x := by
  have hd' : ∀ z ∈ s, HasDerivWithinAt f ((fun _ => (0:ℝ)) z) s z :=
    fun z hz => (hd z hz).hasDerivWithinAt
  have h := hs.norm_image_sub_le_of_norm_hasDerivWithin_le hd' (C := 0) (by simp) hx hy
  simpa only [Real.norm_eq_abs, zero_mul, abs_nonpos_iff, sub_eq_zero] using h

/-- The integrated result remains valid when p vanishes or density is not
a local coordinate. No division by the expansion rate in this statement. -/
theorem affine {s : Set ℝ} (hs : Convex ℝ s) (hx : x ∈ s) (hy : y ∈ s)
    (hp : ∀ z ∈ s, HasDerivAt a (p z) z)
    (hz : ∀ z ∈ s, HasDerivAt p 0 z)
    (hr : ∀ z ∈ s, HasDerivAt ρ (-3*a z) z) :
    (a y/2)^2 - (a x/2)^2 = (-p x/6)*(ρ y-ρ x) := by
  let g := fun z => (a z/2)^2 - (-p x/6)*ρ z
  have dg : ∀ z ∈ s, HasDerivAt g 0 z := by
    intro z h
    convert (((hp z h).div_const 2).fun_pow 2).fun_sub
      ((hr z h).const_mul (-p x/6)) using 1
    rw [constant_on hs hx h hz]
    norm_num
    ring
  have eq := constant_on hs hx hy dg
  unfold g at eq
  linarith

#print axioms shear_shape
#print axioms variation
#print axioms contraction
#print axioms response
#print axioms zero_test
#print axioms slope
#print axioms running
#print axioms constant_on
#print axioms affine
end
end IsotropicResponse
