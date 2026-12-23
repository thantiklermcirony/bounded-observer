import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R61. The reduced curvature comparison at leading order. Geometry,
angular controls and the uniform weak-field estimate are written assumptions.
-/
namespace Response

theorem invariant_form (l : ℝ) (h : l = -l) : l = 0 := by linarith

theorem unit_embedding (x y c s : ℝ) (h : x^2-y^2=1)
    (hk : c^2-s^2=1) : -(c*x)^2 + (c*y)^2 + s^2 = -1 := by
  have h₁ : (c*x)^2-(c*y)^2 = c^2 := by
    rw [mul_pow, mul_pow, ← mul_sub, h, mul_one]
  linarith

theorem transport (w d z : ℝ) (hw : w=1) (hd : z= -d/w) : d = -z := by
  rw [hw, div_one] at hd
  linarith

theorem launch_energy (c s a : ℝ) (h : c^2+s^2=1) :
    (-s*a)^2+(c*a)^2 = a^2 ∧ (s*a)^2+(-c*a)^2=a^2 := by
  have h₁ := congrArg (fun z => z*a^2) h
  constructor <;> nlinarith

theorem blank_degeneracy (b k : ℝ) : (k*b)^2 = ((-k)*b)^2 := by ring

theorem signed (b k z : ℝ) (hb : 0 < b) (hz : 0 < z) :
    (z*(1+k*b)^2-z*(1-k*b)^2)/(4*b*z)=k := by
  field_simp
  ring

theorem consistency (a z : ℝ) (hz : 0 < z) :
    (z*(1+a)^2+z*(1-a)^2)/(2*z) - 1 -
    ((z*(1+a)^2-z*(1-a)^2)/(4*z))^2=0 := by
  field_simp
  ring

theorem reversible (p n z : ℝ) (hz : 0 < z)
    (h : (p+n)/(2*z)-1-((p-n)/(4*z))^2=0) :
    p=z*(1+(p-n)/(4*z))^2 ∧ n=z*(1-(p-n)/(4*z))^2 := by
  field_simp at h
  constructor <;> field_simp <;> linarith

theorem order (b p n : ℝ) (hb : 3/8 ≤ b)
    (hp : |p-(1-b)^2| < 1/4) (hn : |n-(1+b)^2| < 1/4) :
    p+1 < n := by
  nlinarith [(abs_lt.mp hp).2,(abs_lt.mp hn).1]

end Response
#print axioms Response.invariant_form
#print axioms Response.unit_embedding
#print axioms Response.transport
#print axioms Response.launch_energy
#print axioms Response.blank_degeneracy
#print axioms Response.signed
#print axioms Response.consistency
#print axioms Response.reversible
#print axioms Response.order
