import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Motion
noncomputable section

-- One contribution to energy and momentum continuity. Sum over components.
theorem currents (v u tt tx xx f : ℝ) (pde : tt = xx - f) :
    (v*tt + u*tx + f*v) + (-tx*u - v*xx) = 0 ∧
    (-tt*u - v*tx) + (v*tx + u*xx - f*u) = 0 := by
  rw [pde]
  constructor <;> ring

-- The first moment x e - t p has flux x p - t stress when j=p.
theorem moment (x t e_t j_x p_t stress_x j p : ℝ)
    (h : e_t + j_x = 0) (m : p_t + stress_x = 0) (eq : j=p) :
    (x*e_t - p - t*p_t) + (j + x*j_x - t*stress_x) = 0 := by
  linear_combination x*h - t*m + eq

-- A change of coordinates T=γ(t-bx), X=γ(x-bt).
theorem wave (tt tx xx γ b : ℝ) (h : γ^2*(1-b^2)=1) :
    γ^2*(tt-2*b*tx+b^2*xx) - γ^2*(b^2*tt-2*b*tx+xx) = tt - xx := by
  linear_combination (tt-xx)*h

theorem centre (t b γ : ℝ) (h : γ^2*(1-b^2)=1) :
    γ*(b*t-b*t)=0 ∧ γ*(γ*(t-b*(b*t)))=t := by
  constructor
  · ring
  · linear_combination t*h

-- For h=4 atan z, multiply the sine-Gordon residual by (1+z^2)^2/4.
theorem breath (z s tt xx v u : ℝ)
    (a : tt= -4*z) (b : xx=4*z*(1-2*s^2)) (c : v^2=4*(s^2-z^2))
    (d : u^2=4*z^2*(1-s^2)) :
    (1+z^2)*(tt-xx)-2*z*(v^2-u^2)+8*z*(1-z^2)=0 := by
  rw [a,b,c,d]
  ring

-- Difference of a-accelerations from a local r probe, at opposite clock phases.
theorem probe (g r h : ℝ) :
    (-4*g*r^2-8*g*r*Real.sin (h+g*r^2)) -
    (-4*g*r^2-8*g*r*Real.sin (-h+g*r^2)) =
    -16*g*r*Real.sin h*Real.cos (g*r^2) := by
  rw [Real.sin_add,Real.sin_add,Real.sin_neg,Real.cos_neg]
  ring

-- Quartic Lagrangian correction a v^4+b v^2 u^2+d u^4.
def mismatch (a b d v u : ℝ) :=
  v*(-u+2*b*v^2*u+4*d*u^3)+u*(v+4*a*v^3+2*b*v*u^2)

theorem currentsSelect (a b d : ℝ)
    (x : mismatch a b d 1 1=0) (y : mismatch a b d 2 1=0) :
    b= -2*a ∧ d=a ∧ ∀ v u : ℝ,
    a*v^4+b*v^2*u^2+d*u^4=a*(v^2-u^2)^2 := by
  unfold mismatch at x y
  have hb : b= -2*a := by linarith
  have hd : d=a := by linarith
  refine ⟨hb,hd,?_⟩
  intro v u
  rw [hb,hd]
  ring

theorem oneExtra (a b d : ℝ)
    (x : mismatch a b d 1 1=0) (y : mismatch a b d 2 1=0)
    (speed : 1-2*b=1+12*a) : a=0 ∧ b=0 ∧ d=0 := by
  obtain ⟨hb,hd,_⟩ := currentsSelect a b d x y
  constructor
  · linarith
  · constructor <;> linarith

-- Three principal-symbol measurements without assuming a boost.
theorem characteristics (a b d : ℝ) (temporal : 1-2*b=1+12*a)
    (spatial : 1-12*d=1+2*b) (mixed : 8*b=0) : a=0 ∧ b=0 ∧ d=0 := by
  constructor
  · linarith
  · constructor <;> linarith

theorem missed (η u xx : ℝ) (e : η≠0) (s : u≠0) (c : xx≠0) :
    3*η*u^2*xx≠0 := by
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) e) (pow_ne_zero 2 s)) c

-- The added term k r^2(1-cos h)/2 is independent of gradients.
-- It changes the linearized r restoring term on the clock.
def restoring (k h : ℝ) := 2*Real.sin h + k*(1-Real.cos h)

theorem opposite (k h : ℝ) :
    restoring k h + restoring k (-h)=2*k*(1-Real.cos h) := by
  rw [restoring,restoring,Real.sin_neg,Real.cos_neg]
  ring

theorem turningPoint (k : ℝ) :
    restoring k Real.pi = 2*k := by
  rw [restoring,Real.sin_pi,Real.cos_pi]
  ring

theorem identify (k l h : ℝ) (c : Real.cos h ≠ 1)
    (p : restoring k h + restoring k (-h) = restoring l h + restoring l (-h)) :
    k=l := by
  rw [opposite,opposite] at p
  have e : (k-l)*(1-Real.cos h)=0 := by linear_combination p/2
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr (Ne.symm c)))

end
end Motion

#print axioms Motion.currents
#print axioms Motion.moment
#print axioms Motion.wave
#print axioms Motion.centre
#print axioms Motion.breath
#print axioms Motion.probe
#print axioms Motion.currentsSelect
#print axioms Motion.oneExtra
#print axioms Motion.characteristics
#print axioms Motion.missed
#print axioms Motion.opposite
#print axioms Motion.turningPoint
#print axioms Motion.identify
