import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ReadingLoss
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Wrong-label probability for three unit carriers after the ideal
branch phases have been removed. Holds on the underlying real space. -/
theorem three_vectors (x y z : E) (a : ‖x‖=1) (b : ‖y‖=1) (c : ‖z‖=1) :
    1-‖x+y+z‖^2/9=(‖x-y‖^2+‖x-z‖^2+‖y-z‖^2)/9 := by
  rw [norm_add_sq_real, norm_add_sq_real, inner_add_left,
      norm_sub_sq_real, norm_sub_sq_real, norm_sub_sq_real, a,b,c]
  ring

theorem common_envelope (x y z v : E) (d : ℝ)
    (a : ‖x‖=1) (b : ‖y‖=1) (c : ‖z‖=1)
    (p : ‖x-v‖ ≤ d) (q : ‖y-v‖ ≤ d) (r : ‖z-v‖ ≤ d) :
    1-‖x+y+z‖^2/9 ≤ 4*d^2/3 := by
  have pair (u w : E) (l : ‖u-v‖ ≤ d) (m : ‖w-v‖ ≤ d) :
      ‖u-w‖^2 ≤ 4*d^2 := by
    have h : ‖u-w‖ ≤ 2*d := by
      have f:=norm_sub_le_norm_sub_add_norm_sub u v w
      rw [norm_sub_rev v w] at f
      linarith
    nlinarith [norm_nonneg (u-w)]
  rw [three_vectors x y z a b c]
  linarith [pair x y p q,pair x z p r,pair y z q r]

theorem pair_variance (x y z : ℝ) :
    ((x-y)^2+(x-z)^2+(y-z)^2)/9 =
    ((x-(x+y+z)/3)^2+(y-(x+y+z)/3)^2+(z-(x+y+z)/3)^2)/3 := by ring

theorem floor (g d p w : ℝ) (hg : 0<g) (hd : 3*d=2*p*g) (hw : 0≤w) :
    16*p^2*g/27 ≤ w+((2*d)^2+(-2*d)^2)/(6*g) := by
  rw [show d=2*p*g/3 by linarith]
  have h : ((2*(2*p*g/3))^2+(-2*(2*p*g/3))^2)/(6*g)=16*p^2*g/27 := by
    field_simp
    ring
  rw [h]
  linarith

theorem effects (s r d a b t : ℝ)
    (h₀ : 0 ≤ s) (h₁ : 0 ≤ d) (h₂ : t ≤ s*(1-d)+a+b)
    (h₃ : a ≤ r) (h₄ : b ≤ r) : t ≤ s+2*r := by nlinarith

end ReadingLoss
#print axioms ReadingLoss.three_vectors
#print axioms ReadingLoss.common_envelope
#print axioms ReadingLoss.pair_variance
#print axioms ReadingLoss.floor
#print axioms ReadingLoss.effects
