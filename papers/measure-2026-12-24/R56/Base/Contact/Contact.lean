import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R55. Algebraic checks for the ordered Dirac channel. The spacetime
evolution and operator estimates in the accompanying paper are analytic.
-/

namespace OrderedContact
noncomputable section

/-- In the velocity eigenbasis only the +- and -+ amplitudes
contribute to normal current. Reflection cancels each complex pair. -/
theorem no_flux (x y x' y' : ℝ) (hx : x' = -x) (hy : y' = -y) :
    2*(x^2+y^2) - 2*(x'^2+y'^2) = 0 := by
  rw [hx,hy]
  ring

/-- Write the local eigenspinors as (c,s) and (-s,c), and take the
velocity matrix to interchange the two spinor entries. -/
theorem eigenbasis {c s q b w : ℝ} (hn : c^2+s^2=1)
    (hq : q=w*(2*c*s)) (hb : b=w*(c^2-s^2)) :
    (b*c+q*s = w*c ∧ q*c-b*s = w*s) ∧
    (-b*s+q*c = w*s ∧ -q*s-b*c = -w*c) ∧
    (w*s = q*c-b*s ∧ w*c = q*s+b*c) := by
  rw [hq,hb]
  have u := congrArg (fun x : ℝ => w*c*x) hn
  have v := congrArg (fun x : ℝ => w*s*x) hn
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith only [u,v]

/-- The correction along the other eigenvector cancels the full
first-order transport defect, including rotation of the spinor. -/
theorem cancellation {w : ℝ} (hw : 0 < w) (alpha b f fp : ℝ) :
    alpha*f+(b/w)*fp -
      2*w*(alpha/(2*w)*f + b/(2*w^2)*fp) = 0 := by
  field_simp
  ring

/-- One step of the higher order construction in the rotating basis.
The first row is integrated, while the second row sets the next coefficient. -/
theorem recursion {w : ℝ} (hw : 0 < w) (alpha c v g h gy hy ht : ℝ) :
    ((alpha*h - c*hy) - alpha*h + c*hy = 0) ∧
    (ht + alpha*g + c*gy - 2*v*hy -
      2*w*((ht + alpha*g + c*gy - 2*v*hy)/(2*w)) = 0) := by
  constructor
  · ring
  · rw [mul_div_cancel₀ _ (mul_pos zero_lt_two hw).ne', sub_self]

/-- In a common real basis the imaginary correction is orthogonal in
the real norm. Normalization never divides by a number below one. -/
theorem normalization (d : ℝ) : 1 ≤ 1+d^2 := by
  linarith only [sq_nonneg d]

/-- Position of the second rank in a four-body ordered chamber. The
two blanks may occur in either order to its right. -/
theorem second {x y a b : ℝ} (hx : x < y) (ha : y < a) (hb : y < b) :
    min (max x y) (min a b) = y := by
  rw [max_eq_right hx.le, min_eq_left (le_min ha.le hb.le)]

/-- Bounds for the unnormalized one-packet residual coefficient. -/
theorem residual {A B dA dB alpha L₁ L₂ : ℝ}
    (ha : A ≤ 5/2) (hb : B ≤ 1/2) (hda : dA ≤ 60) (hdb : dB ≤ 11)
    (hα : alpha ≤ 5) (hα₀ : 0 ≤ alpha)
    (h₁ : 0 ≤ L₁) (h₁' : L₁ ≤ 20000)
    (h₂ : 0 ≤ L₂) (h₂' : L₂ ≤ 700000000) :
    dA + alpha*A + (dB+alpha*B+2*A)*L₁ + 2*B*L₂ ≤ 700400080 := by
  have s : dB+alpha*B+2*A ≤ 20 := by
    linarith only [hdb, ha, hα, mul_le_mul_of_nonneg_left hb hα₀]
  linarith only [hda,hα,mul_le_mul_of_nonneg_left ha hα₀,h₁',h₂',
    mul_le_mul_of_nonneg_right s h₁,mul_le_mul_of_nonneg_right hb h₂]

/-- Conditional on the integrated residual and preparatory projection
bounds. The count includes 4912 extra blank meetings. -/
theorem network {T D C : ℝ} (ht : 0 ≤ T) (hT : T ≤ 44/100)
    (hd : D ≤ 700400080) (hc : C ≤ 20003) :
    2*(29472+4912)*(T*D+C)/10^20 < 22/10^8 := by
  linarith only [hT,hc,mul_le_mul_of_nonneg_left hd ht]

theorem refined_network {flight projection : ℝ}
    (hf : flight < 81/10^12) (hp : projection < 173/10^10) :
    flight + projection < 174/10^10 := by
  linarith only [hf,hp]

/-- Final norm bound from the free-flight kernel, band approximation,
and the two localization tails. -/
theorem obstruction {K E : ℝ}
    (hk : K ≤ 1000000/6 * (2*(1/2000)/(1/10)+(4+2/10)/(1000000*(1/2000))))
    (he : E ≤ 41/1000000) :
    2*(1/10000)*K + E + 2/100 < 64/100 := by
  linarith only [hk, he]

#print axioms no_flux
#print axioms eigenbasis
#print axioms cancellation
#print axioms recursion
#print axioms normalization
#print axioms second
#print axioms residual
#print axioms network
#print axioms refined_network
#print axioms obstruction
end
end OrderedContact
