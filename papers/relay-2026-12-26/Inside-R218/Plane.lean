import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

namespace Plane218

theorem ratio {f a : ℝ} (hf : 7/8 ≤ f) (ha : -1/4 ≤ a) (hb : a ≤ 1/4) :
    -2/7 ≤ a/f ∧ a/f ≤ 2/7 := by
  have hp : 0 < f := by linarith
  exact ⟨(le_div_iff₀ hp).2 (by linarith), (div_le_iff₀ hp).2 (by linarith)⟩

theorem curved {m a b : ℝ} (ha : -2/7 ≤ a) (hb : a ≤ 2/7)
    (hc : -4/7 ≤ b) (hd : b ≤ 4/7) :
    -32/49 ≤ (m^2+2*m*a+b)-(m+a)^2 ∧
    (m^2+2*m*a+b)-(m+a)^2 ≤ 32/49 := by
  constructor <;> nlinarith [sq_nonneg a]

theorem sign {x y z p q r : ℝ}
    (hxy : 10/7 ≤ y-x) (hyz : 10/7 ≤ z-y) (hxz : 38/7 ≤ z-x)
    (hp : -32/49 ≤ p-x^2) (hq : q-y^2 ≤ 32/49) (hr : -32/49 ≤ r-z^2) :
    0 < (y-x)*(r-q)-(z-y)*(q-p) := by
  have h₁ : q-p < (y-x)*(x+y+2) := by nlinarith
  have h₂ : (z-y)*(y+z-2) < r-q := by nlinarith
  have a : 0 < y-x := by linarith
  have b : 0 < z-y := by linarith
  have h₃ : (y-x)*(x+y+2) < (y-x)*(y+z-2) :=
    mul_lt_mul_of_pos_left (by linarith) a
  have h₄ := mul_lt_mul_of_pos_left (h₁.trans h₃) b
  have h₅ := mul_lt_mul_of_pos_left h₂ a
  linarith only [h₄,h₅]

theorem twoWindows {f F j J a b : ℝ} (hd : 0 < f*J-F*j)
    (h₁ : a*f+b*j=0) (h₂ : a*F+b*J=0) : a=0 ∧ b=0 := by
  have h : a*(f*J-F*j)=0 := by
    linarith only [congrArg (fun z : ℝ => z*J) h₁,congrArg (fun z : ℝ => z*j) h₂]
  have k : b*(f*J-F*j)=0 := by
    linarith only [congrArg (fun z : ℝ => z*F) h₁,congrArg (fun z : ℝ => z*f) h₂]
  exact ⟨(mul_eq_zero.mp h).resolve_right hd.ne',(mul_eq_zero.mp k).resolve_right hd.ne'⟩

theorem axial (x y z u v w a b c : ℝ) :
    (x*v-y*u)*(a*z+b*w+c)
      -(x*w-z*u)*(a*y+b*v)+(y*w-z*v)*(a*x+b*u) = (x*v-y*u)*c := by
  ring

theorem invisible {ι : Type} (I : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ I, 0 < w i) (hs : ∑ i ∈ I, w i*(x i)^2=0) :
    ∀ i ∈ I, x i=0 := by
  intro i hi
  have h : w i*(x i)^2 ≤ ∑ j ∈ I, w j*(x j)^2 :=
    Finset.single_le_sum (fun j hj => mul_nonneg (hw j hj).le (sq_nonneg (x j))) hi
  rw [hs] at h
  by_contra hx
  exact (not_lt_of_ge h) (mul_pos (hw i hi) (sq_pos_of_ne_zero hx))

theorem polarize {x y z : ℝ} (h : x+2*z+y=x+y) : z=0 := by
  linarith

theorem cancellation (t : ℝ) : (-1/2)*t+(1/4)*t+(1/4)*t=0 := by ring

end Plane218

#print axioms Plane218.ratio
#print axioms Plane218.curved
#print axioms Plane218.sign
#print axioms Plane218.twoWindows
#print axioms Plane218.axial
#print axioms Plane218.invisible
#print axioms Plane218.polarize
#print axioms Plane218.cancellation
