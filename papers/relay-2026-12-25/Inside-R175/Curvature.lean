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
namespace Curvature

theorem interpolate (a b c d e f : ℝ)
    (x : a+b+c=d) (y : a+2*b+4*c=e) (z : a+3*b+9*c=f) :
    a = 3*d-3*e+f := by
  linarith

theorem coefficient (a b c d : ℝ)
    (s : 2*b+a=0) (t : 2*d+c=0) :
    (a-b+c-d)/3=(a+c)/2 := by
  linarith

variable {E : Type*} [Zero E]

structure Planes (E : Type*) [Zero E] where
  P : E → E → ℝ
  Q : E → E → ℝ
  R : E → ℝ
  S : E → ℝ
  first : ∀ z, P 0 z = 0
  second : ∀ y, Q y 0 = 0
  third : R 0 = 0
  fourth : S 0 = 0
  same : ∀ y z, P y z = Q y z
  other : ∀ y z, Q y z = R y + S z

theorem vanish (D : Planes E) (y z : E) : D.P y z = 0 ∧ D.Q y z = 0 := by
  have r := D.other y 0
  rw [D.second,D.fourth] at r
  have s := D.other 0 z
  rw [← D.same,D.first,D.third] at s
  rw [D.same,D.other]
  constructor <;> linarith

theorem scale (f g : ℝ → ℝ) (df : ∀ t, HasDerivAt f (g t) t)
    (h : ∀ t, t * g t = 0) : f 1 = f 0 := by
  have c : ∀ t ∈ Ioi (0:ℝ), HasDerivAt f 0 t := by
    intro t ht
    have e := (mul_eq_zero.mp (h t)).resolve_left (ne_of_gt ht)
    exact e ▸ df t
  have eq : ∀ t ∈ Ioi (0:ℝ), f t = f 1 := by
    intro t ht
    exact isOpen_Ioi.is_const_of_deriv_eq_zero isPreconnected_Ioi
      (fun u hu => (c u hu).differentiableAt.differentiableWithinAt)
      (fun u hu => (c u hu).deriv) ht (show (1:ℝ) ∈ Ioi 0 from mem_Ioi.mpr zero_lt_one)
  have a : Tendsto f (nhdsWithin 0 (Ioi 0)) (nhds (f 0)) :=
    (df 0).continuousAt.continuousWithinAt
  have b : Tendsto f (nhdsWithin 0 (Ioi 0)) (nhds (f 1)) :=
    tendsto_const_nhds.congr' (eventually_mem_nhdsWithin.mono fun t ht => (eq t ht).symm)
  exact tendsto_nhds_unique b a

theorem eliminates (D : Planes E) (f g : ℝ → ℝ) (df : ∀ t, HasDerivAt f (g t) t)
    (y z : ℝ → E)
    (along : ∀ t, t * g t = D.P (y t) (z t) + D.Q (y t) (z t)) :
    f 1 = f 0 := by
  refine scale f g df ?_
  intro t
  obtain ⟨p,q⟩ := vanish D (y t) (z t)
  rw [along,p,q,add_zero]

end Curvature
#print axioms Curvature.interpolate
#print axioms Curvature.coefficient
#print axioms Curvature.vanish
#print axioms Curvature.scale
#print axioms Curvature.eliminates
