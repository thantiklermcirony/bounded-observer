import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

namespace Exposure
noncomputable section

theorem invisible (l m r t b : ℝ) (h : l+r=2*b*m) :
    (l*(1-t)+2*b*(m*(1+t))+r*(1-t)) =
    (l+2*b*m+r) := by
  linear_combination -t*h

def box (F : ℝ → ℝ) (w x : ℝ) := F (x+w)-F x

def ramp (F G : ℝ → ℝ) (w x : ℝ) :=
    (x+w)*box F w x - (G (x+w)-G x)

theorem recover {F G f : ℝ → ℝ} (w : ℝ)
    (hf : ∀ x, HasDerivAt F (f x) x)
    (hg : ∀ x, HasDerivAt G (x*f x) x) (x : ℝ) :
    HasDerivAt (ramp F G w) (box F w x - w*f x) x := by
  have dx := (hasDerivAt_id' x).add_const w
  have df := ((hf (x+w)).comp x dx).sub (hf x)
  have dg := ((hg (x+w)).comp x dx).sub (hg x)
  have h := (dx.mul df).sub dg
  convert h using 1
  · rfl
  · simp only [box, Pi.sub_apply, Function.comp_apply]
    ring

theorem shift_law {A B f : ℝ → ℝ} {w : ℝ} (hw : 0 < w)
    (deriv : ∀ s, HasDerivAt B (A s - w*f s) s)
    (h c : ℝ) (first : ∀ s, A (s+h)+A (s-h)=2*c*A s)
    (second : ∀ s, B (s+h)+B (s-h)=2*c*B s) (x : ℝ) :
    f (x+h)+f (x-h)=2*c*f x := by
  have right := (deriv (x+h)).comp x ((hasDerivAt_id' x).add_const h)
  have left := (deriv (x-h)).comp x ((hasDerivAt_id' x).sub_const h)
  have eq : (fun t => B (t+h)+B (t-h))=(fun t => 2*c*B t) := funext second
  have sum : HasDerivAt (fun t => B (t+h)+B (t-h))
      ((A (x+h)-w*f (x+h))*1 + (A (x-h)-w*f (x-h))*1) x := right.add left
  rw [eq] at sum
  have hh := sum.unique ((deriv x).const_mul (2*c))
  apply mul_left_cancel₀ hw.ne'
  linear_combination first x - hh

end
end Exposure
#print axioms Exposure.invisible
#print axioms Exposure.recover
#print axioms Exposure.shift_law
