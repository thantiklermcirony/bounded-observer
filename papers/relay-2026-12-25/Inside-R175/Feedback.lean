import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Set Filter
noncomputable section
namespace Feedback
open Topology

theorem slope (s n n₁ n₂ g w w₁ w₂ a : ℝ)
    (norm : w*n^2=1) (x : w₁*n+2*w*n₁=0)
    (y : w₂*n+2*w*n₂=0) (coef : 2*w*a=g*w₁+2*s*w₂) :
    (g+s*a)*n=g*n-g*s*n₁-2*s^2*n₂ := by
  have hw : w ≠ 0 := by
    intro r
    rw [r,zero_mul] at norm
    norm_num at norm
  apply mul_left_cancel₀ (show 2*w ≠ 0 by exact mul_ne_zero (by norm_num) hw)
  linear_combination s*n*coef + g*s*x + 2*s^2*y

theorem obstruction (s g c : ℝ)
    (u a k z y t : ℝ → ℝ) (p q r : ℝ)
    (du : HasDerivAt u (-g*c) 0) (da : HasDerivAt a p 0)
    (dk : HasDerivAt k s 0) (dz : HasDerivAt z q 0)
    (dy : HasDerivAt y 0 0) (dt : HasDerivAt t r 0)
    (atK : k 0 = 0) (atY : y 0 = 0) (atZ : z 0 = c) :
    HasDerivAt (fun b => u b - a b * (k b * z b - t b * y b))
      (-(g+s*a 0)*c) 0 := by
  have h := du.sub (da.mul ((dk.mul dz).sub (dt.mul dy)))
  simp only [Pi.sub_apply,Pi.mul_apply,atK,atY,atZ] at h
  convert h using 1
  ring

theorem necessary (s g c : ℝ)
    (u a k z y t : ℝ → ℝ) (p q r : ℝ)
    (du : HasDerivAt u (-g*c) 0) (da : HasDerivAt a p 0)
    (dk : HasDerivAt k s 0) (dz : HasDerivAt z q 0)
    (dy : HasDerivAt y 0 0) (dt : HasDerivAt t r 0)
    (atK : k 0 = 0) (atY : y 0 = 0) (atZ : z 0 = c)
    (id : ∀ᶠ b in 𝓝 (0:ℝ), u b = a b * (k b * z b - t b * y b)) :
    (g+s*a 0)*c=0 := by
  have h := obstruction s g c u a k z y t p q r du da dk dz dy dt atK atY atZ
  have d : HasDerivAt (fun _ : ℝ => (0:ℝ)) (-(g+s*a 0)*c) 0 :=
    h.congr_of_eventuallyEq (id.mono (by intro b hb; exact (sub_eq_zero.mpr hb).symm))
  have e := d.unique (hasDerivAt_const (0:ℝ) (0:ℝ))
  linarith

theorem hidden (s n n₁ n₂ g a c : ℝ)
    (balance : (g+s*a)*n=g*n-g*s*n₁-2*s^2*n₂)
    (obstructionEq : (g+s*a)*c=0)
    (hc : c ≠ 0) : g*s*n₁ + 2*s^2*n₂ = g*n := by
  have h := (mul_eq_zero.mp obstructionEq).resolve_right hc
  rw [h,zero_mul] at balance
  linarith

theorem power (s n n₁ g p : ℝ) (gn : g ≠ 0) (nn : n ≠ 0)
    (exp : s*n₁=p*n) (h : g*s*n₁+2*s^2*0=g*n) : p=1 := by
  apply mul_right_cancel₀ (show g*n ≠ 0 from mul_ne_zero gn nn)
  linear_combination h - g*exp

theorem inverseRule (g a s c : ℝ)
    (h : 0 < g)
    (inverse : s*a=g) (e : (g+s*a)*c=0) : c = 0 := by
  rw [inverse] at e
  exact (mul_eq_zero.mp e).resolve_left (by positivity)

theorem estimate (c x e d : ℝ)
    (sep : d ≤ |x|) (res : |x*c| ≤ e) :
    d*|c| ≤ e := by
  rw [abs_mul] at res
  exact le_trans (mul_le_mul_of_nonneg_right sep (abs_nonneg _)) res

end Feedback
#print axioms Feedback.slope
#print axioms Feedback.obstruction
#print axioms Feedback.necessary
#print axioms Feedback.hidden
#print axioms Feedback.power
#print axioms Feedback.inverseRule
#print axioms Feedback.estimate
