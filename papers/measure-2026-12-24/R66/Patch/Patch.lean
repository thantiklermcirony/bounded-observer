import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PatchRead

theorem pulse (g c b a : ℝ) (hb : b ≠ 0) :
    (g-(a/b)*c)*b = g*b-a*c := by field_simp

theorem symmetric (p V W S L k H y b r α X Y : ℝ)
    (hu : p = -V*r/4 - b - k*H*y - X - α*Y)
    (hl : L=V/4+α) (hs : W=S*r) :
    p+L*r+W = -(k*H*y+b)-X-α*(Y-r)+S*r := by
  rw [hu,hl,hs]
  ring

theorem time_change (R S dS r p : ℝ) (h : S ≠ 0) :
    -R*(p/S^2-r*dS/S^2)+R*p = R*((1-1/S^2)*p+r*dS/S^2) := by
  field_simp
  ring

theorem dose (m g R h e l N K d : ℝ)
    (hh : h ≠ 0) (hl : l ≠ 0)
    (tune : 3*N*m*g*R*e^4=2*Real.pi*h*l) :
    N*(m*g*R*e^4/(h*l))*(K+d) = 2*Real.pi/3*(K+d) := by
  have a : N*(m*g*R*e^4/(h*l)) = 2*Real.pi/3 := by
    field_simp
    linarith
  rw [a]

theorem three_error {x : ℝ} (small : x^2 ≤ 1) :
    1-((1+2*Real.cos x)/3)^2 ≤ 2*x^2/3 := by
  have lo := Real.one_sub_sq_div_two_le_cos (x := x)
  have u : 0 ≤ 1-x^2/3 := by linarith
  have v : 1-x^2/3 ≤ (1+2*Real.cos x)/3 := by linarith
  nlinarith [pow_le_pow_left₀ u v 2, sq_nonneg (x^2)]

theorem schedule (s : ℝ) (h : s = 1/2048) :
    12*3*s < 1/8 ∧ 12*3*s < 1/2 := by
  rw [h]
  norm_num

end PatchRead
#print axioms PatchRead.pulse
#print axioms PatchRead.symmetric
#print axioms PatchRead.time_change
#print axioms PatchRead.dose
#print axioms PatchRead.three_error
#print axioms PatchRead.schedule
