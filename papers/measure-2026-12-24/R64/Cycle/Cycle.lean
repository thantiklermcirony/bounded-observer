import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace LoadedCycle

theorem shape_metric (u r : ℝ) : (u/2-r/3)^2+(-u/2-r/3)^2+(2*r/3)^2 =
    u^2/2+2*r^2/3 := by ring

theorem common_root (U W v P : ℝ) :
    (v^2+P^2)/2+U+(W-U-v^2/2)=W+P^2/2 := by ring

theorem cyclic (a t b v : ℝ) :
    ((a+t)*b)*((a+t)*v)+(-t*b)*(-t*v)+(-a*b)*(-a*v)
     = b*v*((-a)^2+(a+t)^2+(-t)^2) ∧ (a+t)+(-t)+(-a)=0 := by
  constructor <;> ring

theorem longitudinal (x p v d c D : ℝ) :
    p^2+(c+d^2/(2*D))*x^2-(v*p-d*x)^2/(2*D) =
    (1-v^2/(2*D))*p^2+2*(v*d/(2*D))*x*p+c*x^2 := by ring

theorem symplectic (b m x y p q : ℝ) (hb : b ≠ 0) :
    b*x*((q+m*y)/b)-b*y*((p+m*x)/b)=x*q-y*p := by
  field_simp
  ring

theorem refocus (b A m dm w x p : ℝ) (hb : b ≠ 0) :
    (m+A)*b*x+b*p=A*(b*x)+b^2*((p+m*x)/b) ∧
    (-w*x+dm*x+m*p)/b-((p+m*x)/b)*(m+A)=
      -((w-dm+m^2)/b^2)*(b*x)-A*((p+m*x)/b) := by
  constructor <;> field_simp <;> ring

theorem bias_null (d e : ℝ) (hd : d ≠ 0) : e-(e/d)*d=0 := by
  field_simp
  ring

theorem spacing (x y z k b g I : ℝ) (hg : g ≠ 0) (h : z+x=2*y)
    (hc : 3*(z-y)=2*I*g) :
    (k*x+b)/g=(k*y+b)/g-2*I*k/3 ∧
    (k*z+b)/g=(k*y+b)/g+2*I*k/3 := by
  have h₁ : 3*(x-y) = -(2*I*g) := by linarith
  constructor
  · field_simp
    linarith [congrArg (fun t : ℝ => k*t) h₁]
  · field_simp
    linarith [congrArg (fun t : ℝ => k*t) hc]

theorem scale (e h g : ℝ) (he : e ≠ 0) (hg : g ≠ 0) (hh : h=g*e^4) :
    e^4/h=1/g := by rw [hh]; field_simp

theorem carrier_cost (e h C a b r : ℝ) (hh : 0<h) (s : h=a^2)
    (h₁ : r ≤ C*(a^3 + e^3*a+e^2*h))
    (hb : 0<b) (h₃ : a=b*e^2) :
    r/h ≤ C*(b*e^2+e/b+e^2) := by
  apply (div_le_iff₀ hh).mpr
  convert h₁ using 1
  rw [s,h₃]
  field_simp

end LoadedCycle
#print axioms LoadedCycle.shape_metric
#print axioms LoadedCycle.common_root
#print axioms LoadedCycle.cyclic
#print axioms LoadedCycle.longitudinal
#print axioms LoadedCycle.symplectic
#print axioms LoadedCycle.refocus
#print axioms LoadedCycle.bias_null
#print axioms LoadedCycle.spacing
#print axioms LoadedCycle.scale
#print axioms LoadedCycle.carrier_cost
