import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Abel

namespace Gate
noncomputable section

-- Derivatives of A cos(phi) and A sin(phi) in the selected gate channel.
theorem transfer (a d h k l w x y : ℝ)
    (tau : 2*d*k+a*l=0) (amp : h+w*a=a*k^2) :
    h*x+2*d*k*y+a*l*y-a*k^2*x + w*(a*x) = 0 := by
  linarith [congrArg (fun z : ℝ => z*y) tau, congrArg (fun z : ℝ => z*x) amp]

-- With s = phi', l = phi'', t = phi''', substitute the amplitude jet.
theorem jet (a s l t : ℝ) (hs : s ≠ 0) :
    2*(-a*l/(2*s))*s+a*l=0 ∧
    a*(3*l^2/(4*s^2)-t/(2*s)) +
    (s^2+t/(2*s)-3*l^2/(4*s^2))*a = a*s^2 := by
  constructor
  · field_simp
    ring
  · ring

-- Two reflection regions return both scalar initial conditions.
theorem double {V : Type*} [AddCommGroup V] (P : V →+ V) (x : V)
    (hp : P (P x) = P x) :
    x-(P x + P x) - (P (x-(P x+P x)) + P (x-(P x+P x))) = x := by
  rw [map_sub, map_add, hp]
  abel

-- In the rotating plane the covariant derivative cancels the rotation.
theorem connection (x y dx dy c s w : ℝ) :
    (-s*w*x+c*dx-c*w*y-s*dy) + w*(s*x+c*y) = c*dx-s*dy ∧
    (c*w*x+s*dx-s*w*y+c*dy) - w*(c*x-s*y) = s*dx+c*dy := by
  constructor <;> ring

theorem rotated (x y c s : ℝ) (unit : c^2+s^2=1) :
    (c*x-s*y)^2+(s*x+c*y)^2=x^2+y^2 := by
  calc
    _ = (c^2+s^2)*(x^2+y^2) := by ring
    _ = _ := by rw [unit,one_mul]

theorem split (x y z d : ℝ) (a : |x-z| ≤ d) (b : |y-z| ≤ d) :
    |x-(x+y)/2| ≤ d := by
  rw [abs_le] at *
  constructor <;> linarith

theorem detector (x y z d : ℝ) (a : |x-(x+y)/2| ≤ d) :
    |(x+z/2)-(x+y+z)/2| ≤ d := by
  rw [abs_le] at *
  constructor <;> linarith

theorem total (x a d p : ℝ) (hx : |x-p/2| ≤ d) (ha : 0 ≤ a) (hu : a ≤ 1) :
    |x*a-p/2*a| ≤ d := by
  rw [← sub_mul, abs_mul, abs_of_nonneg ha]
  exact le_trans (mul_le_of_le_one_right (abs_nonneg _) hu) hx

theorem filter (x a b d p : ℝ) (hx : |x-p/2| ≤ d)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (ha' : a ≤ 1) (hb' : b ≤ 1) :
    |(x*a + (p-x)*b)-p/2*(a+b)| ≤ d := by
  rw [show (x*a + (p-x)*b)-p/2*(a+b) = (x-p/2)*(a-b) by ring, abs_mul]
  have h : |a-b| ≤ 1 := abs_le.mpr (by constructor <;> linarith)
  exact le_trans (mul_le_of_le_one_right (abs_nonneg _) h) hx

theorem enclose (inside outside p c t l δ : ℝ)
    (u : p ≤ inside + l) (v : c*outside ≤ p)
    (h : |t-p| ≤ δ) :
    t-δ-l ≤ inside ∧ c*outside ≤ t+δ := by
  rw [abs_le] at h
  constructor <;> linarith

end
end Gate

#print axioms Gate.transfer
#print axioms Gate.jet
#print axioms Gate.double
#print axioms Gate.connection
#print axioms Gate.rotated
#print axioms Gate.split
#print axioms Gate.detector
#print axioms Gate.total
#print axioms Gate.filter
#print axioms Gate.enclose
